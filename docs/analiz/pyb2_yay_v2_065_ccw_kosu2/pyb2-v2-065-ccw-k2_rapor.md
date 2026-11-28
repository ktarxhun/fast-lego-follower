# Kosu analizi: pyb2-v2-065-ccw-k2

Kaynak: YOGUN bellek kaydi (2742 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 32.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-48. Beyaz 98, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 4.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3008 / 14096 mm ilerledi).
Son durum: DUR. Donus 34 (kose 17, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 9), donuslerde toplam 12.6 sn. Ani teker komut degisimi 97 (3.0/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (0.01 - 3.54 sn)
Yer: rota 72 mm: onceki eleman 33 L45S (232 mm geride), sonraki 32 R90S (92 mm ileride)
- ROBOT ROTADAN KOPTU: robot 784 mm sonra rotaya yakin bir yerden geri girdi
- kopus aninda robotun yonu rotadan +79 derece farkli
- geri girdigi yer: rota 608 mm, eleman 32 R90S'den 372 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 24 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SOL dondu (+77 derece, 445 ms); burada beklenen eleman 32 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 31/99/99/98
```
      +0 ms T        D/C/E/F  98  99  98  98  komut  571/ 572  yon     +0 rota     +0 hata   -0  rota    72 mm
     +13 ms T        D/C/E/F  98  99  98  98  komut  603/ 600  yon     +0 rota     +0 hata   -0  rota    72 mm
     +23 ms T        D/C/E/F  98  99  98  98  komut  633/ 630  yon     +0 rota     +0 hata   -0  rota    73 mm
     +36 ms T        D/C/E/F  98  98  99  98  komut  653/ 646  yon     +0 rota     +0 hata   -0  rota    75 mm
     +49 ms T        D/C/E/F  98  98  98  98  komut  650/ 649  yon     +0 rota     +0 hata   -0  rota    78 mm
     +59 ms T        D/C/E/F  98  98  98  98  komut  659/ 640  yon     +0 rota     +0 hata   -0  rota    80 mm
     +71 ms T        D/C/E/F  98  98  98  98  komut  661/ 638  yon     +0 rota     +0 hata   -0  rota    80 mm
     +81 ms T        D/C/E/F  98  98  98  98  komut  659/ 640  yon     +0 rota     +0 hata   -0  rota    80 mm
     +94 ms T        D/C/E/F  98  98  98  98  komut  659/ 640  yon     +0 rota     +0 hata   -0  rota    80 mm
    +107 ms T        D/C/E/F  98  98  98  98  komut  659/ 640  yon     +0 rota     +0 hata   -0  rota    80 mm
    +117 ms T        D/C/E/F  98  99  98  98  komut  659/ 640  yon     +0 rota     +0 hata   +0  rota    80 mm
    +129 ms T        D/C/E/F  98  99  98  98  komut  651/ 648  yon     +0 rota     +0 hata   +0  rota    82 mm
    +142 ms T        D/C/E/F  98  98  98  98  komut  641/ 658  yon     +0 rota     +0 hata   +0  rota    87 mm
    +152 ms T        D/C/E/F  98  98  98  98  komut  629/ 670  yon     +0 rota     +0 hata   +0  rota    89 mm
    +164 ms T        D/C/E/F  98  99  98  98  komut  622/ 677  yon     +0 rota     +0 hata   -0  rota    92 mm
    +174 ms T        D/C/E/F  98  99  98  98  komut  640/ 659  yon     +0 rota     +0 hata   -0  rota    96 mm
    +187 ms T        D/C/E/F  98  99  98  98  komut  616/ 683  yon     +0 rota     +0 hata   -0  rota    96 mm
    +199 ms T        D/C/E/F  98  99  98  98  komut  639/ 660  yon     -0 rota     +0 hata   -0  rota    96 mm
    +213 ms T        D/C/E/F  98  99  99  98  komut  636/ 663  yon     -0 rota     +0 hata   -0  rota    96 mm
    +226 ms T        D/C/E/F  98  99  99  98  komut  645/ 654  yon     -0 rota     +0 hata   -0  rota    96 mm
    +236 ms T        D/C/E/F  98  99  99  98  komut  648/ 651  yon     -0 rota     +0 hata   -0  rota    96 mm
    +249 ms T        D/C/E/F  98  99  99  98  komut  647/ 652  yon     -0 rota     +0 hata   -0  rota    96 mm
    +262 ms T        D/C/E/F  98  98  99  98  komut  657/ 642  yon     -0 rota     +0 hata   -0  rota    96 mm
    +272 ms T        D/C/E/F  98  99  99  99  komut  653/ 646  yon     -0 rota     +0 hata   -0  rota    96 mm
    +284 ms T        D/C/E/F  98  99  99  99  komut  659/ 640  yon     -0 rota     +0 hata   -0  rota    96 mm
    +297 ms T        D/C/E/F  98  99  99  98  komut  664/ 635  yon     -0 rota     +0 hata   -0  rota    96 mm
    +309 ms T        D/C/E/F  98  98  98  98  komut  651/ 648  yon     +0 rota     +0 hata   -0  rota    96 mm
    +321 ms T        D/C/E/F  98  99  98  99  komut  671/ 628  yon     +0 rota     +0 hata   -0  rota    96 mm
    +331 ms T        D/C/E/F  98  99  99  99  komut  647/ 652  yon     +0 rota     +0 hata   -0  rota    96 mm
    +341 ms T        D/C/E/F  98  99  99  99  komut  660/ 639  yon     +0 rota     +0 hata   -0  rota    96 mm
    +354 ms T        D/C/E/F  98  99  98  99  komut  655/ 644  yon     +0 rota     +0 hata   -0  rota    96 mm
    +368 ms T        D/C/E/F  98  99  98  98  komut  653/ 646  yon     +0 rota     +0 hata   -0  rota    96 mm
    +380 ms T        D/C/E/F  98  99  98  98  komut  646/ 653  yon     +0 rota     +0 hata   -0  rota    96 mm
    +393 ms T        D/C/E/F  98  99  98  98  komut  639/ 660  yon     +0 rota     +0 hata   -0  rota    96 mm
    +405 ms T        D/C/E/F  98  99  98  98  komut  648/ 651  yon     -0 rota     +0 hata   -0  rota    96 mm
    +418 ms T        D/C/E/F  98  99  98  98  komut  642/ 657  yon     -0 rota     +0 hata   -0  rota    96 mm
    +430 ms T        D/C/E/F  98  99  99  98  komut  648/ 651  yon     -0 rota     +0 hata   -0  rota    96 mm
    +440 ms T        D/C/E/F  98  99  99  98  komut  650/ 649  yon     -0 rota     +0 hata   -0  rota    96 mm
    +453 ms T        D/C/E/F  98  99  99  99  komut  658/ 641  yon     -0 rota     +0 hata   -0  rota    96 mm
    +465 ms T        D/C/E/F  98  99  99  99  komut  660/ 639  yon     +0 rota     +0 hata   -0  rota    96 mm
    +475 ms T        D/C/E/F  98  99  99  99  komut  662/ 637  yon     +0 rota     +0 hata   -0  rota    96 mm
    +488 ms T        D/C/E/F  98  99  99  99  komut  663/ 636  yon     +0 rota     +0 hata   -0  rota    96 mm
    +500 ms T        D/C/E/F  98  99  99  99  komut  661/ 638  yon     +0 rota     +0 hata   -0  rota    96 mm
    +510 ms T        D/C/E/F  98  99  99  99  komut  665/ 634  yon     +0 rota     +0 hata   +0  rota    96 mm
    +523 ms T        D/C/E/F  98  99  99  99  komut  654/ 645  yon     +0 rota     +0 hata   +0  rota    96 mm
    +535 ms T        D/C/E/F  98  99  99  99  komut  651/ 648  yon     +0 rota     +0 hata   +0  rota    96 mm
    +548 ms T        D/C/E/F  98  99  99  99  komut  648/ 651  yon     +0 rota     +0 hata   +0  rota    96 mm
    +560 ms T        D/C/E/F  98  99  99  99  komut  645/ 654  yon     +0 rota     +0 hata   +0  rota    96 mm
    +573 ms T        D/C/E/F  98  99  99  99  komut  637/ 662  yon     +0 rota     +0 hata   +0  rota    96 mm
    +585 ms T        D/C/E/F  98  99  98  99  komut  642/ 657  yon     +0 rota     +0 hata   +0  rota    96 mm
    +597 ms T        D/C/E/F  98  99  98  98  komut  650/ 649  yon     +0 rota     +0 hata   -0  rota    96 mm
    +610 ms T        D/C/E/F  98  99  98  98  komut  637/ 662  yon     +0 rota     +0 hata   -0  rota    96 mm
    +623 ms T        D/C/E/F  98  99  98  98  komut  646/ 653  yon     +0 rota     +0 hata   -0  rota    96 mm
    +633 ms T        D/C/E/F  98  99  98  98  komut  646/ 653  yon     +0 rota     +0 hata   -0  rota    96 mm
    +643 ms T        D/C/E/F  98  99  98  98  komut  648/ 651  yon     +0 rota     +0 hata   -0  rota    96 mm
    +656 ms T        D/C/E/F  98  99  98  98  komut  654/ 645  yon     +0 rota     +0 hata   -0  rota    96 mm
    +669 ms T        D/C/E/F  98  99  98  98  komut  644/ 655  yon     +0 rota     +0 hata   -0  rota    96 mm
    +679 ms T        D/C/E/F  98  99  99  98  komut  653/ 646  yon     +0 rota     +0 hata   -0  rota    96 mm
    +694 ms T        D/C/E/F  98  99  99  98  komut  645/ 654  yon     +0 rota     +0 hata   -0  rota    96 mm
    +706 ms T        D/C/E/F  98  99  99  98  komut  646/ 653  yon     +0 rota     +0 hata   -0  rota   104 mm
    +720 ms T        D/C/E/F  98  99  99  99  komut  650/ 649  yon     +0 rota     +0 hata   -0  rota   104 mm
    +733 ms T        D/C/E/F  98  97  99  99  komut  652/ 647  yon     +0 rota     +0 hata   -0  rota   104 mm
    +743 ms T        D/C/E/F  98  94  99  99  komut  649/ 650  yon     +0 rota     +0 hata   -0  rota   104 mm
    +756 ms T        D/C/E/F  98  92  99  99  komut  645/ 654  yon     +0 rota     +0 hata   -0  rota   104 mm
    +768 ms T        D/C/E/F  98  92  99  99  komut  642/ 657  yon     +0 rota     +0 hata   -0  rota   104 mm
    +782 ms T        D/C/E/F  98  92  99  99  komut  653/ 646  yon     +0 rota     +0 hata   -0  rota   104 mm
    +794 ms T        D/C/E/F  98  94  99  99  komut  652/ 647  yon     +0 rota     +0 hata   +0  rota   104 mm
    +806 ms T        D/C/E/F  98  96  99  99  komut  659/ 640  yon     +0 rota     +0 hata   +0  rota   107 mm
    +816 ms T        D/C/E/F  98  97  99  99  komut  667/ 632  yon     +0 rota     +0 hata   -0  rota   112 mm
    +829 ms T        D/C/E/F  98  98  99  99  komut  663/ 636  yon     +0 rota     +0 hata   +0  rota   112 mm
    +840 ms T        D/C/E/F  98  99  98  99  komut  666/ 633  yon     +0 rota     +0 hata   +0  rota   115 mm
    +853 ms T        D/C/E/F  98  99  98  99  komut  665/ 634  yon     +1 rota     +1 hata   -0  rota   120 mm
    +864 ms T        D/C/E/F  98  99  98  98  komut  667/ 632  yon     +1 rota     +1 hata   +0  rota   120 mm
    +874 ms T        D/C/E/F  98  99  98  98  komut  660/ 639  yon     +1 rota     +1 hata   +0  rota   120 mm
    +888 ms T        D/C/E/F  98  99  99  99  komut  654/ 645  yon     +1 rota     +1 hata   +0  rota   120 mm
    +901 ms T        D/C/E/F  98  99  99  99  komut  650/ 649  yon     +1 rota     +1 hata   +0  rota   120 mm
    +926 ms T        D/C/E/F  98  99  99  98  komut  651/ 648  yon     +1 rota     +1 hata   +0  rota   120 mm
    +939 ms T        D/C/E/F  98  99  99  99  komut  648/ 651  yon     +1 rota     +1 hata   +0  rota   120 mm
    +952 ms T        D/C/E/F  98  99  99  99  komut  651/ 648  yon     +1 rota     +1 hata   +0  rota   120 mm
    +964 ms T        D/C/E/F  98  99  99  99  komut  643/ 656  yon     +1 rota     +1 hata   +0  rota   120 mm
    +976 ms T        D/C/E/F  98  99  99  99  komut  648/ 651  yon     +1 rota     +1 hata   +0  rota   120 mm
    +989 ms T        D/C/E/F  98  99  99  99  komut  653/ 646  yon     +1 rota     +1 hata   -0  rota   123 mm
    +999 ms T        D/C/E/F  98  99  99  99  komut  644/ 655  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1011 ms T        D/C/E/F  98  99  99  99  komut  650/ 649  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1024 ms T        D/C/E/F  98  99  99  99  komut  654/ 645  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1038 ms T        D/C/E/F  98  99  99  99  komut  658/ 641  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1051 ms T        D/C/E/F  98  99  99  99  komut  653/ 646  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1064 ms T        D/C/E/F  98  99  98  99  komut  655/ 644  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1077 ms T        D/C/E/F  98  99  98  99  komut  654/ 645  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1089 ms T        D/C/E/F  98  99  98  98  komut  664/ 635  yon     +1 rota     +1 hata   +0  rota   128 mm
   +1102 ms T        D/C/E/F  98  99  98  98  komut  664/ 635  yon     +1 rota     +1 hata   +0  rota   128 mm
   +1115 ms T        D/C/E/F  98  99  98  98  komut  649/ 650  yon     +1 rota     +1 hata   +0  rota   128 mm
   +1128 ms T        D/C/E/F  98  99  98  98  komut  635/ 664  yon     +1 rota     +1 hata   +0  rota   128 mm
   +1138 ms T        D/C/E/F  98  99  98  98  komut  640/ 659  yon     +1 rota     +1 hata   +0  rota   128 mm
   +1148 ms T        D/C/E/F  98  99  98  98  komut  638/ 661  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1160 ms T        D/C/E/F  98  99  98  98  komut  635/ 664  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1173 ms T        D/C/E/F  98  99  99  99  komut  645/ 654  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1185 ms T        D/C/E/F  98  99  99  99  komut  638/ 661  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1198 ms T        D/C/E/F  98  99  99  99  komut  644/ 655  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1210 ms T        D/C/E/F  98  99  99  99  komut  657/ 642  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1223 ms T        D/C/E/F  98  99  99  99  komut  655/ 644  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1235 ms T        D/C/E/F  98  99  99  99  komut  663/ 636  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1245 ms T        D/C/E/F  98  99  99  99  komut  666/ 633  yon     +1 rota     +1 hata   -0  rota   128 mm
   +1258 ms T        D/C/E/F  98  99  99  99  komut  664/ 635  yon     +1 rota     +1 hata   +0  rota   128 mm
   +1270 ms T        D/C/E/F  98  99  99  99  komut  666/ 633  yon     +1 rota     +1 hata   +0  rota   128 mm
   +1280 ms T        D/C/E/F  98  99  99  99  komut  657/ 642  yon     +1 rota     +1 hata   +0  rota   128 mm
   +1293 ms T        D/C/E/F  98  99  99  99  komut  665/ 634  yon     +1 rota     +1 hata   -0  rota   134 mm
   +1304 ms T        D/C/E/F  98  99  99  99  komut  654/ 645  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1316 ms T        D/C/E/F  98  99  99  99  komut  651/ 648  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1326 ms T        D/C/E/F  98  99  99  99  komut  649/ 650  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1339 ms T        D/C/E/F  98  99  98  99  komut  646/ 653  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1352 ms T        D/C/E/F  98  99  99  99  komut  640/ 659  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1364 ms T        D/C/E/F  98  99  99  99  komut  640/ 659  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1375 ms T        D/C/E/F  98  99  99  99  komut  640/ 659  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1388 ms T        D/C/E/F  98  99  99  99  komut  643/ 656  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1401 ms T        D/C/E/F  98  97  99  99  komut  640/ 659  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1414 ms T        D/C/E/F  98  82  99  99  komut  624/ 675  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1426 ms T        D/C/E/F  98  88  99  99  komut  638/ 661  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1437 ms T        D/C/E/F  98  90  99  99  komut  640/ 659  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1449 ms T        D/C/E/F  98  84  99  99  komut  631/ 668  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1459 ms T        D/C/E/F  98  82  99  99  komut  628/ 671  yon     +1 rota     +1 hata   -0  rota   136 mm
   +1471 ms T        D/C/E/F  98  74  99  99  komut  617/ 682  yon     +1 rota     +1 hata   -0  rota   137 mm
   +1484 ms T        D/C/E/F  98  67  99  99  komut  608/ 691  yon     +1 rota     +1 hata   -0  rota   142 mm
   +1496 ms T        D/C/E/F  98  61  99  99  komut  611/ 688  yon     +1 rota     +1 hata   +0  rota   144 mm
   +1509 ms T        D/C/E/F  98  55  99  99  komut  601/ 698  yon     +1 rota     +1 hata   +0  rota   144 mm
   +1522 ms T        D/C/E/F  98  29  99  99  komut  566/ 733  yon     +1 rota     +1 hata   +0  rota   144 mm
   +1535 ms T        D/C/E/F  98  16  99  99  komut  546/ 753  yon     +2 rota     +1 hata   +0  rota   144 mm
   +1548 ms T        D/C/E/F  98   7  99  99  komut  539/ 760  yon     +2 rota     +1 hata   +0  rota   144 mm
   +1561 ms T        D/C/E/F  98   4  98  99  komut  544/ 755  yon     +2 rota     +1 hata   +1  rota   144 mm
   +1572 ms T        D/C/E/F  98   3  98  99  komut  564/ 735  yon     +2 rota     +1 hata   +1  rota   144 mm
   +1585 ms T        D/C/E/F  98   4  98  99  komut  562/ 737  yon     +2 rota     +1 hata   +1  rota   144 mm
   +1598 ms T        D/C/E/F  98  14  98  98  komut  604/ 695  yon     +3 rota     +1 hata   +2  rota   144 mm
   +1611 ms T        D/C/E/F  98  40  98  99  komut  653/ 646  yon     +3 rota     +1 hata   +2  rota   144 mm
   +1624 ms T        D/C/E/F  98  73  99  99  komut  708/ 591  yon     +4 rota     +1 hata   +3  rota   144 mm
   +1636 ms T        D/C/E/F  98  99  99  99  komut  762/ 537  yon     +4 rota     +1 hata   +3  rota   144 mm
   +1646 ms T        D/C/E/F  99  99  99  99  komut  750/ 549  yon     +5 rota     +1 hata   +4  rota   144 mm
   +1659 ms T        D/C/E/F  98  99  99  99  komut  751/ 548  yon     +5 rota     +1 hata   +4  rota   144 mm
   +1669 ms SOL_BAS  D/C/E/F  31  99  99  98  komut  283/ 792  yon     +6 rota     +1 hata   +5  rota   144 mm
   +1680 ms SOL      D/C/E/F   3  99  99  99  komut  283/ 792  yon     +6 rota     +1 hata   +5  rota   144 mm
   +1690 ms SOL      D/C/E/F   3  99  99  99  komut  283/ 792  yon     +7 rota     +1 hata   +6  rota   144 mm
   +1700 ms SOL      D/C/E/F   3  99  98  99  komut  283/ 792  yon     +7 rota     +1 hata   +6  rota   144 mm
   +1711 ms SOL      D/C/E/F  31  99  98  99  komut  283/ 792  yon     +8 rota     +1 hata   +6  rota   144 mm
   +1722 ms SOL      D/C/E/F  97  99  98  99  komut  283/ 792  yon     +8 rota     +1 hata   +7  rota   144 mm
   +1733 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon     +8 rota     +1 hata   +7  rota   144 mm
   +1745 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon     +9 rota     +1 hata   +8  rota   144 mm
   +1756 ms SOL      D/C/E/F  98  99  98  99  komut  283/ 792  yon     +9 rota     +1 hata   +8  rota   144 mm
   +1766 ms SOL      D/C/E/F  98  99  98  99  komut  283/ 792  yon    +10 rota     +1 hata   +9  rota   144 mm
   +1777 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +11 rota     +1 hata  +10  rota   144 mm
   +1787 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +12 rota     +1 hata  +11  rota   144 mm
   +1797 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +13 rota     +1 hata  +12  rota   144 mm
   +1807 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +14 rota     +1 hata  +13  rota   144 mm
   +1818 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +16 rota     +1 hata  +15  rota   144 mm
   +1829 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +18 rota     +1 hata  +17  rota   144 mm
   +1841 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +20 rota     +1 hata  +19  rota   148 mm
   +1869 ms SOL      D/C/E/F  97  98  97  97  komut  283/ 792  yon    +26 rota     -0 hata  +26  rota   160 mm
   +1880 ms SOL      D/C/E/F  98  98  98  97  komut  283/ 792  yon    +29 rota     -2 hata  +31  rota   167 mm
   +1891 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +31 rota     -0 hata  +32  rota   170 mm
   +1902 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +34  (ROTADAN KOPUK)
   +1914 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +37  (ROTADAN KOPUK)
   +1925 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +39  (ROTADAN KOPUK)
   +1937 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +42  (ROTADAN KOPUK)
   +1948 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +45  (ROTADAN KOPUK)
   +1960 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +48  (ROTADAN KOPUK)
   +1970 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +50  (ROTADAN KOPUK)
   +1980 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +53  (ROTADAN KOPUK)
   +1990 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +55  (ROTADAN KOPUK)
   +2000 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +58  (ROTADAN KOPUK)
   +2010 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +60  (ROTADAN KOPUK)
   +2021 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +62  (ROTADAN KOPUK)
   +2031 ms SOL      D/C/E/F  19  98  98  98  komut  283/ 792  yon    +65  (ROTADAN KOPUK)
   +2044 ms SOL      D/C/E/F   0  98  98  98  komut  283/ 792  yon    +67  (ROTADAN KOPUK)
   +2056 ms SOL      D/C/E/F  23  99  98  98  komut  283/ 792  yon    +70  (ROTADAN KOPUK)
   +2068 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon    +73  (ROTADAN KOPUK)
   +2078 ms SOL      D/C/E/F  99  98  98  98  komut  283/ 792  yon    +75  (ROTADAN KOPUK)
   +2090 ms SOL      D/C/E/F  98  99  98  98  komut  283/ 792  yon    +77  (ROTADAN KOPUK)
   +2101 ms SOL      D/C/E/F  99  35  98  98  komut  283/ 792  yon    +80  (ROTADAN KOPUK)
   +2103 ms SOL      D/C/E/F  99  35  98  98  komut  283/ 792  yon    +80  (ROTADAN KOPUK)
   +2114 ms SOL_BIT  D/C/E/F  99   0  98  98  komut  729/-220  yon    +83  (ROTADAN KOPUK)
   +2126 ms T        D/C/E/F  99   0  98  98  komut  729/-220  yon    +85  (ROTADAN KOPUK)
   +2137 ms T        D/C/E/F  99  99  99  98  komut  729/-220  yon    +87  (ROTADAN KOPUK)
   +2148 ms T        D/C/E/F  99  99  99  98  komut  729/-220  yon    +90  (ROTADAN KOPUK)
   +2160 ms T        D/C/E/F  99  99  98  98  komut  729/-220  yon    +92  (ROTADAN KOPUK)
   +2170 ms T        D/C/E/F  98  99   4  98  komut  852/ 291  yon    +93  (ROTADAN KOPUK)
   +2182 ms T        D/C/E/F  98  98   0  98  komut  860/ 343  yon    +95  (ROTADAN KOPUK)
   +2195 ms T        D/C/E/F  98  98   0  98  komut  741/ 522  yon    +95  (ROTADAN KOPUK)
   +2208 ms T        D/C/E/F  99  99   0  99  komut  621/ 678  yon    +95  (ROTADAN KOPUK)
   +2220 ms T        D/C/E/F  99  99   0  99  komut  508/ 791  yon    +93  (ROTADAN KOPUK)
   +2233 ms T        D/C/E/F  98  99  17  99  komut  439/ 860  yon    +91  (ROTADAN KOPUK)
   +2243 ms T        D/C/E/F  98  98  99  98  komut  370/ 930  yon    +90  (ROTADAN KOPUK)
   +2256 ms T        D/C/E/F  98  98  98  98  komut  370/ 930  yon    +87  (ROTADAN KOPUK)
   +2270 ms T        D/C/E/F  99  81  98  98  komut  370/ 930  yon    +85  (ROTADAN KOPUK)
   +2283 ms T        D/C/E/F  98   0  98  98  komut  370/ 930  yon    +83  (ROTADAN KOPUK)
   +2295 ms T        D/C/E/F  98  26  98  98  komut  370/ 930  yon    +81  (ROTADAN KOPUK)
   +2308 ms T        D/C/E/F  98  98  98  98  komut  490/ 809  yon    +80  (ROTADAN KOPUK)
   +2321 ms T        D/C/E/F  98  98  98  98  komut  579/ 720  yon    +79  (ROTADAN KOPUK)
   +2334 ms T        D/C/E/F  98  98  98  98  komut  593/ 706  yon    +78  (ROTADAN KOPUK)
   +2345 ms T        D/C/E/F  98  99  98  98  komut  611/ 688  yon    +78  (ROTADAN KOPUK)
   +2358 ms T        D/C/E/F  98  98  98  98  komut  660/ 639  yon    +78  (ROTADAN KOPUK)
   +2371 ms T        D/C/E/F  98  98  98  98  komut  691/ 608  yon    +78  (ROTADAN KOPUK)
   +2384 ms T        D/C/E/F  99  98  98  98  komut  709/ 590  yon    +78  (ROTADAN KOPUK)
   +2396 ms T        D/C/E/F  99  98  98  98  komut  760/ 539  yon    +79  (ROTADAN KOPUK)
   +2409 ms T        D/C/E/F  98  98  98  98  komut  766/ 533  yon    +79  (ROTADAN KOPUK)
   +2419 ms T        D/C/E/F  98  98  98  98  komut  770/ 529  yon    +80  (ROTADAN KOPUK)
   +2429 ms T        D/C/E/F  98  98  98  98  komut  758/ 541  yon    +81  (ROTADAN KOPUK)
   +2439 ms T        D/C/E/F  98  98  98  98  komut  733/ 566  yon    +81  (ROTADAN KOPUK)
   +2452 ms T        D/C/E/F  98  98  98  98  komut  709/ 590  yon    +82  (ROTADAN KOPUK)
   +2465 ms T        D/C/E/F  98  98  98  98  komut  665/ 634  yon    +82  (ROTADAN KOPUK)
   +2478 ms T        D/C/E/F  98  97  98  98  komut  613/ 686  yon    +82  (ROTADAN KOPUK)
   +2490 ms T        D/C/E/F  98  98  98  98  komut  595/ 704  yon    +82  (ROTADAN KOPUK)
   +2503 ms T        D/C/E/F  86  98  98  98  komut  610/ 689  yon    +81  (ROTADAN KOPUK)
   +2517 ms SOL_BAS  D/C/E/F   9  97  97  98  komut  283/ 792  yon    +81  (ROTADAN KOPUK)
   +2527 ms SOL      D/C/E/F   2  97  97  97  komut  283/ 792  yon    +80  (ROTADAN KOPUK)
   +2537 ms SOL      D/C/E/F   0  97  97  98  komut  283/ 792  yon    +80  (ROTADAN KOPUK)
   +2548 ms SOL      D/C/E/F   1  98  97  98  komut  283/ 792  yon    +79  (ROTADAN KOPUK)
   +2560 ms SOL      D/C/E/F   2  98  97  98  komut  283/ 792  yon    +79  (ROTADAN KOPUK)
   +2570 ms SOL      D/C/E/F  21  98  97  98  komut  283/ 792  yon    +79  (ROTADAN KOPUK)
   +2580 ms SOL      D/C/E/F  78  98  97  97  komut  283/ 792  yon    +79  (ROTADAN KOPUK)
   +2592 ms SOL      D/C/E/F  95  98  97  98  komut  283/ 792  yon    +79  (ROTADAN KOPUK)
   +2604 ms SOL      D/C/E/F  98  98  97  98  komut  283/ 792  yon    +80  (ROTADAN KOPUK)
   +2616 ms SOL      D/C/E/F  91  98  97  98  komut  283/ 792  yon    +81  (ROTADAN KOPUK)
   +2627 ms SOL      D/C/E/F  26  97  97  97  komut  283/ 792  yon    +82  (ROTADAN KOPUK)
   +2640 ms SOL      D/C/E/F   1  97  97  98  komut  283/ 792  yon    +84  (ROTADAN KOPUK)
   +2651 ms SOL      D/C/E/F   0  97  97  98  komut  283/ 792  yon    +86  (ROTADAN KOPUK)
   +2662 ms SOL      D/C/E/F   8  98  97  98  komut  283/ 792  yon    +88  (ROTADAN KOPUK)
   +2674 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +90  (ROTADAN KOPUK)
   +2686 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +93  (ROTADAN KOPUK)
   +2696 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +95  (ROTADAN KOPUK)
   +2701 ms SOL      D/C/E/F  98  17  98  98  komut  283/ 792  yon    +96  (ROTADAN KOPUK)
   +2712 ms SOL_BIT  D/C/E/F  98   1  98  98  komut  729/-220  yon    +99  (ROTADAN KOPUK)
   +2722 ms T        D/C/E/F  98  82  98  98  komut  729/-220  yon   +101  (ROTADAN KOPUK)
   +2732 ms T        D/C/E/F  98  98  98  98  komut  729/-220  yon   +104  (ROTADAN KOPUK)
   +2743 ms T        D/C/E/F  98  98  21  98  komut  729/-220  yon   +107  (ROTADAN KOPUK)
   +2753 ms T        D/C/E/F  98  98   1  98  komut  729/-220  yon   +109  (ROTADAN KOPUK)
   +2763 ms T        D/C/E/F  98  98  86  98  komut  852/ 291  yon   +111  (ROTADAN KOPUK)
   +2773 ms T        D/C/E/F  98  98  98  98  komut  878/ 325  yon   +113  (ROTADAN KOPUK)
   +2786 ms T        D/C/E/F  98  98  97  98  komut  762/ 501  yon   +114  (ROTADAN KOPUK)
   +2799 ms T        D/C/E/F  98  98  97  68  komut  640/ 659  yon   +114  (ROTADAN KOPUK)
   +2812 ms T        D/C/E/F  98  98  97  62  komut  568/ 731  yon   +114  (ROTADAN KOPUK)
   +2825 ms T        D/C/E/F  98  98  97  99  komut  408/ 891  yon   +113  (ROTADAN KOPUK)
   +2851 ms T        D/C/E/F  98  98  97  98  komut  370/ 930  yon   +112  (ROTADAN KOPUK)
   +2864 ms T        D/C/E/F  98  98  98  98  komut  375/ 924  yon   +107  (ROTADAN KOPUK)
   +2876 ms T        D/C/E/F  98  98  83  98  komut  429/ 870  yon   +106  (ROTADAN KOPUK)
   +2886 ms T        D/C/E/F  98  98  31  98  komut  568/ 731  yon   +104  (ROTADAN KOPUK)
   +2899 ms T        D/C/E/F  98  97   1  98  komut  649/ 650  yon   +103  (ROTADAN KOPUK)
   +2911 ms T        D/C/E/F  97  97   0  97  komut  685/ 614  yon   +102  (ROTADAN KOPUK)
   +2921 ms T        D/C/E/F  97  97   0  98  komut  734/ 565  yon   +102  (ROTADAN KOPUK)
   +2934 ms T        D/C/E/F  97  97   1  98  komut  761/ 538  yon   +102  (ROTADAN KOPUK)
   +2947 ms T        D/C/E/F  97  97   1  98  komut  766/ 533  yon   +102  (ROTADAN KOPUK)
   +2960 ms T        D/C/E/F  97  97   1  98  komut  786/ 513  yon   +102  (ROTADAN KOPUK)
   +2973 ms T        D/C/E/F  97  97   1  98  komut  799/ 500  yon   +102  (ROTADAN KOPUK)
   +2983 ms T        D/C/E/F  97  98   6  98  komut  773/ 526  yon   +102  (ROTADAN KOPUK)
   +2996 ms T        D/C/E/F  98  98  17  98  komut  741/ 558  yon   +102  (ROTADAN KOPUK)
   +3009 ms T        D/C/E/F  98  98  38  98  komut  681/ 618  yon   +101  (ROTADAN KOPUK)
   +3022 ms T        D/C/E/F  98  98  42  97  komut  641/ 658  yon   +101  (ROTADAN KOPUK)
   +3035 ms T        D/C/E/F  98  98  42  97  komut  616/ 683  yon   +100  (ROTADAN KOPUK)
   +3048 ms T        D/C/E/F  98  98  21  97  komut  640/ 659  yon   +100  (ROTADAN KOPUK)
   +3060 ms T        D/C/E/F  98  98   9  97  komut  652/ 647  yon    +99  (ROTADAN KOPUK)
   +3073 ms T        D/C/E/F  98  97   2  97  komut  664/ 635  yon    +98  (ROTADAN KOPUK)
   +3084 ms T        D/C/E/F  98  97   0  97  komut  677/ 622  yon    +97  (ROTADAN KOPUK)
   +3094 ms T        D/C/E/F  98  97   0  98  komut  692/ 607  yon    +97  (ROTADAN KOPUK)
   +3106 ms T        D/C/E/F  98  97   0  98  komut  703/ 596  yon    +96  (ROTADAN KOPUK)
   +3116 ms T        D/C/E/F  98  97   0  98  komut  710/ 589  yon    +96  (ROTADAN KOPUK)
   +3129 ms T        D/C/E/F  97  97   0  98  komut  723/ 576  yon    +96  (ROTADAN KOPUK)
   +3139 ms T        D/C/E/F  97  97   0  98  komut  730/ 569  yon    +95  (ROTADAN KOPUK)
   +3152 ms T        D/C/E/F  97  97   0  98  komut  733/ 566  yon    +95  (ROTADAN KOPUK)
   +3163 ms T        D/C/E/F  97  97   0  98  komut  739/ 560  yon    +95  (ROTADAN KOPUK)
   +3176 ms T        D/C/E/F  97  97   0  98  komut  730/ 569  yon    +94  (ROTADAN KOPUK)
   +3189 ms T        D/C/E/F  97  97   0  98  komut  712/ 587  yon    +94  (ROTADAN KOPUK)
   +3201 ms T        D/C/E/F  98  98   1  98  komut  708/ 591  yon    +93  (ROTADAN KOPUK)
   +3211 ms T        D/C/E/F  98  98   2  98  komut  682/ 617  yon    +93  (ROTADAN KOPUK)
   +3223 ms T        D/C/E/F  98  98   7  98  komut  667/ 632  yon    +92  (ROTADAN KOPUK)
   +3237 ms T        D/C/E/F  98  98  27  98  komut  622/ 677  yon    +92  (ROTADAN KOPUK)
   +3247 ms T        D/C/E/F  98  98  60  98  komut  563/ 736  yon    +91  (ROTADAN KOPUK)
   +3260 ms T        D/C/E/F  98  98  98  98  komut  517/ 782  yon    +90  (ROTADAN KOPUK)
   +3273 ms T        D/C/E/F  98  98  98  98  komut  527/ 772  yon    +89  (ROTADAN KOPUK)
   +3279 ms SAG_BAS  D/C/E/F  98  98  98  32  komut  792/ 283  yon    +89  (ROTADAN KOPUK)
   +3291 ms SAG      D/C/E/F  98  97  97   1  komut  792/ 283  yon    +88  (ROTADAN KOPUK)
   +3301 ms SAG      D/C/E/F  98  97  97   1  komut  792/ 283  yon    +88  (ROTADAN KOPUK)
   +3311 ms SAG      D/C/E/F  98  97  97  27  komut  792/ 283  yon    +88  (ROTADAN KOPUK)
   +3321 ms SAG      D/C/E/F  98  97  97  99  komut  792/ 283  yon    +87  (ROTADAN KOPUK)
   +3331 ms SAG      D/C/E/F  98  98  97  98  komut  792/ 283  yon    +87  (ROTADAN KOPUK)
   +3343 ms SAG      D/C/E/F  98  98  97  97  komut  792/ 283  yon    +86  (ROTADAN KOPUK)
   +3354 ms SAG      D/C/E/F  98  97  97  97  komut  792/ 283  yon    +86  (ROTADAN KOPUK)
   +3365 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +86  (ROTADAN KOPUK)
   +3377 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +85  (ROTADAN KOPUK)
   +3388 ms SAG      D/C/E/F  97  97  97  98  komut  792/ 283  yon    +84  (ROTADAN KOPUK)
   +3399 ms SAG      D/C/E/F  97  97  97  98  komut  792/ 283  yon    +84  (ROTADAN KOPUK)
   +3409 ms SAG      D/C/E/F  97  97  97  98  komut  792/ 283  yon    +83  (ROTADAN KOPUK)
   +3419 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +81  (ROTADAN KOPUK)
   +3430 ms SAG      D/C/E/F  97  97  97  98  komut  792/ 283  yon    +80  (ROTADAN KOPUK)
   +3442 ms SAG      D/C/E/F  97  98  97  98  komut  792/ 283  yon    +78  (ROTADAN KOPUK)
   +3453 ms SAG      D/C/E/F  97  98  97  98  komut  792/ 283  yon    +76  (ROTADAN KOPUK)
   +3465 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +73  (ROTADAN KOPUK)
   +3477 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +70  (ROTADAN KOPUK)
   +3488 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +68  (ROTADAN KOPUK)
   +3499 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +65  (ROTADAN KOPUK)
   +3509 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +63  (ROTADAN KOPUK)
   +3522 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +59  (ROTADAN KOPUK)
   +3533 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +57 rota     -1 hata  +58  rota   635 mm
   +3545 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +53 rota     -0 hata  +54  rota   641 mm
   +3557 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +50 rota     -0 hata  +51  rota   647 mm
   +3568 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +48 rota     -0 hata  +48  rota   651 mm
   +3580 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon    +44 rota     -0 hata  +45  rota   656 mm
```

### 2. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (6.09 - 32.17 sn)
Yer: rota 1608 mm: onceki eleman 29 L45S (204 mm geride), sonraki 27 X (376 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -60 derece farkli
- geri girdigi yer: rota 1456 mm, eleman 29 L45S'den 52 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SAG dondu (-50 derece, 285 ms); burada beklenen eleman 25 L90C (+88 derece)
- donusu tetikleyen okuma D/C/E/F = 99/99/99/1
- olaydan once cizgi: -36 ms robotun SAGINDA 16 mm
- olaydan onceki 11 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -105 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon     -8 rota    -10 hata   +2  rota  1600 mm
     -93 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon     -6 rota    -10 hata   +4  rota  1600 mm
     -87 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon     -5 rota     -7 hata   +2  rota  1602 mm
     -77 ms SOL_BIT  D/C/E/F  98  99  99  99  komut  729/-220  yon     -2 rota     +2 hata   -5  rota  1607 mm
     -66 ms T        D/C/E/F  98  99  99  99  komut  729/-220  yon     +0 rota     +5 hata   -5  rota  1608 mm
     -56 ms T        D/C/E/F  98  99  99  99  komut  729/-220  yon     +2 rota     +5 hata   -2  rota  1608 mm
     -46 ms T        D/C/E/F  98  99  99  99  komut  729/-220  yon     +4 rota     +4 hata   +0  rota  1608 mm
     -36 ms T        D/C/E/F  98  99  56  99  komut  729/-220  yon     +6 rota     +4 hata   +2  rota  1608 mm
     -25 ms T        D/C/E/F  98  99  84  99  komut  852/ 291  yon     +8 rota     +5 hata   +3  rota  1608 mm
     -13 ms T        D/C/E/F  98  99  99  99  komut  774/ 429  yon    +10 rota     +5 hata   +4  rota  1608 mm
      +0 ms T        D/C/E/F  98  99  99  99  komut  650/ 613  yon    +10 rota     +5 hata   +6  rota  1608 mm
     +12 ms T        D/C/E/F  98  98  98  99  komut  537/ 762  yon    +10 rota     +5 hata   +5  rota  1608 mm
     +26 ms T        D/C/E/F  98  98  98  99  komut  416/ 883  yon     +9 rota     +4 hata   +5  rota  1608 mm
     +37 ms T        D/C/E/F  98  98  98  99  komut  370/ 930  yon     +8 rota     +5 hata   +3  rota  1608 mm
     +47 ms T        D/C/E/F  98  98  98  99  komut  370/ 930  yon     +6 rota     +5 hata   +2  rota  1608 mm
     +60 ms T        D/C/E/F  98  98   7  99  komut  473/ 826  yon     +4 rota     +4 hata   +0  rota  1608 mm
     +72 ms T        D/C/E/F  98  99   4  99  komut  512/ 787  yon     +2 rota     +4 hata   -2  rota  1608 mm
     +82 ms T        D/C/E/F  98  99   4  99  komut  524/ 775  yon     +1 rota     +4 hata   -3  rota  1608 mm
     +92 ms T        D/C/E/F  98  98  21  99  komut  558/ 741  yon     -0 rota     +5 hata   -5  rota  1608 mm
    +105 ms T        D/C/E/F  98  98  68  98  komut  519/ 780  yon     -1 rota     +4 hata   -6  rota  1608 mm
    +115 ms T        D/C/E/F  98  98  98  98  komut  550/ 749  yon     -2 rota     +4 hata   -6  rota  1608 mm
    +130 ms T        D/C/E/F  98  98  98  98  komut  619/ 680  yon     -2 rota     +4 hata   -7  rota  1608 mm
    +143 ms T        D/C/E/F  98  98  99  98  komut  649/ 650  yon     -3 rota     +4 hata   -7  rota  1608 mm
    +155 ms T        D/C/E/F  98  99  99  99  komut  673/ 626  yon     -3 rota     +5 hata   -7  rota  1608 mm
    +169 ms T        D/C/E/F  98  99  99  99  komut  711/ 588  yon     -2 rota     +5 hata   -7  rota  1608 mm
    +181 ms T        D/C/E/F  98  99  99  99  komut  716/ 583  yon     -2 rota     +4 hata   -6  rota  1608 mm
    +194 ms T        D/C/E/F  98  99  99  99  komut  715/ 584  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +205 ms T        D/C/E/F  98  99  99  99  komut  707/ 592  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +218 ms T        D/C/E/F  98  99  99  99  komut  683/ 616  yon     -1 rota     +5 hata   -5  rota  1608 mm
    +228 ms T        D/C/E/F  98  99  98  99  komut  673/ 626  yon     -1 rota     +5 hata   -5  rota  1608 mm
    +240 ms T        D/C/E/F  98  99  98  99  komut  634/ 665  yon     -1 rota     +5 hata   -5  rota  1608 mm
    +253 ms T        D/C/E/F  98  99  98  99  komut  616/ 683  yon     -1 rota     +5 hata   -5  rota  1608 mm
    +265 ms T        D/C/E/F  98  99  98  99  komut  599/ 700  yon     -1 rota     +5 hata   -5  rota  1608 mm
    +279 ms T        D/C/E/F  98  99  98  99  komut  592/ 707  yon     -1 rota     +4 hata   -6  rota  1608 mm
    +291 ms T        D/C/E/F  98  99  98  99  komut  593/ 706  yon     -2 rota     +5 hata   -6  rota  1608 mm
    +303 ms T        D/C/E/F  98  99  98  99  komut  597/ 702  yon     -2 rota     +4 hata   -6  rota  1608 mm
    +315 ms T        D/C/E/F  98  98  98  99  komut  608/ 691  yon     -2 rota     +4 hata   -7  rota  1608 mm
    +329 ms T        D/C/E/F  98  99  98  99  komut  631/ 668  yon     -3 rota     +4 hata   -7  rota  1608 mm
    +341 ms T        D/C/E/F  98  99  98  99  komut  642/ 657  yon     -3 rota     +5 hata   -7  rota  1608 mm
    +354 ms T        D/C/E/F  98  99  99  99  komut  662/ 637  yon     -3 rota     +4 hata   -7  rota  1608 mm
    +366 ms T        D/C/E/F  98  99  99  99  komut  682/ 617  yon     -2 rota     +4 hata   -7  rota  1608 mm
    +379 ms T        D/C/E/F  98  98  99  99  komut  688/ 611  yon     -2 rota     +5 hata   -7  rota  1608 mm
    +392 ms T        D/C/E/F  98  99  99  99  komut  700/ 599  yon     -2 rota     +5 hata   -6  rota  1608 mm
    +405 ms T        D/C/E/F  98  99  99  99  komut  699/ 600  yon     -2 rota     +5 hata   -6  rota  1608 mm
    +417 ms T        D/C/E/F  98  99  99  99  komut  691/ 608  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +427 ms T        D/C/E/F  98  99  99  99  komut  685/ 614  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +439 ms T        D/C/E/F  98  99  99  99  komut  664/ 635  yon     -1 rota     +5 hata   -5  rota  1608 mm
    +451 ms T        D/C/E/F  98  99  99  99  komut  654/ 645  yon     -1 rota     +5 hata   -5  rota  1608 mm
    +464 ms T        D/C/E/F  98  99  99  99  komut  645/ 654  yon     -1 rota     +4 hata   -5  rota  1608 mm
    +474 ms T        D/C/E/F  98  99  99  99  komut  617/ 682  yon     -1 rota     +5 hata   -5  rota  1608 mm
    +487 ms T        D/C/E/F  98  79  99  99  komut  582/ 717  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +497 ms T        D/C/E/F  98  97  99  99  komut  631/ 668  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +509 ms T        D/C/E/F  98  99  99  99  komut  610/ 689  yon     -1 rota     +4 hata   -6  rota  1608 mm
    +520 ms T        D/C/E/F  98  99  99  99  komut  625/ 674  yon     -2 rota     +5 hata   -6  rota  1608 mm
    +533 ms T        D/C/E/F  98  99  99  99  komut  631/ 668  yon     -2 rota     +5 hata   -6  rota  1608 mm
    +546 ms T        D/C/E/F  98  99  98  99  komut  642/ 657  yon     -2 rota     +4 hata   -6  rota  1608 mm
    +559 ms T        D/C/E/F  98  98  98  99  komut  647/ 652  yon     -2 rota     +5 hata   -6  rota  1608 mm
    +572 ms T        D/C/E/F  98  99  98  99  komut  670/ 629  yon     -2 rota     +4 hata   -6  rota  1608 mm
    +595 ms T        D/C/E/F  98  99  98  99  komut  666/ 633  yon     -2 rota     +5 hata   -6  rota  1608 mm
    +605 ms T        D/C/E/F  98  15  98  99  komut  534/ 765  yon     -2 rota     +5 hata   -6  rota  1608 mm
    +618 ms T        D/C/E/F  98   3  99  99  komut  524/ 775  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +630 ms T        D/C/E/F  98   4  99  99  komut  534/ 765  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +643 ms T        D/C/E/F  98   3  99  99  komut  535/ 764  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +653 ms T        D/C/E/F  98   4  99  99  komut  535/ 764  yon     -1 rota     +5 hata   -6  rota  1608 mm
    +666 ms T        D/C/E/F  98   3  99  99  komut  543/ 756  yon     -1 rota     +4 hata   -5  rota  1608 mm
    +679 ms T        D/C/E/F  98   4  99  99  komut  558/ 741  yon     -1 rota     +4 hata   -5  rota  1608 mm
    +690 ms T        D/C/E/F  98   4  99  99  komut  574/ 725  yon     -0 rota     +4 hata   -5  rota  1608 mm
    +700 ms T        D/C/E/F  98   4  99  99  komut  587/ 712  yon     -0 rota     +5 hata   -5  rota  1608 mm
    +710 ms T        D/C/E/F  98   4  99  99  komut  595/ 704  yon     +0 rota     +5 hata   -4  rota  1608 mm
    +721 ms T        D/C/E/F  98   5  99  99  komut  610/ 689  yon     +1 rota     +4 hata   -4  rota  1608 mm
    +734 ms T        D/C/E/F  98   5  99  99  komut  618/ 681  yon     +1 rota     +5 hata   -3  rota  1608 mm
    +747 ms T        D/C/E/F  99   7  99  99  komut  642/ 657  yon     +2 rota     +4 hata   -3  rota  1608 mm
    +760 ms T        D/C/E/F  99  15  99  99  komut  659/ 640  yon     +3 rota     +5 hata   -2  rota  1608 mm
    +773 ms T        D/C/E/F  98   7  99  99  komut  651/ 648  yon     +4 rota     +5 hata   -1  rota  1608 mm
    +785 ms T        D/C/E/F  98   2  99  99  komut  648/ 651  yon     +4 rota     +5 hata   -0  rota  1608 mm
    +799 ms T        D/C/E/F  98   0  99  99  komut  628/ 671  yon     +5 rota     +5 hata   +1  rota  1608 mm
    +812 ms T        D/C/E/F  98   1  99  99  komut  623/ 676  yon     +6 rota     +4 hata   +2  rota  1608 mm
    +825 ms T        D/C/E/F  98   7  99  99  komut  625/ 674  yon     +7 rota     +5 hata   +2  rota  1608 mm
    +838 ms T        D/C/E/F  98  62  99  99  komut  697/ 602  yon     +7 rota     +5 hata   +3  rota  1608 mm
    +851 ms SOL_BAS  D/C/E/F   2  99  99  99  komut  283/ 792  yon     +8 rota     +5 hata   +3  rota  1608 mm
    +862 ms SOL      D/C/E/F   0  99  99  99  komut  283/ 792  yon     +8 rota     +5 hata   +4  rota  1608 mm
    +873 ms SOL      D/C/E/F  36  99  99  99  komut  283/ 792  yon     +9 rota     +5 hata   +4  rota  1608 mm
    +884 ms SOL      D/C/E/F  99  99  99  99  komut  283/ 792  yon     +9 rota     +5 hata   +4  rota  1608 mm
    +896 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon     +9 rota     +4 hata   +5  rota  1608 mm
    +906 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +10 rota     +5 hata   +5  rota  1608 mm
    +917 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +10 rota     +4 hata   +5  rota  1608 mm
    +928 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +10 rota     +5 hata   +6  rota  1608 mm
    +940 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +11 rota     +4 hata   +7  rota  1608 mm
    +951 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +12 rota    +10 hata   +2  rota  1611 mm
    +964 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +13 rota    +18 hata   -5  rota  1616 mm
    +975 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +14 rota    +18 hata   -4  rota  1616 mm
    +988 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +16 rota    +18 hata   -2  rota  1616 mm
    +999 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +18 rota    +18 hata   -0  rota  1616 mm
   +1010 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +21 rota    +18 hata   +3  rota  1616 mm
   +1020 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +23 rota    +19 hata   +4  rota  1616 mm
   +1031 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +25 rota    +27 hata   -2  rota  1622 mm
   +1042 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +28 rota    +30 hata   -2  rota  1624 mm
   +1053 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +31 rota    +30 hata   +1  rota  1624 mm
   +1064 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +33 rota    +36 hata   -2  rota  1630 mm
   +1076 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +36 rota    +40 hata   -3  rota  1634 mm
   +1087 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +39 rota    +42 hata   -3  rota  1640 mm
   +1099 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +42 rota    +43 hata   -1  rota  1856 mm
   +1110 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +45 rota    +45 hata   +0  rota  1964 mm
   +1121 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +48 rota    +47 hata   +2  rota  2180 mm
   +1132 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon    +51 rota    +49 hata   +2  rota  2224 mm
   +1144 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon    +54 rota    +52 hata   +3  rota  2230 mm
   +1156 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon    +57 rota    +54 hata   +3  rota  2238 mm
   +1167 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon    +60 rota    +57 hata   +3  rota  2243 mm
   +1178 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon    +63 rota    +60 hata   +3  rota  2248 mm
   +1189 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon    +65 rota    +63 hata   +3  rota  2253 mm
   +1199 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon    +68 rota    +65 hata   +2  rota  2258 mm
   +1211 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon    +70 rota    +68 hata   +2  rota  2263 mm
   +1221 ms SOL      D/C/E/F  22  98  98  99  komut  283/ 792  yon    +73 rota    +71 hata   +2  rota  2267 mm
   +1232 ms SOL      D/C/E/F   2  98  98  99  komut  283/ 792  yon    +75 rota    +73 hata   +2  rota  2272 mm
   +1242 ms SOL      D/C/E/F   4  98  98  99  komut  283/ 792  yon    +78 rota    +75 hata   +2  rota  2277 mm
   +1253 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +80 rota    +78 hata   +2  rota  2280 mm
   +1266 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon    +83 rota    +82 hata   +2  rota  2287 mm
   +1277 ms SOL      D/C/E/F  98  98  97  98  komut  283/ 792  yon    +86 rota    +84 hata   +1  rota  2292 mm
   +1283 ms SOL      D/C/E/F  98   7  97  98  komut  283/ 792  yon    +87 rota    +86 hata   +1  rota  2294 mm
   +1294 ms SOL_BIT  D/C/E/F  98   4  98  98  komut  729/-220  yon    +90 rota    +88 hata   +1  rota  2300 mm
   +1304 ms T        D/C/E/F  98  68  98  98  komut  729/-220  yon    +92 rota    +91 hata   +1  rota  2304 mm
   +1314 ms T        D/C/E/F  98  98  98  98  komut  729/-220  yon    +94 rota    +92 hata   +3  rota  2304 mm
   +1324 ms T        D/C/E/F  98  98  98  98  komut  729/-220  yon    +96 rota    +91 hata   +6  rota  2304 mm
   +1335 ms T        D/C/E/F  98  98  50  98  komut  729/-220  yon    +99 rota    +91 hata   +7  rota  2304 mm
   +1345 ms T        D/C/E/F  98  98   4  98  komut  729/-220  yon   +100 rota    +92 hata   +8  rota  2304 mm
   +1358 ms T        D/C/E/F  98  98   5  98  komut  852/ 291  yon   +102 rota    +91 hata  +11  rota  2304 mm
   +1371 ms T        D/C/E/F  98  98  99  98  komut  614/ 589  yon   +103 rota    +91 hata  +11  rota  2304 mm
   +1383 ms T        D/C/E/F  98  98  98  98  komut  518/ 745  yon   +103 rota    +91 hata  +12  rota  2304 mm
   +1395 ms T        D/C/E/F  98  97  98  98  komut  434/ 865  yon   +102 rota    +91 hata  +11  rota  2304 mm
   +1408 ms T        D/C/E/F  98  97  19  98  komut  461/ 838  yon   +100 rota    +91 hata   +9  rota  2304 mm
   +1419 ms T        D/C/E/F  98  97   5  98  komut  478/ 821  yon    +98 rota    +91 hata   +7  rota  2304 mm
   +1429 ms T        D/C/E/F  97  97   4  98  komut  451/ 848  yon    +97 rota    +91 hata   +6  rota  2304 mm
   +1441 ms T        D/C/E/F  97  97  12  98  komut  455/ 844  yon    +95 rota    +91 hata   +4  rota  2304 mm
   +1454 ms T        D/C/E/F  98  98  73  98  komut  402/ 897  yon    +93 rota    +91 hata   +2  rota  2304 mm
   +1466 ms T        D/C/E/F  98  98  98  98  komut  443/ 856  yon    +91 rota    +91 hata   +0  rota  2304 mm
   +1476 ms T        D/C/E/F  97  98  98  98  komut  492/ 807  yon    +90 rota    +91 hata   -0  rota  2304 mm
   +1489 ms T        D/C/E/F  97  97  97  98  komut  531/ 768  yon    +89 rota    +91 hata   -1  rota  2304 mm
   +1502 ms T        D/C/E/F  98  22  97  98  komut  449/ 850  yon    +89 rota    +91 hata   -2  rota  2304 mm
   +1514 ms T        D/C/E/F  98   3  97  98  komut  483/ 816  yon    +89 rota    +91 hata   -2  rota  2304 mm
   +1527 ms T        D/C/E/F  98   4  97  98  komut  514/ 785  yon    +88 rota    +91 hata   -2  rota  2304 mm
   +1538 ms T        D/C/E/F  98  34  97  98  komut  602/ 697  yon    +89 rota    +91 hata   -2  rota  2304 mm
   +1547 ms SOL_BAS  D/C/E/F  34  98  97  98  komut  283/ 792  yon    +89 rota    +91 hata   -2  rota  2304 mm
   +1571 ms SOL      D/C/E/F   1  98  97  98  komut  283/ 792  yon    +89 rota    +91 hata   -2  rota  2304 mm
   +1581 ms SOL      D/C/E/F   0  98  98  98  komut  283/ 792  yon    +90 rota    +91 hata   -1  rota  2304 mm
   +1593 ms SOL      D/C/E/F  32  98  98  98  komut  283/ 792  yon    +91 rota    +91 hata   +0  rota  2304 mm
   +1604 ms SOL      D/C/E/F  89  98  98  98  komut  283/ 792  yon    +92 rota    +91 hata   +1  rota  2304 mm
   +1614 ms SOL      D/C/E/F  98  97  98  98  komut  283/ 792  yon    +93 rota    +91 hata   +2  rota  2304 mm
   +1625 ms SOL      D/C/E/F  98  97  98  98  komut  283/ 792  yon    +94 rota    +92 hata   +2  rota  2306 mm
   +1636 ms SOL      D/C/E/F  98  97  98  98  komut  283/ 792  yon    +95 rota    +96 hata   -1  rota  2312 mm
   +1646 ms SOL      D/C/E/F  98  97  98  98  komut  283/ 792  yon    +96 rota    +96 hata   +0  rota  2312 mm
   +1658 ms SOL      D/C/E/F  98  97  98  98  komut  283/ 792  yon    +97 rota    +96 hata   +1  rota  2313 mm
   +1669 ms SOL      D/C/E/F  98  97  98  98  komut  283/ 792  yon    +99 rota   +100 hata   -1  rota  2319 mm
   +1681 ms SOL      D/C/E/F  98  97  98  98  komut  283/ 792  yon   +100 rota   +100 hata   -0  rota  2320 mm
   +1692 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +102 rota   +101 hata   +1  rota  2321 mm
   +1704 ms SOL      D/C/E/F  98  97  97  98  komut  283/ 792  yon   +104 rota   +105 hata   -1  rota  2328 mm
   +1714 ms SOL      D/C/E/F  98  97  97  98  komut  283/ 792  yon   +106 rota   +105 hata   +0  rota  2328 mm
   +1724 ms SOL      D/C/E/F  98  98  97  98  komut  283/ 792  yon   +108 rota   +106 hata   +2  rota  2329 mm
   +1736 ms SOL      D/C/E/F  98  98  97  98  komut  283/ 792  yon   +110 rota   +109 hata   +1  rota  2335 mm
   +1747 ms SOL      D/C/E/F  98  98  97  98  komut  283/ 792  yon   +112 rota   +112 hata   +0  rota  2340 mm
   +1758 ms SOL      D/C/E/F  98  98  97  98  komut  283/ 792  yon   +115 rota   +115 hata   -0  rota  2344 mm
   +1770 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +117 rota   +118 hata   -1  rota  2350 mm
   +1780 ms SOL      D/C/E/F  50  98  97  97  komut  283/ 792  yon   +119 rota   +120 hata   -1  rota  2355 mm
   +1790 ms SOL      D/C/E/F   0  98  97  98  komut  283/ 792  yon   +122 rota   +122 hata   -1  rota  2358 mm
   +1802 ms SOL      D/C/E/F   1  98  97  98  komut  283/ 792  yon   +124 rota   +125 hata   -0  rota  2363 mm
   +1813 ms SOL      D/C/E/F  72  98  97  98  komut  283/ 792  yon   +127 rota   +127 hata   +0  rota  2368 mm
   +1825 ms SOL      D/C/E/F  99  98  97  97  komut  283/ 792  yon   +130 rota   +130 hata   +0  rota  2376 mm
   +1836 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +133 rota   +131 hata   +2  rota  2380 mm
   +1843 ms SOL      D/C/E/F  98  13  98  98  komut  283/ 792  yon   +134 rota   +132 hata   +2  rota  2382 mm
   +1854 ms SOL_BIT  D/C/E/F  98   1  98  98  komut  729/-220  yon   +138 rota   +132 hata   +5  rota  2389 mm
   +1865 ms T        D/C/E/F  98  18  98  98  komut  729/-220  yon   +140 rota   +133 hata   +7  rota  2393 mm
   +1875 ms T        D/C/E/F  98  99  98  98  komut  729/-220  yon   +143 rota   +134 hata   +9  rota  2397 mm
   +1887 ms T        D/C/E/F  98  98  98  98  komut  729/-220  yon   +146 rota   +133 hata  +12  rota  2403 mm
   +1897 ms T        D/C/E/F  98  98  17  98  komut  729/-220  yon   +147 rota   +134 hata  +14  rota  2405 mm
   +1910 ms T        D/C/E/F  98  98   0  98  komut  852/ 291  yon   +150 rota   +135 hata  +15  rota  2407 mm
   +1923 ms T        D/C/E/F  98  98   0  98  komut  879/ 324  yon   +151 rota   +135 hata  +16  rota  2411 mm
   +1935 ms T        D/C/E/F  98  98  28  98  komut  731/ 532  yon   +152 rota   +135 hata  +17  rota  2415 mm
   +1948 ms T        D/C/E/F  98  99  22  98  komut  623/ 676  yon   +152 rota   +135 hata  +17  rota  2420 mm
   +1958 ms T        D/C/E/F  99  99   0  98  komut  593/ 706  yon   +151 rota   +134 hata  +17  rota  2423 mm
   +1968 ms T        D/C/E/F  99  99   0  98  komut  518/ 781  yon   +150 rota   +135 hata  +15  rota  2429 mm
   +1981 ms T        D/C/E/F  99  99   0  98  komut  462/ 837  yon   +148 rota   +134 hata  +14  rota  2435 mm
   +1994 ms T        D/C/E/F  99  99  88  98  komut  370/ 930  yon   +146 rota   +134 hata  +11  rota  2442 mm
   +2006 ms T        D/C/E/F  98  99  98  98  komut  370/ 930  yon   +144 rota   +134 hata  +10  rota  2447 mm
   +2019 ms T        D/C/E/F  98  98  98  98  komut  370/ 930  yon   +142 rota   +134 hata   +8  rota  2453 mm
   +2031 ms T        D/C/E/F  98  62  98  97  komut  370/ 930  yon   +140 rota   +134 hata   +6  rota  2461 mm
   +2044 ms T        D/C/E/F  98   1  97  97  komut  370/ 930  yon   +139 rota   +134 hata   +5  rota  2467 mm
   +2057 ms T        D/C/E/F  98   0  97  97  komut  386/ 913  yon   +138 rota   +134 hata   +4  rota  2473 mm
   +2071 ms T        D/C/E/F  98   0  97  97  komut  461/ 838  yon   +137 rota   +134 hata   +3  rota  2480 mm
   +2084 ms T        D/C/E/F  98   5  98  98  komut  498/ 801  yon   +137 rota   +134 hata   +3  rota  2486 mm
   +2096 ms T        D/C/E/F  98  43  98  98  komut  590/ 709  yon   +137 rota   +134 hata   +3  rota  2493 mm
   +2109 ms T        D/C/E/F  98  58  98  98  komut  662/ 637  yon   +137 rota   +134 hata   +3  rota  2498 mm
   +2121 ms T        D/C/E/F  98  66  98  98  komut  705/ 594  yon   +137 rota   +134 hata   +3  rota  2504 mm
   +2135 ms T        D/C/E/F  98  59  98  98  komut  731/ 568  yon   +138 rota   +134 hata   +4  rota  2511 mm
   +2146 ms T        D/C/E/F  98  46  98  98  komut  718/ 581  yon   +139 rota   +134 hata   +5  rota  2515 mm
   +2158 ms T        D/C/E/F  98  22  98  98  komut  707/ 592  yon   +140 rota   +134 hata   +6  rota  2522 mm
   +2172 ms T        D/C/E/F  98   5  98  98  komut  668/ 631  yon   +141 rota   +134 hata   +7  rota  2527 mm
   +2184 ms T        D/C/E/F  98   1  98  98  komut  661/ 638  yon   +142 rota   +134 hata   +8  rota  2535 mm
   +2197 ms T        D/C/E/F  99   1  98  98  komut  647/ 652  yon   +143 rota   +135 hata   +8  rota  2542 mm
   +2210 ms T        D/C/E/F  99   1  98  98  komut  604/ 695  yon   +144 rota   +135 hata   +9  rota  2550 mm
   +2222 ms T        D/C/E/F  98   1  98  98  komut  571/ 728  yon   +144 rota   +136 hata   +9  rota  2557 mm
   +2235 ms T        D/C/E/F  99   1  98  98  komut  547/ 752  yon   +144 rota   +137 hata   +8  rota  2564 mm
   +2247 ms T        D/C/E/F  99   1  98  98  komut  525/ 774  yon   +144 rota   +138 hata   +6  rota  2570 mm
   +2257 ms T        D/C/E/F  99   1  98  98  komut  517/ 782  yon   +145 rota   +140 hata   +5  rota  2576 mm
   +2267 ms T        D/C/E/F  98   1  98  98  komut  521/ 778  yon   +145 rota   +142 hata   +3  rota  2581 mm
   +2280 ms T        D/C/E/F  99   0  98  98  komut  533/ 766  yon   +145 rota   +143 hata   +2  rota  2584 mm
   +2293 ms T        D/C/E/F  99   0  98  98  komut  557/ 742  yon   +145 rota   +145 hata   -0  rota  2588 mm
   +2306 ms T        D/C/E/F  99   0  98  98  komut  577/ 722  yon   +145 rota   +147 hata   -2  rota  2592 mm
   +2319 ms T        D/C/E/F  99   1  98  98  komut  617/ 682  yon   +146 rota   +147 hata   -1  rota  2592 mm
   +2329 ms T        D/C/E/F  99   1  98  98  komut  624/ 675  yon   +146 rota   +147 hata   -1  rota  2592 mm
   +2342 ms T        D/C/E/F  99  15  99  98  komut  662/ 637  yon   +147 rota   +147 hata   +0  rota  2592 mm
   +2355 ms T        D/C/E/F  99  57  99  98  komut  745/ 554  yon   +148 rota   +147 hata   +1  rota  2592 mm
   +2368 ms T        D/C/E/F  99  98  99  98  komut  785/ 514  yon   +149 rota   +149 hata   -0  rota  2596 mm
   +2381 ms T        D/C/E/F  99  99  99  98  komut  778/ 521  yon   +150 rota   +151 hata   -2  rota  2600 mm
   +2394 ms T        D/C/E/F  99  99  99  98  komut  773/ 526  yon   +150 rota   +151 hata   -1  rota  2600 mm
   +2407 ms T        D/C/E/F  99  99  99  98  komut  743/ 556  yon   +151 rota   +151 hata   -0  rota  2600 mm
   +2420 ms T        D/C/E/F  99  99  99  98  komut  705/ 594  yon   +152 rota   +151 hata   +0  rota  2600 mm
   +2430 ms T        D/C/E/F  99  99  44  98  komut  791/ 508  yon   +152 rota   +151 hata   +1  rota  2600 mm
   +2443 ms T        D/C/E/F  99  99   0  98  komut  817/ 482  yon   +152 rota   +151 hata   +1  rota  2600 mm
   +2453 ms T        D/C/E/F  99  99  15  98  komut  777/ 522  yon   +152 rota   +151 hata   +1  rota  2600 mm
   +2466 ms T        D/C/E/F  99  99  99  53  komut  614/ 685  yon   +152 rota   +151 hata   +1  rota  2600 mm
   +2473 ms SAG_BAS  D/C/E/F  99  99  99   1  komut  792/ 283  yon   +152 rota   +151 hata   +1  rota  2600 mm
   +2483 ms SAG      D/C/E/F  99  99  99   0  komut  792/ 283  yon   +152 rota   +151 hata   +1  rota  2600 mm
   +2493 ms SAG      D/C/E/F  99  99  98  21  komut  792/ 283  yon   +152 rota   +151 hata   +1  rota  2600 mm
   +2504 ms SAG      D/C/E/F  99  99  98  98  komut  792/ 283  yon   +151 rota   +151 hata   +0  rota  2600 mm
   +2515 ms SAG      D/C/E/F  99  99  98  98  komut  792/ 283  yon   +151 rota   +151 hata   -0  rota  2600 mm
   +2538 ms SAG      D/C/E/F  99  99  98  98  komut  792/ 283  yon   +150 rota   +151 hata   -1  rota  2600 mm
   +2550 ms SAG      D/C/E/F  98  99  98  98  komut  792/ 283  yon   +148 rota   +151 hata   -3  rota  2600 mm
   +2563 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 283  yon   +147 rota   +152 hata   -5  rota  2600 mm
   +2575 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 283  yon   +145 rota   +151 hata   -6  rota  2600 mm
   +2585 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 283  yon   +143 rota   +151 hata   -8  rota  2600 mm
   +2597 ms SAG      D/C/E/F  98  99  99  98  komut  792/ 283  yon   +141 rota   +151 hata  -10  rota  2600 mm
   +2607 ms SAG      D/C/E/F  98  99  99  98  komut  792/ 283  yon   +139 rota   +151 hata  -13  rota  2600 mm
   +2619 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 283  yon   +136 rota   +151 hata  -15  rota  2600 mm
   +2629 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 283  yon   +134 rota   +151 hata  -17  rota  2600 mm
   +2640 ms SAG      D/C/E/F  98  99  98  98  komut  792/ 283  yon   +132 rota   +151 hata  -19  rota  2600 mm
   +2652 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon   +129 rota   +153 hata  -24  rota  2602 mm
   +2663 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon   +126 rota   +155 hata  -29  rota  2607 mm
   +2675 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon   +123 rota   +153 hata  -30  rota  2603 mm
   +2686 ms SAG      D/C/E/F  98  98  98  90  komut  792/ 283  yon   +120  (ROTADAN KOPUK)
   +2697 ms SAG      D/C/E/F  98  98  98   4  komut  792/ 283  yon   +118  (ROTADAN KOPUK)
   +2709 ms SAG      D/C/E/F  98  98  98   1  komut  792/ 283  yon   +115  (ROTADAN KOPUK)
   +2720 ms SAG      D/C/E/F  98  98  98  99  komut  792/ 283  yon   +112  (ROTADAN KOPUK)
   +2732 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon   +109  (ROTADAN KOPUK)
   +2742 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon   +106  (ROTADAN KOPUK)
   +2747 ms SAG      D/C/E/F  98  98  46  98  komut  792/ 283  yon   +105  (ROTADAN KOPUK)
   +2758 ms SAG_BIT  D/C/E/F  98  98   0  98  komut -220/ 729  yon   +102  (ROTADAN KOPUK)
   +2768 ms T        D/C/E/F  98  98   1  98  komut -220/ 729  yon   +100  (ROTADAN KOPUK)
   +2778 ms T        D/C/E/F  98  98  74  98  komut -220/ 729  yon    +98  (ROTADAN KOPUK)
   +2788 ms T        D/C/E/F  98  98  98  98  komut -220/ 729  yon    +95  (ROTADAN KOPUK)
   +2798 ms T        D/C/E/F  98  98  98  98  komut -220/ 729  yon    +93  (ROTADAN KOPUK)
   +2808 ms T        D/C/E/F  98  61  98  98  komut -220/ 729  yon    +92  (ROTADAN KOPUK)
   +2818 ms T        D/C/E/F  98   2  98  98  komut  291/ 852  yon    +90  (ROTADAN KOPUK)
   +2831 ms T        D/C/E/F  98   1  98  98  komut  393/ 810  yon    +89  (ROTADAN KOPUK)
   +2844 ms T        D/C/E/F  98   1  98  98  komut  594/ 669  yon    +89  (ROTADAN KOPUK)
   +2857 ms T        D/C/E/F  98   1  98  98  komut  723/ 576  yon    +90  (ROTADAN KOPUK)
   +2869 ms T        D/C/E/F  98   1  98  98  komut  796/ 503  yon    +92  (ROTADAN KOPUK)
   +2879 ms T        D/C/E/F  98  14  98  98  komut  871/ 428  yon    +93  (ROTADAN KOPUK)
   +2891 ms T        D/C/E/F  98  99  98  98  komut  930/ 370  yon    +95  (ROTADAN KOPUK)
   +2903 ms T        D/C/E/F  98  98  98  98  komut  930/ 370  yon    +98  (ROTADAN KOPUK)
   +2916 ms T        D/C/E/F  98  98  56  98  komut  930/ 370  yon   +100  (ROTADAN KOPUK)
   +2929 ms T        D/C/E/F  98  98   0  98  komut  930/ 370  yon   +101  (ROTADAN KOPUK)
   +2941 ms T        D/C/E/F  98  98   1  98  komut  930/ 370  yon   +103  (ROTADAN KOPUK)
   +2954 ms T        D/C/E/F  98  98  13  98  komut  865/ 434  yon   +104  (ROTADAN KOPUK)
   +2964 ms T        D/C/E/F  97  97  58  98  komut  764/ 535  yon   +104  (ROTADAN KOPUK)
   +2977 ms T        D/C/E/F  97  98  96  98  komut  656/ 643  yon   +105  (ROTADAN KOPUK)
   +2990 ms T        D/C/E/F  98  98  98  98  komut  619/ 680  yon   +105  (ROTADAN KOPUK)
   +3002 ms T        D/C/E/F  97  97  98  98  komut  596/ 703  yon   +104  (ROTADAN KOPUK)
   +3015 ms T        D/C/E/F  97  97  98  98  komut  567/ 732  yon   +104  (ROTADAN KOPUK)
   +3028 ms T        D/C/E/F  97  98  98  98  komut  540/ 759  yon   +103  (ROTADAN KOPUK)
   +3040 ms T        D/C/E/F  98  98  98  98  komut  531/ 768  yon   +103  (ROTADAN KOPUK)
   +3052 ms T        D/C/E/F  98  98  98  98  komut  537/ 762  yon   +102  (ROTADAN KOPUK)
   +3062 ms T        D/C/E/F  98  98  98  98  komut  548/ 751  yon   +101  (ROTADAN KOPUK)
   +3072 ms T        D/C/E/F  98  98  98  98  komut  573/ 726  yon   +101  (ROTADAN KOPUK)
   +3084 ms T        D/C/E/F  98  98  98  98  komut  614/ 685  yon   +101  (ROTADAN KOPUK)
   +3097 ms T        D/C/E/F  98  98  98  98  komut  655/ 644  yon   +100  (ROTADAN KOPUK)
   +3109 ms T        D/C/E/F  98  98  98  98  komut  696/ 603  yon   +101  (ROTADAN KOPUK)
   +3122 ms T        D/C/E/F  98  98  98  98  komut  718/ 581  yon   +101  (ROTADAN KOPUK)
   +3135 ms T        D/C/E/F  98  98  98  98  komut  744/ 555  yon   +101  (ROTADAN KOPUK)
   +3147 ms T        D/C/E/F  98  97  98  98  komut  733/ 566  yon   +102  (ROTADAN KOPUK)
   +3157 ms T        D/C/E/F  98  97  98  98  komut  729/ 570  yon   +102  (ROTADAN KOPUK)
   +3172 ms T        D/C/E/F  98  97  98  97  komut  706/ 593  yon   +103  (ROTADAN KOPUK)
   +3181 ms SAG_BAS  D/C/E/F  98  97  98  31  komut  792/ 283  yon   +103  (ROTADAN KOPUK)
   +3192 ms SAG      D/C/E/F  98  98  98  11  komut  792/ 283  yon   +103  (ROTADAN KOPUK)
   +3205 ms SAG      D/C/E/F  98  97  98   2  komut  792/ 283  yon   +103  (ROTADAN KOPUK)
   +3216 ms SAG      D/C/E/F  98  97  98   1  komut  792/ 283  yon   +103  (ROTADAN KOPUK)
   +3226 ms SAG      D/C/E/F  97  97  97   0  komut  792/ 283  yon   +103  (ROTADAN KOPUK)
   +3236 ms SAG      D/C/E/F  97  97  97   0  komut  792/ 283  yon   +103  (ROTADAN KOPUK)
   +3247 ms SAG      D/C/E/F  98  97  97   0  komut  792/ 283  yon   +102  (ROTADAN KOPUK)
   +3259 ms SAG      D/C/E/F  98  98  97   8  komut  792/ 283  yon   +102  (ROTADAN KOPUK)
   +3272 ms SAG      D/C/E/F  98  98  98  99  komut  792/ 283  yon   +101  (ROTADAN KOPUK)
   +3283 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon   +100  (ROTADAN KOPUK)
   +3294 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +98  (ROTADAN KOPUK)
   +3305 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +97  (ROTADAN KOPUK)
   +3315 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +95  (ROTADAN KOPUK)
   +3326 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +93  (ROTADAN KOPUK)
   +3337 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +91  (ROTADAN KOPUK)
   +3348 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +89  (ROTADAN KOPUK)
   +3360 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +86  (ROTADAN KOPUK)
   +3372 ms SAG      D/C/E/F  98  97  98  98  komut  792/ 283  yon    +84  (ROTADAN KOPUK)
   +3384 ms SAG      D/C/E/F  98  97  98  98  komut  792/ 283  yon    +81  (ROTADAN KOPUK)
   +3395 ms SAG      D/C/E/F  98  97  97  98  komut  792/ 283  yon    +78  (ROTADAN KOPUK)
   +3408 ms SAG      D/C/E/F  98  97  98  98  komut  792/ 283  yon    +75  (ROTADAN KOPUK)
   +3419 ms SAG      D/C/E/F  98  98  97  98  komut  792/ 283  yon    +72  (ROTADAN KOPUK)
   +3430 ms SAG      D/C/E/F  97  97  97  98  komut  792/ 283  yon    +69  (ROTADAN KOPUK)
   +3442 ms SAG      D/C/E/F  97  97  97  98  komut  792/ 283  yon    +66  (ROTADAN KOPUK)
   +3452 ms SAG      D/C/E/F  97  97  97  98  komut  792/ 283  yon    +64  (ROTADAN KOPUK)
   +3464 ms SAG      D/C/E/F  98  98  97  98  komut  792/ 283  yon    +61  (ROTADAN KOPUK)
   +3476 ms SAG      D/C/E/F  98  98  97  98  komut  792/ 283  yon    +58  (ROTADAN KOPUK)
   +3486 ms SAG      D/C/E/F  98  98  97  98  komut  792/ 283  yon    +55  (ROTADAN KOPUK)
   +3497 ms SAG      D/C/E/F  98  98  97  98  komut  792/ 283  yon    +52  (ROTADAN KOPUK)
   +3517 ms SAG      D/C/E/F  98  98  97  98  komut  792/ 283  yon    +51  (ROTADAN KOPUK)
   +3529 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +45  (ROTADAN KOPUK)
   +3541 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +42  (ROTADAN KOPUK)
   +3553 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +39  (ROTADAN KOPUK)
   +3564 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +37  (ROTADAN KOPUK)
   +3574 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +35  (ROTADAN KOPUK)
   +3585 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon    +32  (ROTADAN KOPUK)
   +3596 ms SAG      D/C/E/F  98  98  98  99  komut  792/ 283  yon    +30  (ROTADAN KOPUK)
   +3607 ms SAG      D/C/E/F  98  98  98  52  komut  792/ 283  yon    +27  (ROTADAN KOPUK)
   +3619 ms SAG      D/C/E/F  98  98  98   2  komut  792/ 283  yon    +25  (ROTADAN KOPUK)
   +3631 ms SAG      D/C/E/F  98  98  98  18  komut  792/ 283  yon    +22  (ROTADAN KOPUK)
   +3641 ms SAG      D/C/E/F  98  98  98  99  komut  792/ 283  yon    +20  (ROTADAN KOPUK)
   +3652 ms SAG      D/C/E/F  98  98  98  99  komut  792/ 283  yon    +17  (ROTADAN KOPUK)
   +3664 ms SAG      D/C/E/F  98  98  98  99  komut  792/ 283  yon    +15  (ROTADAN KOPUK)
   +3674 ms SAG      D/C/E/F  98  98  32  99  komut  792/ 283  yon    +12  (ROTADAN KOPUK)
   +3685 ms SAG_BIT  D/C/E/F  98  99   0  99  komut -220/ 729  yon    +10  (ROTADAN KOPUK)
   +3695 ms T        D/C/E/F  98  99   1  99  komut -220/ 729  yon     +7  (ROTADAN KOPUK)
   +3706 ms T        D/C/E/F  98  99  95  99  komut -220/ 729  yon     +5  (ROTADAN KOPUK)
   +3716 ms T        D/C/E/F  98  99  99  99  komut -220/ 729  yon     +3  (ROTADAN KOPUK)
   +3727 ms T        D/C/E/F  98  99  99  99  komut -220/ 729  yon     +1  (ROTADAN KOPUK)
   +3737 ms T        D/C/E/F  98   9  99  99  komut  291/ 852  yon     -1  (ROTADAN KOPUK)
   +3747 ms T        D/C/E/F  99   1  99  99  komut  321/ 882  yon     -2  (ROTADAN KOPUK)
   +3760 ms T        D/C/E/F  99   0  99  99  komut  465/ 798  yon     -3  (ROTADAN KOPUK)
   +3773 ms T        D/C/E/F  99   1  99  99  komut  633/ 666  yon     -3  (ROTADAN KOPUK)
   +3786 ms T        D/C/E/F  98   0  99  99  komut  754/ 545  yon     -2  (ROTADAN KOPUK)
   +3798 ms T        D/C/E/F  98   2  99  99  komut  818/ 481  yon     +0  (ROTADAN KOPUK)
   +3811 ms T        D/C/E/F  98  52  99  99  komut  928/ 371  yon     +2  (ROTADAN KOPUK)
   +3823 ms T        D/C/E/F  98  99  99  99  komut  930/ 370  yon     +4  (ROTADAN KOPUK)
   +3833 ms T        D/C/E/F  98  99  99  99  komut  930/ 370  yon     +6  (ROTADAN KOPUK)
   +3846 ms T        D/C/E/F  98  99  82  99  komut  930/ 370  yon     +8  (ROTADAN KOPUK)
   +3859 ms T        D/C/E/F  98  99   0  99  komut  930/ 370  yon    +10  (ROTADAN KOPUK)
   +3872 ms T        D/C/E/F  98  98   0  99  komut  930/ 370  yon    +11  (ROTADAN KOPUK)
   +3885 ms T        D/C/E/F  97  98   1  99  komut  878/ 421  yon    +12  (ROTADAN KOPUK)
   +3897 ms T        D/C/E/F  97  98  40  99  komut  768/ 531  yon    +12  (ROTADAN KOPUK)
   +3909 ms T        D/C/E/F  97  98  56  99  komut  681/ 618  yon    +13  (ROTADAN KOPUK)
   +3922 ms T        D/C/E/F  97  98  66  99  komut  640/ 659  yon    +12  (ROTADAN KOPUK)
   +3934 ms T        D/C/E/F  98  98  68  99  komut  610/ 689  yon    +12  (ROTADAN KOPUK)
   +3944 ms T        D/C/E/F  98  98  65  98  komut  586/ 713  yon    +12  (ROTADAN KOPUK)
   +3954 ms T        D/C/E/F  98  99  57  98  komut  592/ 707  yon    +11  (ROTADAN KOPUK)
   +3964 ms T        D/C/E/F  98  99  46  99  komut  593/ 706  yon    +10  (ROTADAN KOPUK)
   +3977 ms T        D/C/E/F  98  99  16  99  komut  627/ 672  yon    +10  (ROTADAN KOPUK)
   +3990 ms T        D/C/E/F  98  99   6  99  komut  634/ 665  yon     +9  (ROTADAN KOPUK)
   +4002 ms T        D/C/E/F  98  99   5  99  komut  641/ 658  yon     +8  (ROTADAN KOPUK)
   +4015 ms T        D/C/E/F  98  99   3  99  komut  663/ 636  yon     +7  (ROTADAN KOPUK)
   +4027 ms T        D/C/E/F  98  99   4  99  komut  676/ 623  yon     +6  (ROTADAN KOPUK)
   +4040 ms T        D/C/E/F  98  52   4  99  komut  640/ 659  yon     +5  (ROTADAN KOPUK)
   +4049 ms SOL_BAS  D/C/E/F  12  52   5  99  komut  283/ 792  yon     +5  (ROTADAN KOPUK)
   +4061 ms SOL      D/C/E/F   0   1  25  99  komut  190/ 792  yon     +5  (ROTADAN KOPUK)
   +4074 ms SOL      D/C/E/F  99  72  99  99  komut  190/ 792  yon     +5  (ROTADAN KOPUK)
   +4085 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon     +5  (ROTADAN KOPUK)
   +4095 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon     +5  (ROTADAN KOPUK)
   +4107 ms SOL      D/C/E/F  97  99  98  99  komut  190/ 792  yon     +5  (ROTADAN KOPUK)
   +4119 ms SOL      D/C/E/F  97  99  98  99  komut  190/ 792  yon     +6  (ROTADAN KOPUK)
   +4131 ms SOL      D/C/E/F  97  99  98  99  komut  190/ 792  yon     +6  (ROTADAN KOPUK)
   +4142 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon     +7  (ROTADAN KOPUK)
   +4153 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon     +8  (ROTADAN KOPUK)
   +4163 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon     +9  (ROTADAN KOPUK)
   +4174 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon    +11  (ROTADAN KOPUK)
   +4185 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon    +13  (ROTADAN KOPUK)
   +4197 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon    +15  (ROTADAN KOPUK)
   +4207 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon    +17  (ROTADAN KOPUK)
   +4218 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon    +20  (ROTADAN KOPUK)
   +4229 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon    +23  (ROTADAN KOPUK)
   +4240 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon    +26  (ROTADAN KOPUK)
   +4251 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon    +29  (ROTADAN KOPUK)
   +4262 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon    +32  (ROTADAN KOPUK)
   +4274 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon    +36  (ROTADAN KOPUK)
   +4286 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon    +39  (ROTADAN KOPUK)
   +4296 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon    +42  (ROTADAN KOPUK)
   +4308 ms SOL      D/C/E/F  97  98  98  98  komut  190/ 792  yon    +46  (ROTADAN KOPUK)
   +4320 ms SOL      D/C/E/F  97  98  97  98  komut  190/ 792  yon    +50  (ROTADAN KOPUK)
   +4330 ms SOL      D/C/E/F  97  98  97  98  komut  190/ 792  yon    +53  (ROTADAN KOPUK)
   +4340 ms SOL      D/C/E/F  97  98  97  98  komut  190/ 792  yon    +56  (ROTADAN KOPUK)
   +4353 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon    +59  (ROTADAN KOPUK)
   +4364 ms SOL      D/C/E/F  98  98  97  97  komut  190/ 792  yon    +62  (ROTADAN KOPUK)
   +4376 ms SOL      D/C/E/F   0  98  97  97  komut  190/ 792  yon    +65  (ROTADAN KOPUK)
   +4386 ms SOL      D/C/E/F   0  98  97  97  komut  190/ 792  yon    +68  (ROTADAN KOPUK)
   +4396 ms SOL      D/C/E/F  28  98  97  97  komut  190/ 792  yon    +70  (ROTADAN KOPUK)
   +4408 ms SOL      D/C/E/F  99  98  97  97  komut  190/ 792  yon    +73  (ROTADAN KOPUK)
   +4418 ms SOL      D/C/E/F  98  98  97  97  komut  190/ 792  yon    +76  (ROTADAN KOPUK)
   +4431 ms SOL      D/C/E/F  98  83  97  97  komut  190/ 792  yon    +79  (ROTADAN KOPUK)
   +4437 ms SOL      D/C/E/F  98   1  97  97  komut  190/ 792  yon    +80  (ROTADAN KOPUK)
   +4448 ms SOL_BIT  D/C/E/F  98   0  97  97  komut  729/-220  yon    +84  (ROTADAN KOPUK)
   +4460 ms T        D/C/E/F  98  93  97  97  komut  729/-220  yon    +86  (ROTADAN KOPUK)
   +4471 ms T        D/C/E/F  98  98  98  97  komut  729/-220  yon    +89  (ROTADAN KOPUK)
   +4482 ms T        D/C/E/F  98  98   0  97  komut  729/-220  yon    +92  (ROTADAN KOPUK)
   +4507 ms T        D/C/E/F  98  98   0  98  komut  729/-220  yon    +94  (ROTADAN KOPUK)
   +4517 ms T        D/C/E/F  97  97  98  97  komut  701/ 442  yon    +98  (ROTADAN KOPUK)
   +4530 ms T        D/C/E/F  97  97  98  98  komut  691/ 512  yon    +99  (ROTADAN KOPUK)
   +4541 ms T        D/C/E/F  97  98  98  98  komut  531/ 732  yon    +99  (ROTADAN KOPUK)
   +4553 ms T        D/C/E/F  98  98  98  98  komut  478/ 821  yon    +98  (ROTADAN KOPUK)
   +4563 ms T        D/C/E/F  98  98  98  98  komut  431/ 868  yon    +97  (ROTADAN KOPUK)
   +4576 ms T        D/C/E/F  97  98  98  97  komut  390/ 909  yon    +96  (ROTADAN KOPUK)
   +4588 ms T        D/C/E/F  97  97  59  97  komut  437/ 862  yon    +94  (ROTADAN KOPUK)
   +4600 ms T        D/C/E/F  97  97   0  97  komut  556/ 743  yon    +93  (ROTADAN KOPUK)
   +4613 ms T        D/C/E/F  98  98   0  97  komut  555/ 744  yon    +91  (ROTADAN KOPUK)
   +4626 ms T        D/C/E/F  98  98   4  97  komut  596/ 703  yon    +90  (ROTADAN KOPUK)
   +4638 ms T        D/C/E/F  97  97  84  97  komut  538/ 761  yon    +89  (ROTADAN KOPUK)
   +4651 ms T        D/C/E/F  97  97  98  97  komut  575/ 724  yon    +88  (ROTADAN KOPUK)
   +4662 ms T        D/C/E/F  97  97  97  97  komut  626/ 673  yon    +88  (ROTADAN KOPUK)
   +4672 ms T        D/C/E/F  97  97  97  97  komut  666/ 633  yon    +88  (ROTADAN KOPUK)
   +4685 ms T        D/C/E/F  97  98  97  97  komut  679/ 620  yon    +88  (ROTADAN KOPUK)
   +4698 ms T        D/C/E/F  97  97  97  97  komut  698/ 601  yon    +88  (ROTADAN KOPUK)
   +4711 ms T        D/C/E/F  97  97  97  97  komut  683/ 616  yon    +89  (ROTADAN KOPUK)
   +4722 ms T        D/C/E/F  97  97  97  97  komut  687/ 612  yon    +89  (ROTADAN KOPUK)
   +4732 ms T        D/C/E/F  97  97  98  97  komut  669/ 630  yon    +89  (ROTADAN KOPUK)
   +4745 ms T        D/C/E/F  97  97  98  97  komut  653/ 646  yon    +89  (ROTADAN KOPUK)
   +4757 ms T        D/C/E/F  97  97  98  97  komut  635/ 664  yon    +89  (ROTADAN KOPUK)
   +4767 ms T        D/C/E/F  97  97  97  97  komut  623/ 676  yon    +89  (ROTADAN KOPUK)
   +4777 ms T        D/C/E/F  97  97  97  97  komut  618/ 681  yon    +89 rota   +135 hata  -46  rota  1432 mm
   +4789 ms T        D/C/E/F  97  97  97  97  komut  610/ 689  yon    +88 rota   +135 hata  -46  rota  1425 mm
   +4803 ms T        D/C/E/F  97  98  97  97  komut  604/ 695  yon    +88 rota   +135 hata  -46  rota  1418 mm
   +4814 ms T        D/C/E/F  97  98  97  97  komut  614/ 685  yon    +88 rota   +134 hata  -46  rota  1411 mm
   +4827 ms T        D/C/E/F  98  98  97  97  komut  617/ 682  yon    +88 rota   +134 hata  -46  rota  1407 mm
   +4839 ms T        D/C/E/F  98  98  97  97  komut  632/ 667  yon    +88 rota   +130 hata  -43  rota  1397 mm
   +4849 ms T        D/C/E/F  98  98  97  97  komut  634/ 665  yon    +88 rota   +127 hata  -39  rota  1391 mm
   +4862 ms T        D/C/E/F  97  98  97  97  komut  648/ 651  yon    +87 rota   +123 hata  -36  rota  1386 mm
   +4872 ms T        D/C/E/F  97  98  97  97  komut  666/ 633  yon    +87 rota   +119 hata  -32  rota  1381 mm
   +4882 ms T        D/C/E/F  97  98  97  97  komut  671/ 628  yon    +88 rota   +113 hata  -25  rota  1374 mm
   +4895 ms T        D/C/E/F  97  98  97  97  komut  683/ 616  yon    +88 rota   +106 hata  -18  rota  1366 mm
   +4907 ms T        D/C/E/F  97  98  97  97  komut  682/ 617  yon    +88 rota   +100 hata  -12  rota  1359 mm
   +4917 ms T        D/C/E/F  97  98  97  97  komut  678/ 621  yon    +88 rota    +97 hata   -9  rota  1354 mm
   +4930 ms T        D/C/E/F  97  98  97  97  komut  674/ 625  yon    +88 rota    +93 hata   -4  rota  1344 mm
   +4941 ms T        D/C/E/F  97  98  97  97  komut  663/ 636  yon    +88 rota    +91 hata   -3  rota  1339 mm
   +4954 ms T        D/C/E/F  97  97  97  97  komut  658/ 641  yon    +88 rota    +90 hata   -1  rota  1329 mm
   +4967 ms T        D/C/E/F  97  92  97  97  komut  617/ 682  yon    +88 rota    +89 hata   -1  rota  1323 mm
   +4977 ms T        D/C/E/F  97  83  97  97  komut  606/ 693  yon    +88 rota    +89 hata   -1  rota  1317 mm
   +4989 ms T        D/C/E/F  97  65  97  97  komut  557/ 742  yon    +88 rota    +89 hata   -1  rota  1308 mm
   +5001 ms T        D/C/E/F  97  45  97  97  komut  526/ 773  yon    +88 rota    +89 hata   -1  rota  1302 mm
   +5013 ms T        D/C/E/F  97   6  97  97  komut  468/ 831  yon    +88 rota    +89 hata   -2  rota  1295 mm
   +5026 ms T        D/C/E/F  97   2  97  97  komut  489/ 810  yon    +87 rota    +89 hata   -2  rota  1287 mm
   +5038 ms T        D/C/E/F  98   2  97  97  komut  507/ 792  yon    +87 rota    +89 hata   -2  rota  1280 mm
   +5051 ms T        D/C/E/F  98   1  97  97  komut  524/ 775  yon    +87 rota    +89 hata   -2  rota  1274 mm
   +5063 ms T        D/C/E/F  98   1  97  97  komut  546/ 753  yon    +87 rota    +90 hata   -2  rota  1265 mm
   +5073 ms T        D/C/E/F  98   1  97  97  komut  561/ 738  yon    +87 rota    +90 hata   -2  rota  1261 mm
   +5086 ms T        D/C/E/F  98   1  97  97  komut  586/ 713  yon    +88 rota    +90 hata   -2  rota  1253 mm
   +5099 ms T        D/C/E/F  98   1  97  97  komut  605/ 694  yon    +88 rota    +90 hata   -1  rota  1244 mm
   +5111 ms T        D/C/E/F  98   2  97  97  komut  626/ 673  yon    +89 rota    +90 hata   -1  rota  1239 mm
   +5122 ms T        D/C/E/F  98   2  97  97  komut  620/ 679  yon    +89 rota    +90 hata   -0  rota  1232 mm
   +5133 ms T        D/C/E/F  98   3  97  97  komut  638/ 661  yon    +90 rota    +90 hata   +0  rota  1226 mm
   +5146 ms T        D/C/E/F  98  11  97  97  komut  643/ 656  yon    +91 rota    +90 hata   +1  rota  1219 mm
   +5159 ms T        D/C/E/F  98  35  97  97  komut  688/ 611  yon    +91 rota    +90 hata   +2  rota  1210 mm
   +5172 ms T        D/C/E/F  98  93  97  97  komut  762/ 537  yon    +92 rota    +90 hata   +3  rota  1204 mm
   +5182 ms T        D/C/E/F  98  98  97  97  komut  768/ 531  yon    +93 rota    +90 hata   +3  rota  1198 mm
   +5194 ms T        D/C/E/F  98  98  98  97  komut  749/ 550  yon    +94 rota    +90 hata   +4  rota  1189 mm
   +5204 ms T        D/C/E/F  98  98  98  97  komut  751/ 548  yon    +94 rota    +90 hata   +4  rota  1182 mm
   +5216 ms T        D/C/E/F  98  98  98  98  komut  748/ 551  yon    +95 rota    +90 hata   +5  rota  1176 mm
   +5229 ms T        D/C/E/F  98  98  98  98  komut  732/ 567  yon    +95 rota    +90 hata   +6  rota  1166 mm
   +5239 ms T        D/C/E/F  98  98  98  98  komut  686/ 613  yon    +96 rota    +90 hata   +6  rota  1159 mm
   +5252 ms T        D/C/E/F  98  98  98  97  komut  682/ 617  yon    +96 rota    +90 hata   +6  rota  1153 mm
   +5265 ms T        D/C/E/F  98  98  98  98  komut  662/ 637  yon    +96 rota    +90 hata   +6  rota  1145 mm
   +5277 ms T        D/C/E/F  98  98  98  98  komut  637/ 662  yon    +96 rota    +90 hata   +6  rota  1139 mm
   +5287 ms T        D/C/E/F  98  98  98  98  komut  630/ 669  yon    +96 rota    +90 hata   +6  rota  1132 mm
   +5300 ms T        D/C/E/F  98  98  98  98  komut  618/ 681  yon    +96 rota    +90 hata   +6  rota  1124 mm
   +5313 ms T        D/C/E/F  98  98  98  98  komut  604/ 695  yon    +96 rota    +90 hata   +6  rota  1118 mm
   +5326 ms T        D/C/E/F  98  98  98  98  komut  609/ 690  yon    +95 rota    +90 hata   +6  rota  1111 mm
   +5338 ms T        D/C/E/F  98  98  98  98  komut  600/ 699  yon    +95 rota    +90 hata   +5  rota  1104 mm
   +5351 ms T        D/C/E/F  98  98  98  98  komut  596/ 703  yon    +95 rota    +90 hata   +5  rota  1097 mm
   +5361 ms T        D/C/E/F  98  98  98  98  komut  602/ 697  yon    +94 rota    +90 hata   +5  rota  1090 mm
   +5371 ms T        D/C/E/F  98  98  98  98  komut  615/ 684  yon    +94 rota    +90 hata   +5  rota  1084 mm
   +5384 ms T        D/C/E/F  98  98  98  98  komut  613/ 686  yon    +94 rota    +90 hata   +4  rota  1075 mm
   +5394 ms T        D/C/E/F  98  98  98  98  komut  623/ 676  yon    +94 rota    +90 hata   +4  rota  1069 mm
   +5407 ms T        D/C/E/F  98  98  97  97  komut  652/ 647  yon    +94 rota    +90 hata   +4  rota  1063 mm
   +5426 ms T        D/C/E/F  98  98  97  97  komut  654/ 645  yon    +94 rota    +90 hata   +4  rota  1060 mm
   +5432 ms SOL_BAS  D/C/E/F  21  84  98  97  komut  283/ 792  yon    +94 rota    +90 hata   +4  rota  1049 mm
   +5443 ms SOL      D/C/E/F   3   5  98  98  komut  190/ 792  yon    +94 rota    +90 hata   +4  rota  1040 mm
   +5455 ms SOL      D/C/E/F   7  88  98  98  komut  190/ 792  yon    +94 rota    +90 hata   +5  rota  1035 mm
   +5466 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon    +95 rota    +90 hata   +5  rota  1030 mm
   +5479 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon    +95 rota    +90 hata   +5  rota  1022 mm
   +5490 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon    +96 rota    +91 hata   +4  rota  1017 mm
   +5502 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon    +96 rota    +94 hata   +2  rota  1010 mm
   +5512 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon    +97 rota    +95 hata   +2  rota  1008 mm
   +5522 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon    +98 rota    +95 hata   +2  rota  1008 mm
   +5535 ms SOL      D/C/E/F  98  97  97  98  komut  190/ 792  yon    +99 rota    +99 hata   -0  rota  1004 mm
   +5546 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon   +100 rota   +103 hata   -3  rota  1000 mm
   +5558 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +102 rota   +103 hata   -1  rota  1000 mm
   +5569 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +104 rota   +103 hata   +1  rota  1000 mm
   +5579 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +106 rota   +103 hata   +3  rota  1000 mm
   +5591 ms SOL      D/C/E/F  98  97  97  98  komut  190/ 792  yon   +109 rota   +105 hata   +4  rota   999 mm
   +5603 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +112 rota   +112 hata   +0  rota   994 mm
   +5613 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +114 rota   +115 hata   -0  rota   992 mm
   +5623 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +118 rota   +115 hata   +3  rota   992 mm
   +5635 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +121 rota   +122 hata   -1  rota   988 mm
   +5645 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon   +124 rota   +129 hata   -5  rota   984 mm
   +5657 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon   +127 rota   +128 hata   -1  rota   984 mm
   +5668 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon   +131 rota   +128 hata   +2  rota   984 mm
   +5680 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +134 rota   +129 hata   +5  rota   984 mm
   +5691 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +137 rota   +132 hata   +5  rota   982 mm
   +5702 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +141 rota   +141 hata   -0  rota   977 mm
   +5715 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +145 rota   +143 hata   +1  rota   976 mm
   +5725 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +147 rota   +143 hata   +4  rota   976 mm
   +5737 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +151 rota   +152 hata   -1  rota   971 mm
   +5747 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +154 rota   +157 hata   -3  rota   968 mm
   +5759 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +157 rota   +157 hata   -0  rota   968 mm
   +5771 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +160 rota   +158 hata   +1  rota   967 mm
   +5783 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +163 rota   +165 hata   -2  rota   962 mm
   +5793 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +165 rota   +169 hata   -3  rota   958 mm
   +5803 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +168 rota   +172 hata   -4  rota   954 mm
   +5815 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +171 rota   +175 hata   -4  rota   951 mm
   +5826 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +174 rota   +177 hata   -3  rota   947 mm
   +5837 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +177 rota   +178 hata   -1  rota   941 mm
   +5848 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +180 rota   +179 hata   +0  rota   937 mm
   +5858 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +183 rota   +181 hata   +2  rota   934 mm
   +5868 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +185 rota   +181 hata   +5  rota   930 mm
   +5879 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +188 rota   +181 hata   +7  rota   926 mm
   +5890 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +191 rota   +181 hata  +10  rota   922 mm
   +5901 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +194 rota   +180 hata  +14  rota   917 mm
   +5911 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +197 rota   +181 hata  +17  rota   913 mm
   +5922 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +200 rota   +181 hata  +19  rota   910 mm
   +5934 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +203 rota   +180 hata  +23  rota   905 mm
   +5944 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +206 rota   +181 hata  +25  rota   902 mm
   +5957 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +210 rota   +180 hata  +29  rota   896 mm
   +5970 ms SOL      D/C/E/F  96  99  99  97  komut  190/ 792  yon   +213 rota   +185 hata  +29  rota   962 mm
   +5981 ms SOL      D/C/E/F   1  99  99  97  komut  190/ 792  yon   +217  (ROTADAN KOPUK)
   +5992 ms SOL      D/C/E/F  98  99  99  98  komut  190/ 792  yon   +220  (ROTADAN KOPUK)
   +6003 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +223  (ROTADAN KOPUK)
   +6015 ms SOL      D/C/E/F  99  94  99  97  komut  190/ 792  yon   +226  (ROTADAN KOPUK)
   +6024 ms SOL      D/C/E/F  99   1  99  97  komut  190/ 792  yon   +228  (ROTADAN KOPUK)
   +6037 ms SOL_BIT  D/C/E/F  99   5  99  98  komut  729/-220  yon   +231  (ROTADAN KOPUK)
   +6048 ms T        D/C/E/F  99 100  99  98  komut  729/-220  yon   +234  (ROTADAN KOPUK)
   +6060 ms T        D/C/E/F  99  99  99  98  komut  729/-220  yon   +237  (ROTADAN KOPUK)
   +6072 ms T        D/C/E/F  99  99  76  98  komut  729/-220  yon   +240  (ROTADAN KOPUK)
   +6084 ms T        D/C/E/F  99  99   3  98  komut  729/-220  yon   +242  (ROTADAN KOPUK)
   +6095 ms T        D/C/E/F  99  99  99  98  komut  817/ 326  yon   +244  (ROTADAN KOPUK)
   +6105 ms T        D/C/E/F  99  99  99  98  komut  742/ 461  yon   +245 rota   +225 hata  +20  rota  1943 mm
   +6117 ms T        D/C/E/F  99  99  99  98  komut  615/ 648  yon   +246 rota   +225 hata  +20  rota  1940 mm
   +6127 ms T        D/C/E/F  99  99  99  98  komut  549/ 750  yon   +246 rota   +225 hata  +21  rota  1936 mm
   +6139 ms T        D/C/E/F  99  99  99  98  komut  431/ 868  yon   +245 rota   +225 hata  +20  rota  1932 mm
   +6149 ms T        D/C/E/F  99  99  99  98  komut  371/ 928  yon   +244 rota   +225 hata  +19  rota  1927 mm
   +6162 ms T        D/C/E/F  99  99  39  98  komut  451/ 848  yon   +242 rota   +225 hata  +17  rota  1920 mm
   +6172 ms T        D/C/E/F  99  99  39  98  komut  450/ 849  yon   +240 rota   +225 hata  +16  rota  1916 mm
   +6184 ms T        D/C/E/F  99  99   0  98  komut  520/ 779  yon   +238 rota   +224 hata  +14  rota  1911 mm
   +6194 ms T        D/C/E/F  99  99   2  98  komut  535/ 764  yon   +237 rota   +225 hata  +13  rota  1905 mm
   +6207 ms T        D/C/E/F  99  99  51  98  komut  515/ 784  yon   +236 rota   +225 hata  +11  rota  1898 mm
   +6220 ms T        D/C/E/F  99  99  99  98  komut  538/ 761  yon   +235 rota   +225 hata  +10  rota  1892 mm
   +6234 ms T        D/C/E/F  99  99  99  98  komut  629/ 670  yon   +234 rota   +225 hata  +10  rota  1888 mm
   +6246 ms T        D/C/E/F  99  99  99  98  komut  691/ 608  yon   +234 rota   +225 hata  +10  rota  1881 mm
   +6259 ms T        D/C/E/F  99  99  99  98  komut  720/ 579  yon   +235 rota   +225 hata  +10  rota  1877 mm
   +6272 ms T        D/C/E/F  99  99  99  98  komut  729/ 570  yon   +235 rota   +225 hata  +11  rota  1870 mm
   +6285 ms T        D/C/E/F  99  99  92  98  komut  727/ 572  yon   +236 rota   +225 hata  +11  rota  1864 mm
   +6298 ms T        D/C/E/F  98  99  57  98  komut  757/ 542  yon   +236 rota   +225 hata  +11  rota  1859 mm
   +6311 ms T        D/C/E/F  98  99  52  97  komut  743/ 556  yon   +236 rota   +225 hata  +12  rota  1853 mm
   +6323 ms T        D/C/E/F  99  99  53  98  komut  709/ 590  yon   +236 rota   +225 hata  +12  rota  1847 mm
   +6337 ms T        D/C/E/F  99  99  60  98  komut  656/ 643  yon   +236 rota   +225 hata  +12  rota  1840 mm
   +6350 ms T        D/C/E/F  99  99  68  97  komut  641/ 658  yon   +236 rota   +225 hata  +11  rota  1833 mm
   +6360 ms T        D/C/E/F  99  99  84  97  komut  586/ 713  yon   +236 rota   +225 hata  +11  rota  1829 mm
   +6373 ms T        D/C/E/F  99  99  98  97  komut  560/ 739  yon   +235 rota   +225 hata  +10  rota  1822 mm
   +6386 ms T        D/C/E/F  99  99  99  97  komut  559/ 740  yon   +235 rota   +225 hata  +10  rota  1816 mm
   +6399 ms T        D/C/E/F  99  99  99  97  komut  569/ 730  yon   +234 rota   +225 hata   +9  rota  1810 mm
   +6411 ms T        D/C/E/F  99  99  98  97  komut  581/ 718  yon   +234 rota   +225 hata   +9  rota  1801 mm
   +6424 ms T        D/C/E/F  99  99  98  97  komut  600/ 699  yon   +233 rota   +225 hata   +8  rota  1796 mm
   +6446 ms T        D/C/E/F  99  99  98  97  komut  598/ 701  yon   +233 rota   +225 hata   +8  rota  1793 mm
   +6458 ms T        D/C/E/F  99  99  99  97  komut  641/ 658  yon   +233 rota   +225 hata   +8  rota  1776 mm
   +6470 ms T        D/C/E/F  98  99  99  98  komut  654/ 645  yon   +233 rota   +225 hata   +8  rota  1770 mm
   +6480 ms T        D/C/E/F  99  99  99  98  komut  655/ 644  yon   +233 rota   +225 hata   +8  rota  1764 mm
   +6493 ms T        D/C/E/F  99  99  99  98  komut  669/ 630  yon   +233 rota   +225 hata   +8  rota  1756 mm
   +6506 ms T        D/C/E/F  99  99  99  98  komut  670/ 629  yon   +233 rota   +225 hata   +8  rota  1749 mm
   +6519 ms T        D/C/E/F  99  99  99  98  komut  679/ 620  yon   +233 rota   +225 hata   +8  rota  1741 mm
   +6532 ms T        D/C/E/F  99  99  99  98  komut  678/ 621  yon   +233 rota   +225 hata   +8  rota  1732 mm
   +6540 ms SAG_BAS  D/C/E/F  99  99  99  29  komut  792/ 283  yon   +233 rota   +225 hata   +8  rota  1727 mm
   +6551 ms SAG      D/C/E/F  99  99   9   4  komut  792/ 190  yon   +233 rota   +225 hata   +9  rota  1719 mm
   +6563 ms SAG      D/C/E/F  99  99  30  10  komut  792/ 190  yon   +234 rota   +225 hata   +9  rota  1712 mm
   +6574 ms SAG      D/C/E/F  99  99  99  99  komut  792/ 190  yon   +234 rota   +225 hata   +9  rota  1706 mm
   +6586 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +234 rota   +225 hata   +9  rota  1699 mm
   +6596 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +234 rota   +225 hata   +9  rota  1693 mm
   +6607 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +234 rota   +225 hata   +9  rota  1689 mm
   +6618 ms SAG      D/C/E/F  99  99  98  98  komut  792/ 190  yon   +233 rota   +225 hata   +8  rota  1686 mm
   +6630 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +232 rota   +225 hata   +7  rota  1681 mm
   +6640 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +231 rota   +225 hata   +6  rota  1675 mm
   +6653 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +230 rota   +225 hata   +5  rota  1670 mm
   +6664 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +228 rota   +225 hata   +3  rota  1663 mm
   +6675 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +226 rota   +225 hata   +1  rota  1659 mm
   +6686 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +223 rota   +225 hata   -2  rota  1653 mm
   +6698 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +220 rota   +224 hata   -4  rota  1648 mm
   +6708 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +218 rota   +224 hata   -6  rota  1643 mm
   +6718 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +215 rota   +222 hata   -7  rota  1638 mm
   +6729 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +212 rota   +219 hata   -7  rota  1632 mm
   +6740 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +209 rota   +214 hata   -5  rota  1627 mm
   +6751 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +206 rota   +209 hata   -3  rota  1623 mm
   +6763 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +202 rota   +203 hata   -1  rota  1619 mm
   +6775 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +199 rota   +199 hata   -1  rota  1616 mm
   +6785 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +196 rota   +199 hata   -3  rota  1616 mm
   +6796 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +192 rota   +194 hata   -1  rota  1613 mm
   +6806 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +189 rota   +187 hata   +3  rota  1609 mm
   +6817 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +186 rota   +185 hata   +1  rota  1608 mm
   +6827 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +183 rota   +185 hata   -2  rota  1608 mm
   +6838 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +180 rota   +179 hata   +1  rota  1605 mm
   +6851 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +177 rota   +171 hata   +6  rota  1600 mm
   +6863 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +174 rota   +170 hata   +4  rota  1600 mm
   +6873 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +171 rota   +171 hata   +1  rota  1600 mm
   +6883 ms SAG      D/C/E/F  99  99  99  34  komut  792/ 190  yon   +168 rota   +170 hata   -2  rota  1600 mm
   +6895 ms SAG      D/C/E/F  99  99  99   1  komut  792/ 190  yon   +165 rota   +169 hata   -4  rota  1599 mm
   +6906 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +162 rota   +163 hata   -0  rota  1595 mm
   +6918 ms SAG      D/C/E/F  99  99  99  99  komut  792/ 190  yon   +159 rota   +157 hata   +2  rota  1592 mm
   +6929 ms SAG      D/C/E/F  99  99  99  98  komut  792/ 190  yon   +156 rota   +157 hata   -1  rota  1592 mm
   +6942 ms SAG      D/C/E/F  99  99   0  98  komut  792/ 190  yon   +153 rota   +154 hata   -1  rota  1590 mm
   +6944 ms SAG      D/C/E/F  99  99   0  98  komut  792/ 190  yon   +153 rota   +154 hata   -1  rota  1590 mm
   +6955 ms SAG_BIT  D/C/E/F  99  99  22  98  komut -220/ 729  yon   +149 rota   +148 hata   +2  rota  1585 mm
   +6965 ms T        D/C/E/F  99  99  99  98  komut -220/ 729  yon   +147 rota   +147 hata   -0  rota  1584 mm
   +6977 ms T        D/C/E/F  99  99  99  98  komut -220/ 729  yon   +143 rota   +146 hata   -3  rota  1584 mm
   +6987 ms T        D/C/E/F  99  14  99  98  komut -220/ 729  yon   +141 rota   +147 hata   -6  rota  1584 mm
   +6998 ms T        D/C/E/F  99   2  99  99  komut -220/ 729  yon   +139 rota   +147 hata   -8  rota  1584 mm
   +7008 ms T        D/C/E/F  99  90  99  99  komut  291/ 852  yon   +137 rota   +147 hata  -11  rota  1584 mm
   +7018 ms T        D/C/E/F  99  99  99  99  komut  362/ 841  yon   +135 rota   +147 hata  -12  rota  1584 mm
   +7031 ms T        D/C/E/F  99  99  98  98  komut  545/ 718  yon   +134 rota   +146 hata  -12  rota  1584 mm
   +7044 ms T        D/C/E/F  99  98  98  98  komut  699/ 600  yon   +133 rota   +147 hata  -13  rota  1584 mm
   +7054 ms T        D/C/E/F  99  98  98  98  komut  835/ 464  yon   +134 rota   +147 hata  -13  rota  1584 mm
   +7066 ms T        D/C/E/F  99  99  98  98  komut  905/ 394  yon   +135 rota   +147 hata  -11  rota  1584 mm
   +7077 ms T        D/C/E/F  99  99  98  98  komut  930/ 370  yon   +137 rota   +147 hata  -10  rota  1584 mm
   +7089 ms T        D/C/E/F  99  68  98  98  komut  897/ 402  yon   +138 rota   +147 hata   -8  rota  1584 mm
   +7102 ms T        D/C/E/F  99   4  98  98  komut  762/ 537  yon   +140 rota   +147 hata   -6  rota  1584 mm
   +7112 ms T        D/C/E/F  99   1  98  98  komut  761/ 538  yon   +142 rota   +147 hata   -5  rota  1584 mm
   +7122 ms T        D/C/E/F  99   3  99  98  komut  704/ 595  yon   +143 rota   +147 hata   -4  rota  1584 mm
   +7135 ms T        D/C/E/F  98  86  98  98  komut  773/ 526  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7147 ms T        D/C/E/F  98  99  98  98  komut  739/ 560  yon   +144 rota   +147 hata   -2  rota  1584 mm
   +7160 ms T        D/C/E/F  98  99  99  98  komut  656/ 643  yon   +145 rota   +147 hata   -2  rota  1584 mm
   +7173 ms T        D/C/E/F  98  99  99  98  komut  633/ 666  yon   +145 rota   +147 hata   -2  rota  1584 mm
   +7186 ms T        D/C/E/F  98  99  99  99  komut  601/ 698  yon   +145 rota   +147 hata   -2  rota  1584 mm
   +7198 ms T        D/C/E/F  99  99  99  99  komut  591/ 708  yon   +144 rota   +147 hata   -2  rota  1584 mm
   +7210 ms T        D/C/E/F  99  99  99  99  komut  591/ 708  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7223 ms T        D/C/E/F  99  99  98  99  komut  601/ 698  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7235 ms T        D/C/E/F  99  99  98  99  komut  622/ 677  yon   +143 rota   +147 hata   -3  rota  1584 mm
   +7245 ms T        D/C/E/F  99  99  98  99  komut  638/ 661  yon   +143 rota   +147 hata   -3  rota  1584 mm
   +7258 ms T        D/C/E/F  99  99  98  99  komut  663/ 636  yon   +143 rota   +147 hata   -3  rota  1584 mm
   +7268 ms T        D/C/E/F  99  99  98  99  komut  672/ 627  yon   +143 rota   +147 hata   -3  rota  1584 mm
   +7281 ms T        D/C/E/F  99  99  98  99  komut  685/ 614  yon   +143 rota   +147 hata   -3  rota  1584 mm
   +7294 ms T        D/C/E/F  99  99  98  99  komut  699/ 600  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7307 ms T        D/C/E/F  99  99  98  99  komut  691/ 608  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7320 ms T        D/C/E/F  99  99  98  98  komut  686/ 613  yon   +144 rota   +147 hata   -2  rota  1584 mm
   +7333 ms T        D/C/E/F  99  99  98  98  komut  671/ 628  yon   +144 rota   +147 hata   -2  rota  1584 mm
   +7345 ms T        D/C/E/F  99  99  98  98  komut  655/ 644  yon   +145 rota   +147 hata   -2  rota  1584 mm
   +7355 ms T        D/C/E/F  99  99  98  98  komut  645/ 654  yon   +145 rota   +147 hata   -2  rota  1584 mm
   +7368 ms T        D/C/E/F  99  99  99  98  komut  628/ 671  yon   +144 rota   +147 hata   -2  rota  1584 mm
   +7378 ms T        D/C/E/F  99  99  99  98  komut  618/ 681  yon   +144 rota   +147 hata   -2  rota  1584 mm
   +7391 ms T        D/C/E/F  99  99  99  98  komut  617/ 682  yon   +144 rota   +147 hata   -2  rota  1584 mm
   +7414 ms T        D/C/E/F  99  99  99  99  komut  610/ 689  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7425 ms T        D/C/E/F  99  99  99  99  komut  626/ 673  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7431 ms SOL_BAS  D/C/E/F   8  45  99  99  komut  283/ 792  yon   +143 rota   +147 hata   -3  rota  1584 mm
   +7442 ms SOL      D/C/E/F   0   0  99  99  komut  190/ 792  yon   +143 rota   +147 hata   -3  rota  1584 mm
   +7452 ms SOL      D/C/E/F  40  14  99  99  komut  190/ 792  yon   +143 rota   +147 hata   -3  rota  1584 mm
   +7463 ms SOL      D/C/E/F  99 100  99  99  komut  190/ 792  yon   +143 rota   +147 hata   -3  rota  1584 mm
   +7473 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7484 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7495 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +144 rota   +147 hata   -3  rota  1584 mm
   +7507 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +145 rota   +147 hata   -2  rota  1584 mm
   +7519 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +145 rota   +147 hata   -1  rota  1584 mm
   +7531 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +147 rota   +147 hata   +0  rota  1584 mm
   +7541 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +148 rota   +147 hata   +1  rota  1584 mm
   +7554 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +150 rota   +146 hata   +4  rota  1584 mm
   +7565 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +152 rota   +147 hata   +5  rota  1584 mm
   +7576 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +155 rota   +146 hata   +9  rota  1584 mm
   +7587 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +158 rota   +147 hata  +11  rota  1584 mm
   +7599 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +161 rota   +147 hata  +14  rota  1584 mm
   +7609 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +163 rota   +146 hata  +17  rota  1584 mm
   +7619 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +166 rota   +147 hata  +19  rota  1584 mm
   +7629 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +169 rota   +146 hata  +23  rota  1584 mm
   +7639 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +172 rota   +147 hata  +25  rota  1584 mm
   +7650 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +175 rota   +154 hata  +21  rota  1620 mm
   +7662 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +178  (ROTADAN KOPUK)
   +7673 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +182  (ROTADAN KOPUK)
   +7684 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +185  (ROTADAN KOPUK)
   +7694 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +188  (ROTADAN KOPUK)
   +7705 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +191  (ROTADAN KOPUK)
   +7715 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +194  (ROTADAN KOPUK)
   +7727 ms SOL      D/C/E/F  99  99  98  99  komut  190/ 792  yon   +197  (ROTADAN KOPUK)
   +7739 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +200  (ROTADAN KOPUK)
   +7751 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +203  (ROTADAN KOPUK)
   +7763 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +207  (ROTADAN KOPUK)
   +7775 ms SOL      D/C/E/F  13  99  98  98  komut  190/ 792  yon   +210 rota   +225 hata  -15  rota  1926 mm
   +7785 ms SOL      D/C/E/F   0  99  98  98  komut  190/ 792  yon   +212 rota   +224 hata  -12  rota  1922 mm
   +7797 ms SOL      D/C/E/F 100  99  99  98  komut  190/ 792  yon   +215 rota   +225 hata  -10  rota  1919 mm
   +7808 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +218 rota   +225 hata   -7  rota  1915 mm
   +7819 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +220 rota   +225 hata   -4  rota  1910 mm
   +7831 ms SOL      D/C/E/F  99   0  99  98  komut  190/ 792  yon   +224 rota   +225 hata   -1  rota  1898 mm
   +7833 ms SOL      D/C/E/F  99   0  99  98  komut  190/ 792  yon   +224 rota   +225 hata   -1  rota  1898 mm
   +7845 ms SOL_BIT  D/C/E/F  99  11  99  99  komut  729/-220  yon   +228 rota   +225 hata   +3  rota  1888 mm
   +7855 ms T        D/C/E/F  99 100  99  99  komut  729/-220  yon   +230 rota   +225 hata   +6  rota  1880 mm
   +7866 ms T        D/C/E/F  99  99  99  99  komut  729/-220  yon   +233 rota   +225 hata   +8  rota  1877 mm
   +7878 ms T        D/C/E/F  99  99  39  99  komut  729/-220  yon   +236 rota   +224 hata  +12  rota  1871 mm
   +7889 ms T        D/C/E/F  99  99  44  99  komut  729/-220  yon   +239 rota   +224 hata  +15  rota  1868 mm
   +7899 ms T        D/C/E/F  99  99  44  99  komut  852/ 291  yon   +241 rota   +225 hata  +16  rota  1867 mm
   +7913 ms T        D/C/E/F  99  99  99  99  komut  776/ 427  yon   +243 rota   +225 hata  +18  rota  1864 mm
   +7925 ms T        D/C/E/F  99  99  99  99  komut  682/ 581  yon   +244 rota   +225 hata  +19  rota  1861 mm
   +7938 ms T        D/C/E/F  99  99  99  99  komut  547/ 752  yon   +244 rota   +225 hata  +19  rota  1855 mm
   +7950 ms T        D/C/E/F  99  99  99  99  komut  439/ 860  yon   +243 rota   +225 hata  +18  rota  1848 mm
   +7964 ms T        D/C/E/F  99  99  99  99  komut  370/ 930  yon   +241 rota   +224 hata  +17  rota  1844 mm
   +7974 ms T        D/C/E/F  99  99  99  99  komut  370/ 930  yon   +240 rota   +225 hata  +15  rota  1839 mm
   +7986 ms T        D/C/E/F  99  99  58  99  komut  406/ 893  yon   +238 rota   +224 hata  +13  rota  1834 mm
   +7996 ms T        D/C/E/F  99  99  58  99  komut  440/ 859  yon   +236 rota   +225 hata  +12  rota  1829 mm
   +8009 ms T        D/C/E/F  99  99   0  99  komut  583/ 716  yon   +235 rota   +225 hata  +10  rota  1825 mm
   +8021 ms T        D/C/E/F  99  99   1  98  komut  604/ 695  yon   +233 rota   +225 hata   +9  rota  1818 mm
   +8034 ms T        D/C/E/F  99  99   2  98  komut  678/ 621  yon   +232 rota   +225 hata   +8  rota  1812 mm
   +8046 ms T        D/C/E/F  99  99  35  98  komut  681/ 618  yon   +232 rota   +225 hata   +7  rota  1806 mm
   +8059 ms T        D/C/E/F  99  99  37  98  komut  740/ 559  yon   +232 rota   +225 hata   +7  rota  1802 mm
   +8072 ms T        D/C/E/F  99  99  38  98  komut  768/ 531  yon   +232 rota   +225 hata   +7  rota  1795 mm
   +8084 ms T        D/C/E/F  99  99  33  98  komut  789/ 510  yon   +232 rota   +225 hata   +7  rota  1790 mm
   +8097 ms T        D/C/E/F  99  99  20  98  komut  805/ 494  yon   +232 rota   +225 hata   +7  rota  1783 mm
   +8110 ms T        D/C/E/F  99  99  16  98  komut  789/ 510  yon   +233 rota   +225 hata   +8  rota  1778 mm
   +8123 ms T        D/C/E/F  99  99  14  98  komut  760/ 539  yon   +233 rota   +225 hata   +8  rota  1771 mm
   +8134 ms T        D/C/E/F  99  99  21  98  komut  716/ 583  yon   +233 rota   +225 hata   +8  rota  1767 mm
   +8146 ms T        D/C/E/F  99  99  33  98  komut  666/ 633  yon   +232 rota   +225 hata   +7  rota  1759 mm
   +8157 ms T        D/C/E/F  99  99  46  98  komut  624/ 675  yon   +232 rota   +225 hata   +7  rota  1755 mm
   +8170 ms T        D/C/E/F  99  99  65  98  komut  570/ 729  yon   +231 rota   +225 hata   +6  rota  1750 mm
   +8183 ms T        D/C/E/F  99  99  99  98  komut  508/ 791  yon   +230 rota   +225 hata   +5  rota  1742 mm
   +8195 ms T        D/C/E/F  99  99  99  98  komut  511/ 788  yon   +230 rota   +225 hata   +5  rota  1737 mm
   +8209 ms T        D/C/E/F  99  99  99  98  komut  526/ 773  yon   +229 rota   +225 hata   +4  rota  1729 mm
   +8222 ms SAG_BAS  D/C/E/F  98  99  99  13  komut  792/ 283  yon   +228 rota   +225 hata   +3  rota  1720 mm
   +8233 ms SAG      D/C/E/F  98  99   1   0  komut  792/ 190  yon   +227 rota   +225 hata   +3  rota  1714 mm
   +8244 ms SAG      D/C/E/F  98  99   1  10  komut  792/ 190  yon   +227 rota   +225 hata   +2  rota  1709 mm
   +8258 ms SAG      D/C/E/F  98  99  67  98  komut  792/ 190  yon   +227 rota   +225 hata   +2  rota  1702 mm
   +8268 ms SAG      D/C/E/F  98  99  98  97  komut  792/ 190  yon   +227 rota   +225 hata   +2  rota  1697 mm
   +8280 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +226 rota   +225 hata   +1  rota  1689 mm
   +8290 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +226 rota   +225 hata   +1  rota  1684 mm
   +8300 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +226 rota   +225 hata   +1  rota  1678 mm
   +8312 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +226 rota   +225 hata   +1  rota  1675 mm
   +8322 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +225 rota   +225 hata   +0  rota  1669 mm
   +8333 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +225 rota   +225 hata   -0  rota  1665 mm
   +8343 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +224 rota   +225 hata   -1  rota  1661 mm
   +8355 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +222 rota   +225 hata   -3  rota  1654 mm
   +8366 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +220 rota   +224 hata   -4  rota  1648 mm
   +8376 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +218 rota   +224 hata   -5  rota  1645 mm
   +8401 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +216 rota   +222 hata   -7  rota  1639 mm
   +8411 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +209 rota   +215 hata   -5  rota  1628 mm
   +8422 ms SAG      D/C/E/F  99  98  98  97  komut  792/ 190  yon   +207 rota   +209 hata   -3  rota  1623 mm
   +8433 ms SAG      D/C/E/F  99  98  98  97  komut  792/ 190  yon   +203 rota   +202 hata   +2  rota  1618 mm
   +8443 ms SAG      D/C/E/F  99  98  98  97  komut  792/ 190  yon   +201 rota   +200 hata   +1  rota  1616 mm
   +8454 ms SAG      D/C/E/F  99  98  98  97  komut  792/ 190  yon   +197 rota   +199 hata   -1  rota  1616 mm
   +8465 ms SAG      D/C/E/F  99  98  98  97  komut  792/ 190  yon   +194 rota   +193 hata   +1  rota  1612 mm
   +8477 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +190 rota   +187 hata   +4  rota  1609 mm
   +8487 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +187 rota   +185 hata   +2  rota  1608 mm
   +8497 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +184 rota   +185 hata   -1  rota  1608 mm
   +8509 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +181 rota   +184 hata   -4  rota  1608 mm
   +8520 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +178 rota   +182 hata   -4  rota  1606 mm
   +8530 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +175 rota   +174 hata   +1  rota  1602 mm
   +8540 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +172 rota   +171 hata   +1  rota  1600 mm
   +8550 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +169 rota   +171 hata   -1  rota  1600 mm
   +8560 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +167 rota   +167 hata   -1  rota  1598 mm
   +8572 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 190  yon   +164 rota   +161 hata   +3  rota  1594 mm
   +8583 ms SAG      D/C/E/F  99  99  99  97  komut  792/ 190  yon   +161 rota   +157 hata   +4  rota  1592 mm
   +8595 ms SAG      D/C/E/F  99  99  99  97  komut  792/ 190  yon   +158 rota   +156 hata   +2  rota  1592 mm
   +8605 ms SAG      D/C/E/F  99  99  99  97  komut  792/ 190  yon   +155 rota   +154 hata   +2  rota  1589 mm
   +8615 ms SAG      D/C/E/F  99  99  99  97  komut  792/ 190  yon   +153 rota   +149 hata   +4  rota  1586 mm
   +8625 ms SAG      D/C/E/F  99  99  99  49  komut  792/ 190  yon   +150 rota   +147 hata   +3  rota  1584 mm
   +8635 ms SAG      D/C/E/F  99  98  99   1  komut  792/ 190  yon   +148 rota   +147 hata   +1  rota  1584 mm
   +8647 ms SAG      D/C/E/F  99  98  98   4  komut  792/ 190  yon   +145 rota   +146 hata   -1  rota  1583 mm
   +8659 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 190  yon   +141 rota   +142 hata   -1  rota  1579 mm
   +8672 ms SAG      D/C/E/F  98  98  98  97  komut  792/ 190  yon   +138 rota   +139 hata   -1  rota  1574 mm
   +8683 ms SAG      D/C/E/F  98  98   1  97  komut  792/ 190  yon   +135 rota   +137 hata   -2  rota  1570 mm
   +8685 ms SAG      D/C/E/F  98  98   1  97  komut  792/ 190  yon   +135 rota   +137 hata   -2  rota  1570 mm
   +8697 ms SAG_BIT  D/C/E/F  98  98   1  97  komut -220/ 729  yon   +131 rota   +135 hata   -4  rota  1564 mm
   +8708 ms T        D/C/E/F  98  98  99  97  komut -220/ 729  yon   +128 rota   +135 hata   -6  rota  1559 mm
   +8719 ms T        D/C/E/F  98  98  97  97  komut -220/ 729  yon   +125 rota   +134 hata   -9  rota  1556 mm
   +8729 ms T        D/C/E/F  98  14  97  97  komut -220/ 729  yon   +122 rota   +134 hata  -11  rota  1553 mm
   +8739 ms T        D/C/E/F  97   2  97  97  komut -220/ 729  yon   +120 rota   +133 hata  -14  rota  1550 mm
   +8749 ms T        D/C/E/F  97  97  96  96  komut  291/ 852  yon   +118 rota   +132 hata  -14  rota  1549 mm
   +8759 ms T        D/C/E/F  97  97  96  96  komut  360/ 843  yon   +116 rota   +132 hata  -16  rota  1547 mm
   +8773 ms T        D/C/E/F  97  97  96  96  komut  564/ 699  yon   +115 rota   +133 hata  -18  rota  1544 mm
   +8785 ms T        D/C/E/F  96  97  96  96  komut  739/ 560  yon   +115 rota   +133 hata  -18  rota  1544 mm
   +8795 ms T        D/C/E/F  99  97  96  96  komut  831/ 468  yon   +116 rota   +133 hata  -18  rota  1544 mm
   +8809 ms T        D/C/E/F  98  97  96  96  komut  916/ 383  yon   +117 rota   +133 hata  -16  rota  1544 mm
   +8821 ms T        D/C/E/F  97  97  96  96  komut  916/ 383  yon   +119 rota   +133 hata  -14  rota  1544 mm
   +8834 ms T        D/C/E/F  97  98  97  97  komut  927/ 372  yon   +121 rota   +134 hata  -13  rota  1544 mm
   +8847 ms T        D/C/E/F  98  65  98  97  komut  857/ 442  yon   +123 rota   +133 hata  -11  rota  1544 mm
   +8857 ms T        D/C/E/F  98   5  98  97  komut  728/ 571  yon   +124 rota   +133 hata  -10  rota  1544 mm
   +8870 ms T        D/C/E/F  98   5  97  97  komut  669/ 630  yon   +125 rota   +134 hata   -9  rota  1544 mm
   +8882 ms T        D/C/E/F  98   5  97  97  komut  631/ 668  yon   +126 rota   +133 hata   -8  rota  1544 mm
   +8895 ms T        D/C/E/F  98   7  97  97  komut  558/ 741  yon   +126 rota   +134 hata   -7  rota  1544 mm
   +8909 ms T        D/C/E/F  99   8  98  97  komut  516/ 783  yon   +127 rota   +134 hata   -7  rota  1544 mm
   +8922 ms T        D/C/E/F  99   7  98  97  komut  494/ 805  yon   +126 rota   +133 hata   -7  rota  1544 mm
   +8934 ms T        D/C/E/F  98   6  97  97  komut  491/ 808  yon   +126 rota   +133 hata   -7  rota  1544 mm
   +8945 ms T        D/C/E/F  98   4  97  97  komut  493/ 806  yon   +126 rota   +133 hata   -7  rota  1544 mm
   +8955 ms T        D/C/E/F  99   5  97  97  komut  517/ 782  yon   +126 rota   +133 hata   -7  rota  1544 mm
   +8968 ms T        D/C/E/F  99   0  97  97  komut  538/ 761  yon   +126 rota   +133 hata   -7  rota  1544 mm
   +8978 ms T        D/C/E/F  99   4  97  97  komut  585/ 714  yon   +126 rota   +133 hata   -7  rota  1544 mm
   +8990 ms T        D/C/E/F  98   0  96  96  komut  606/ 693  yon   +127 rota   +133 hata   -6  rota  1544 mm
   +9003 ms T        D/C/E/F  99   0  97  96  komut  641/ 658  yon   +127 rota   +133 hata   -6  rota  1544 mm
   +9016 ms T        D/C/E/F  99   0  97  97  komut  667/ 632  yon   +128 rota   +133 hata   -5  rota  1544 mm
   +9029 ms T        D/C/E/F  99  10  97  97  komut  670/ 629  yon   +129 rota   +134 hata   -4  rota  1544 mm
   +9039 ms T        D/C/E/F  99  52  97  96  komut  747/ 552  yon   +130 rota   +133 hata   -3  rota  1544 mm
   +9051 ms T        D/C/E/F  99  99  98  96  komut  796/ 503  yon   +131 rota   +133 hata   -2  rota  1544 mm
   +9061 ms T        D/C/E/F  99  99  99  97  komut  808/ 491  yon   +132 rota   +133 hata   -2  rota  1544 mm
   +9072 ms T        D/C/E/F  99  99  99  97  komut  760/ 539  yon   +132 rota   +133 hata   -1  rota  1544 mm
   +9085 ms T        D/C/E/F  98  99  99  97  komut  739/ 560  yon   +133 rota   +134 hata   -1  rota  1544 mm
   +9097 ms T        D/C/E/F  98  98  99  98  komut  693/ 606  yon   +133 rota   +134 hata   -0  rota  1539 mm
   +9110 ms T        D/C/E/F  98  98  99  98  komut  662/ 637  yon   +134 rota   +134 hata   +0  rota  1536 mm
   +9120 ms T        D/C/E/F  98  98  98  98  komut  671/ 628  yon   +134 rota   +134 hata   +0  rota  1536 mm
   +9133 ms T        D/C/E/F  97  97  98  97  komut  625/ 674  yon   +134 rota   +134 hata   +0  rota  1536 mm
   +9145 ms T        D/C/E/F  97  97  97  97  komut  618/ 681  yon   +134 rota   +134 hata   +0  rota  1536 mm
   +9158 ms T        D/C/E/F  97  98  98  98  komut  620/ 679  yon   +133 rota   +134 hata   -0  rota  1536 mm
   +9171 ms T        D/C/E/F  98  99  98  98  komut  594/ 705  yon   +133 rota   +134 hata   -0  rota  1536 mm
   +9185 ms T        D/C/E/F  98  98  98  97  komut  606/ 693  yon   +133 rota   +134 hata   -1  rota  1536 mm
   +9195 ms T        D/C/E/F  97  98  97  97  komut  610/ 689  yon   +133 rota   +134 hata   -1  rota  1536 mm
   +9207 ms T        D/C/E/F  98   6  98  97  komut  458/ 841  yon   +132 rota   +134 hata   -1  rota  1536 mm
   +9218 ms T        D/C/E/F  98   7  98  98  komut  485/ 814  yon   +132 rota   +134 hata   -1  rota  1535 mm
   +9229 ms T        D/C/E/F  98  72  98  98  komut  570/ 729  yon   +132 rota   +134 hata   -2  rota  1529 mm
   +9242 ms T        D/C/E/F  61  99  97  97  komut  657/ 642  yon   +132 rota   +134 hata   -2  rota  1519 mm
   +9248 ms SOL_BAS  D/C/E/F   4  98  97  97  komut  283/ 792  yon   +132 rota   +134 hata   -2  rota  1517 mm
   +9260 ms SOL      D/C/E/F   2  98  98  98  komut  283/ 792  yon   +132 rota   +134 hata   -3  rota  1508 mm
   +9273 ms SOL      D/C/E/F  87  98  98  98  komut  283/ 792  yon   +132 rota   +134 hata   -3  rota  1502 mm
   +9283 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +132 rota   +135 hata   -3  rota  1495 mm
   +9296 ms SOL      D/C/E/F  98  98  98  97  komut  283/ 792  yon   +132 rota   +135 hata   -2  rota  1487 mm
   +9307 ms SOL      D/C/E/F  98  98  98  97  komut  283/ 792  yon   +133 rota   +135 hata   -2  rota  1482 mm
   +9317 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +133 rota   +135 hata   -1  rota  1477 mm
   +9330 ms SOL      D/C/E/F  99  98  99  98  komut  283/ 792  yon   +134 rota   +135 hata   -0  rota  1470 mm
   +9341 ms SOL      D/C/E/F  99  99  99  99  komut  283/ 792  yon   +136 rota   +135 hata   +1  rota  1464 mm
   +9351 ms SOL      D/C/E/F  98  99  99  98  komut  283/ 792  yon   +137 rota   +135 hata   +2  rota  1459 mm
   +9376 ms SOL      D/C/E/F  97  98  97  97  komut  283/ 792  yon   +138 rota   +135 hata   +3  rota  1454 mm
   +9388 ms SOL      D/C/E/F  97  98  97  96  komut  283/ 792  yon   +143 rota   +135 hata   +8  rota  1440 mm
   +9400 ms SOL      D/C/E/F  97  97  97  96  komut  283/ 792  yon   +145 rota   +135 hata  +10  rota  1433 mm
   +9411 ms SOL      D/C/E/F  97  98  97  96  komut  283/ 792  yon   +147 rota   +135 hata  +12  rota  1427 mm
   +9422 ms SOL      D/C/E/F  98  98  97  96  komut  283/ 792  yon   +149 rota   +135 hata  +14  rota  1423 mm
   +9433 ms SOL      D/C/E/F  98  98  97  96  komut  283/ 792  yon   +152 rota   +135 hata  +17  rota  1418 mm
   +9445 ms SOL      D/C/E/F  98  98  97  96  komut  283/ 792  yon   +154 rota   +134 hata  +20  rota  1412 mm
   +9458 ms SOL      D/C/E/F  71  98  97  96  komut  283/ 792  yon   +157 rota   +134 hata  +23  rota  1408 mm
   +9469 ms SOL      D/C/E/F   1  99  97  96  komut  283/ 792  yon   +159 rota   +133 hata  +26  rota  1404 mm
   +9481 ms SOL      D/C/E/F   0  99  99  97  komut  283/ 792  yon   +163 rota   +133 hata  +29  rota  1398 mm
   +9492 ms SOL      D/C/E/F  70  99  99  97  komut  283/ 792  yon   +165 rota   +136 hata  +29  rota  1395 mm
   +9502 ms SOL      D/C/E/F  99  99  99  97  komut  283/ 792  yon   +168  (ROTADAN KOPUK)
   +9514 ms SOL      D/C/E/F  99  82  98  97  komut  283/ 792  yon   +171  (ROTADAN KOPUK)
   +9523 ms SOL      D/C/E/F  99   2  98  96  komut  283/ 792  yon   +173  (ROTADAN KOPUK)
   +9535 ms SOL_BIT  D/C/E/F  99   3  98  96  komut  729/-220  yon   +177  (ROTADAN KOPUK)
   +9545 ms T        D/C/E/F  99  98  98  97  komut  729/-220  yon   +179  (ROTADAN KOPUK)
   +9557 ms T        D/C/E/F  99  99  98  97  komut  729/-220  yon   +182  (ROTADAN KOPUK)
   +9568 ms T        D/C/E/F  99  98  74  97  komut  729/-220  yon   +184  (ROTADAN KOPUK)
   +9581 ms T        D/C/E/F  98  98   1  97  komut  729/-220  yon   +187  (ROTADAN KOPUK)
   +9591 ms T        D/C/E/F  99  98   8  97  komut  852/ 291  yon   +188  (ROTADAN KOPUK)
   +9604 ms T        D/C/E/F  99  99  78  97  komut  744/ 459  yon   +190  (ROTADAN KOPUK)
   +9617 ms T        D/C/E/F  99  99  99  97  komut  578/ 685  yon   +190  (ROTADAN KOPUK)
   +9630 ms T        D/C/E/F  99  99  99  97  komut  481/ 818  yon   +189  (ROTADAN KOPUK)
   +9643 ms T        D/C/E/F  99  99  87  97  komut  418/ 881  yon   +188  (ROTADAN KOPUK)
   +9653 ms T        D/C/E/F  99  99  27  97  komut  493/ 806  yon   +187  (ROTADAN KOPUK)
   +9665 ms T        D/C/E/F  99  99   2  97  komut  471/ 828  yon   +185  (ROTADAN KOPUK)
   +9675 ms T        D/C/E/F  99  99   0  97  komut  503/ 796  yon   +184  (ROTADAN KOPUK)
   +9686 ms T        D/C/E/F  99  99  10  97  komut  520/ 779  yon   +182  (ROTADAN KOPUK)
   +9696 ms T        D/C/E/F  99  99  81  97  komut  410/ 889  yon   +181  (ROTADAN KOPUK)
   +9709 ms T        D/C/E/F  99  99  98  97  komut  432/ 867  yon   +179  (ROTADAN KOPUK)
   +9722 ms T        D/C/E/F  99  98  98  96  komut  501/ 798  yon   +178  (ROTADAN KOPUK)
   +9734 ms T        D/C/E/F  98  98  98  96  komut  557/ 742  yon   +178  (ROTADAN KOPUK)
   +9744 ms T        D/C/E/F  99  98  98  96  komut  625/ 674  yon   +177  (ROTADAN KOPUK)
   +9754 ms T        D/C/E/F  99  99  98  96  komut  631/ 668  yon   +177  (ROTADAN KOPUK)
   +9767 ms T        D/C/E/F  99  99  98  97  komut  665/ 634  yon   +177  (ROTADAN KOPUK)
   +9777 ms T        D/C/E/F  98  99  98  96  komut  699/ 600  yon   +177  (ROTADAN KOPUK)
   +9789 ms T        D/C/E/F  98  99  98  96  komut  702/ 597  yon   +177  (ROTADAN KOPUK)
   +9799 ms T        D/C/E/F  98  99  98  96  komut  727/ 572  yon   +178  (ROTADAN KOPUK)
   +9812 ms T        D/C/E/F  98  99  98  97  komut  707/ 592  yon   +178  (ROTADAN KOPUK)
   +9824 ms T        D/C/E/F  99  99  98  97  komut  692/ 607  yon   +178  (ROTADAN KOPUK)
   +9836 ms T        D/C/E/F  99  99  98  97  komut  679/ 620  yon   +179  (ROTADAN KOPUK)
   +9846 ms T        D/C/E/F  99  99  98  97  komut  657/ 642  yon   +179  (ROTADAN KOPUK)
   +9859 ms T        D/C/E/F  99  99  98  97  komut  624/ 675  yon   +179  (ROTADAN KOPUK)
   +9873 ms T        D/C/E/F  99  99  98  97  komut  608/ 691  yon   +178  (ROTADAN KOPUK)
   +9885 ms T        D/C/E/F  99  99  98  97  komut  596/ 703  yon   +178  (ROTADAN KOPUK)
   +9895 ms T        D/C/E/F  99  99  98  97  komut  591/ 708  yon   +178  (ROTADAN KOPUK)
   +9909 ms T        D/C/E/F  99  93  99  97  komut  586/ 713  yon   +178  (ROTADAN KOPUK)
   +9921 ms T        D/C/E/F  99  40  98  97  komut  542/ 757  yon   +177  (ROTADAN KOPUK)
   +9931 ms T        D/C/E/F  99  40  98  97  komut  528/ 771  yon   +177  (ROTADAN KOPUK)
   +9944 ms T        D/C/E/F  99   5  98  97  komut  500/ 799  yon   +177  (ROTADAN KOPUK)
   +9955 ms T        D/C/E/F  99   3  98  97  komut  511/ 788  yon   +177  (ROTADAN KOPUK)
   +9961 ms SOL_BAS  D/C/E/F  31   3  98  97  komut  190/ 792  yon   +177  (ROTADAN KOPUK)
   +9972 ms SOL      D/C/E/F   4   5  98  97  komut  190/ 792  yon   +177  (ROTADAN KOPUK)
   +9983 ms SOL      D/C/E/F  13  10  98  97  komut  190/ 792  yon   +177  (ROTADAN KOPUK)
   +9993 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +177  (ROTADAN KOPUK)
  +10004 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +178  (ROTADAN KOPUK)
  +10014 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +178  (ROTADAN KOPUK)
  +10024 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +179  (ROTADAN KOPUK)
  +10035 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +180  (ROTADAN KOPUK)
  +10046 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +181  (ROTADAN KOPUK)
  +10058 ms SOL      D/C/E/F  99  98  98  97  komut  190/ 792  yon   +182  (ROTADAN KOPUK)
  +10069 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +184  (ROTADAN KOPUK)
  +10079 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +186  (ROTADAN KOPUK)
  +10090 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +188  (ROTADAN KOPUK)
  +10100 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +191  (ROTADAN KOPUK)
  +10111 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +193  (ROTADAN KOPUK)
  +10122 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +196  (ROTADAN KOPUK)
  +10133 ms SOL      D/C/E/F  99  98  98  97  komut  190/ 792  yon   +199  (ROTADAN KOPUK)
  +10144 ms SOL      D/C/E/F  99  98  98  97  komut  190/ 792  yon   +202  (ROTADAN KOPUK)
  +10157 ms SOL      D/C/E/F  99  98  98  97  komut  190/ 792  yon   +206  (ROTADAN KOPUK)
  +10167 ms SOL      D/C/E/F  99  98  98  97  komut  190/ 792  yon   +209  (ROTADAN KOPUK)
  +10179 ms SOL      D/C/E/F  99  98  98  97  komut  190/ 792  yon   +213  (ROTADAN KOPUK)
  +10190 ms SOL      D/C/E/F  99  98  98  97  komut  190/ 792  yon   +216  (ROTADAN KOPUK)
  +10201 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +219  (ROTADAN KOPUK)
  +10213 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +223  (ROTADAN KOPUK)
  +10224 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +226  (ROTADAN KOPUK)
  +10236 ms SOL      D/C/E/F  99  99  99  97  komut  190/ 792  yon   +230  (ROTADAN KOPUK)
  +10246 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +233  (ROTADAN KOPUK)
  +10258 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +236  (ROTADAN KOPUK)
  +10270 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +239  (ROTADAN KOPUK)
  +10282 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +243  (ROTADAN KOPUK)
  +10293 ms SOL      D/C/E/F  10  99  99  99  komut  190/ 792  yon   +245  (ROTADAN KOPUK)
  +10304 ms SOL      D/C/E/F   3  99  99  99  komut  190/ 792  yon   +248  (ROTADAN KOPUK)
  +10317 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +252  (ROTADAN KOPUK)
  +10327 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +254  (ROTADAN KOPUK)
  +10340 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +258  (ROTADAN KOPUK)
  +10345 ms SOL      D/C/E/F  99   8  99  99  komut  190/ 792  yon   +259  (ROTADAN KOPUK)
  +10358 ms SOL_BIT  D/C/E/F  98   5  99  99  komut  729/-220  yon   +262  (ROTADAN KOPUK)
  +10384 ms T        D/C/E/F  98  98  99  99  komut  729/-220  yon   +265  (ROTADAN KOPUK)
  +10395 ms T        D/C/E/F  98  98  42  99  komut  729/-220  yon   +272  (ROTADAN KOPUK)
  +10405 ms T        D/C/E/F  98  98   5  99  komut  729/-220  yon   +274  (ROTADAN KOPUK)
  +10417 ms T        D/C/E/F  97  98  26  99  komut  852/ 291  yon   +276  (ROTADAN KOPUK)
  +10430 ms T        D/C/E/F  97  98  99  99  komut  687/ 516  yon   +278  (ROTADAN KOPUK)
  +10441 ms T        D/C/E/F  97  98  99  99  komut  610/ 653  yon   +278  (ROTADAN KOPUK)
  +10454 ms T        D/C/E/F  97  98  99  99  komut  482/ 817  yon   +278  (ROTADAN KOPUK)
  +10464 ms T        D/C/E/F  97  98  98  99  komut  392/ 907  yon   +277  (ROTADAN KOPUK)
  +10476 ms T        D/C/E/F  97  98  34  99  komut  440/ 859  yon   +275  (ROTADAN KOPUK)
  +10488 ms T        D/C/E/F  97  98   5  99  komut  475/ 824  yon   +273  (ROTADAN KOPUK)
  +10498 ms T        D/C/E/F  97  98   5  99  komut  471/ 828  yon   +272  (ROTADAN KOPUK)
  +10511 ms T        D/C/E/F  97  99  36  99  komut  441/ 858  yon   +270  (ROTADAN KOPUK)
  +10521 ms T        D/C/E/F  98  99  99  99  komut  389/ 910  yon   +268  (ROTADAN KOPUK)
  +10534 ms T        D/C/E/F  98  99  99  99  komut  487/ 812  yon   +267  (ROTADAN KOPUK)
  +10547 ms T        D/C/E/F  98  98  99  99  komut  550/ 749  yon   +266  (ROTADAN KOPUK)
  +10558 ms T        D/C/E/F  98  98  99  99  komut  591/ 708  yon   +265  (ROTADAN KOPUK)
  +10570 ms T        D/C/E/F  98  99  99  99  komut  637/ 662  yon   +265  (ROTADAN KOPUK)
  +10583 ms T        D/C/E/F  98  99  99  99  komut  665/ 634  yon   +265  (ROTADAN KOPUK)
  +10595 ms T        D/C/E/F  98  99  99  99  komut  698/ 601  yon   +265  (ROTADAN KOPUK)
  +10608 ms T        D/C/E/F  98  99  99  99  komut  730/ 569  yon   +266  (ROTADAN KOPUK)
  +10618 ms T        D/C/E/F  98  99  99  99  komut  715/ 584  yon   +266  (ROTADAN KOPUK)
  +10631 ms T        D/C/E/F  98  98  98  99  komut  724/ 575  yon   +267 rota   +271 hata   -4  rota  1019 mm
  +10643 ms T        D/C/E/F  98  98  98  99  komut  721/ 578  yon   +267 rota   +270 hata   -3  rota  1025 mm
  +10656 ms T        D/C/E/F  98  98  98  99  komut  695/ 604  yon   +267 rota   +270 hata   -2  rota  1031 mm
  +10666 ms T        D/C/E/F  98  98  98  99  komut  678/ 621  yon   +268 rota   +270 hata   -2  rota  1036 mm
  +10673 ms SOL_BAS  D/C/E/F  15  98  98  99  komut  283/ 792  yon   +268 rota   +270 hata   -2  rota  1039 mm
  +10684 ms SOL      D/C/E/F   3  31  59  99  komut  190/ 792  yon   +268 rota   +270 hata   -2  rota  1046 mm
  +10694 ms SOL      D/C/E/F   8   4   1  73  komut  190/ 792  yon   +267 rota   +270 hata   -2  rota  1051 mm
  +10700 ms SOL_BIT  D/C/E/F  98   5   1   3  komut  584/ 584  yon   +267 rota   +270 hata   -2  rota  1053 mm
  +10711 ms T        D/C/E/F  98  50   2   2  komut  705/ 594  yon   +267 rota   +270 hata   -2  rota  1058 mm
  +10724 ms T        D/C/E/F  98  76  99  41  komut  605/ 694  yon   +267 rota   +270 hata   -3  rota  1063 mm
  +10736 ms T        D/C/E/F  98  46  99  99  komut  578/ 721  yon   +267 rota   +270 hata   -3  rota  1072 mm
  +10746 ms T        D/C/E/F  98  46  99  99  komut  585/ 714  yon   +267 rota   +270 hata   -3  rota  1076 mm
  +10760 ms T        D/C/E/F  98  27  99  99  komut  580/ 719  yon   +267 rota   +270 hata   -2  rota  1084 mm
  +10772 ms T        D/C/E/F  98  21  99  99  komut  588/ 711  yon   +268 rota   +270 hata   -2  rota  1091 mm
  +10785 ms T        D/C/E/F  98  21  99  99  komut  602/ 697  yon   +268 rota   +270 hata   -2  rota  1098 mm
  +10795 ms T        D/C/E/F  98  22  99  99  komut  619/ 680  yon   +268 rota   +270 hata   -1  rota  1103 mm
  +10808 ms T        D/C/E/F  98  38  99  99  komut  666/ 633  yon   +269 rota   +270 hata   -1  rota  1111 mm
  +10821 ms T        D/C/E/F  98  54  99  99  komut  692/ 607  yon   +269 rota   +270 hata   -0  rota  1118 mm
  +10834 ms T        D/C/E/F  98  76  99  99  komut  745/ 554  yon   +270 rota   +270 hata   +0  rota  1125 mm
  +10844 ms T        D/C/E/F  98  98  99  99  komut  770/ 529  yon   +271 rota   +270 hata   +1  rota  1131 mm
  +10857 ms T        D/C/E/F  98  99  99  99  komut  762/ 537  yon   +271 rota   +270 hata   +2  rota  1139 mm
  +10870 ms T        D/C/E/F  97  99  99  99  komut  747/ 552  yon   +272 rota   +270 hata   +3  rota  1147 mm
  +10881 ms T        D/C/E/F  97  98  99  99  komut  697/ 602  yon   +273 rota   +270 hata   +3  rota  1155 mm
  +10892 ms T        D/C/E/F  98  98  99  99  komut  694/ 605  yon   +273 rota   +270 hata   +3  rota  1159 mm
  +10904 ms T        D/C/E/F  98  99  99  99  komut  658/ 641  yon   +273 rota   +270 hata   +4  rota  1166 mm
  +10916 ms T        D/C/E/F  97  98  98  99  komut  635/ 664  yon   +273 rota   +270 hata   +3  rota  1174 mm
  +10926 ms T        D/C/E/F  97  98  98  99  komut  625/ 674  yon   +273 rota   +270 hata   +3  rota  1178 mm
  +10939 ms T        D/C/E/F  98  99  99  99  komut  595/ 704  yon   +273 rota   +270 hata   +3  rota  1184 mm
  +10952 ms T        D/C/E/F  98  99  99  99  komut  585/ 714  yon   +272 rota   +270 hata   +3  rota  1191 mm
  +10962 ms T        D/C/E/F  98  99  99  99  komut  597/ 702  yon   +272 rota   +270 hata   +3  rota  1197 mm
  +10975 ms T        D/C/E/F  98  99  99  99  komut  584/ 715  yon   +272 rota   +270 hata   +2  rota  1205 mm
  +10988 ms T        D/C/E/F  98  99  99  99  komut  596/ 703  yon   +271 rota   +270 hata   +2  rota  1213 mm
  +10998 ms T        D/C/E/F  98  99  99  99  komut  603/ 696  yon   +271 rota   +270 hata   +2  rota  1219 mm
  +11011 ms T        D/C/E/F  98  99  99  99  komut  631/ 668  yon   +271 rota   +270 hata   +1  rota  1227 mm
  +11021 ms T        D/C/E/F  98  94  99  99  komut  632/ 667  yon   +271 rota   +270 hata   +1  rota  1233 mm
  +11034 ms T        D/C/E/F  98  68  99  99  komut  593/ 706  yon   +271 rota   +270 hata   +1  rota  1239 mm
  +11046 ms T        D/C/E/F  98  67  99  99  komut  620/ 679  yon   +271 rota   +270 hata   +1  rota  1248 mm
  +11059 ms T        D/C/E/F  98  69  99  99  komut  651/ 648  yon   +271 rota   +270 hata   +1  rota  1255 mm
  +11072 ms T        D/C/E/F  98  86  99  99  komut  694/ 605  yon   +271 rota   +270 hata   +2  rota  1262 mm
  +11084 ms T        D/C/E/F  98  97  99  99  komut  717/ 582  yon   +272 rota   +270 hata   +2  rota  1269 mm
  +11094 ms T        D/C/E/F  98  99  99  99  komut  718/ 581  yon   +272 rota   +269 hata   +3  rota  1276 mm
  +11106 ms T        D/C/E/F  98  99  99  99  komut  705/ 594  yon   +272 rota   +269 hata   +3  rota  1283 mm
  +11116 ms T        D/C/E/F  98  99  99  99  komut  702/ 597  yon   +273 rota   +269 hata   +3  rota  1289 mm
  +11128 ms T        D/C/E/F  99  99  99  99  komut  696/ 603  yon   +273 rota   +269 hata   +4  rota  1297 mm
  +11138 ms T        D/C/E/F  98  99  99  99  komut  667/ 632  yon   +273 rota   +269 hata   +4  rota  1303 mm
  +11151 ms T        D/C/E/F  98  99  98  99  komut  665/ 634  yon   +273 rota   +269 hata   +4  rota  1311 mm
  +11164 ms T        D/C/E/F  97  99  98  98  komut  650/ 649  yon   +273 rota   +269 hata   +4  rota  1319 mm
  +11174 ms T        D/C/E/F  98  99  99  99  komut  631/ 668  yon   +273 rota   +270 hata   +4  rota  1324 mm
  +11187 ms T        D/C/E/F  98  99  99  99  komut  627/ 672  yon   +273 rota   +270 hata   +3  rota  1331 mm
  +11201 ms T        D/C/E/F  98  99  99  99  komut  640/ 659  yon   +273 rota   +272 hata   +1  rota  1340 mm
  +11215 ms T        D/C/E/F  98  99  99  99  komut  612/ 687  yon   +273 rota   +273 hata   +0  rota  1344 mm
  +11225 ms T        D/C/E/F  98  99  99  99  komut  630/ 669  yon   +273 rota   +273 hata   +0  rota  1344 mm
  +11238 ms T        D/C/E/F  98  92  99  99  komut  619/ 680  yon   +273 rota   +273 hata   +0  rota  1344 mm
  +11251 ms T        D/C/E/F  98  81  99  99  komut  610/ 689  yon   +273 rota   +273 hata   -0  rota  1344 mm
  +11263 ms T        D/C/E/F  98  67  99  99  komut  591/ 708  yon   +272 rota   +273 hata   -0  rota  1344 mm
  +11276 ms T        D/C/E/F  97  54  99  99  komut  586/ 713  yon   +272 rota   +273 hata   -0  rota  1344 mm
  +11286 ms T        D/C/E/F  98  42  99  99  komut  580/ 719  yon   +272 rota   +273 hata   -0  rota  1344 mm
  +11299 ms T        D/C/E/F  98   4  99  99  komut  523/ 776  yon   +273 rota   +273 hata   +0  rota  1344 mm
  +11319 ms T        D/C/E/F  98   2  99  99  komut  557/ 742  yon   +273 rota   +273 hata   +0  rota  1344 mm
  +11330 ms T        D/C/E/F  98   2  99  99  komut  566/ 733  yon   +273 rota   +273 hata   +1  rota  1344 mm
  +11342 ms T        D/C/E/F  98   4  99  99  komut  572/ 727  yon   +273 rota   +273 hata   +1  rota  1344 mm
  +11355 ms T        D/C/E/F  98  19  99  99  komut  604/ 695  yon   +274 rota   +273 hata   +1  rota  1344 mm
  +11365 ms T        D/C/E/F  98  77  99  99  komut  720/ 579  yon   +274 rota   +275 hata   -1  rota  1350 mm
  +11378 ms T        D/C/E/F  70  99  99  99  komut  698/ 601  yon   +275 rota   +276 hata   -1  rota  1352 mm
  +11388 ms SOL_BAS  D/C/E/F   3  99  99  99  komut  283/ 792  yon   +275 rota   +276 hata   -1  rota  1352 mm
  +11399 ms SOL      D/C/E/F   0  99  99  99  komut  283/ 792  yon   +276 rota   +276 hata   -0  rota  1352 mm
  +11409 ms SOL      D/C/E/F   9  99  99  99  komut  283/ 792  yon   +276 rota   +276 hata   +0  rota  1352 mm
  +11420 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +277 rota   +276 hata   +1  rota  1352 mm
  +11432 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +277 rota   +276 hata   +1  rota  1352 mm
  +11444 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon   +278 rota   +278 hata   -0  rota  1356 mm
  +11456 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon   +278 rota   +281 hata   -2  rota  1360 mm
  +11467 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +279 rota   +281 hata   -2  rota  1360 mm
  +11478 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +280 rota   +281 hata   -1  rota  1360 mm
  +11489 ms SOL      D/C/E/F  97  98  99  99  komut  283/ 792  yon   +281 rota   +281 hata   +0  rota  1360 mm
  +11500 ms SOL      D/C/E/F  97  98  99  99  komut  283/ 792  yon   +282 rota   +281 hata   +1  rota  1360 mm
  +11512 ms SOL      D/C/E/F  97  98  99  99  komut  283/ 792  yon   +283 rota   +281 hata   +2  rota  1360 mm
  +11524 ms SOL      D/C/E/F  97  98  99  99  komut  283/ 792  yon   +285 rota   +284 hata   +1  rota  1364 mm
  +11536 ms SOL      D/C/E/F  97  98  99  99  komut  283/ 792  yon   +287 rota   +287 hata   -1  rota  1368 mm
  +11547 ms SOL      D/C/E/F  97  98  99  99  komut  283/ 792  yon   +289 rota   +287 hata   +1  rota  1368 mm
  +11559 ms SOL      D/C/E/F  97  98  99  99  komut  283/ 792  yon   +291 rota   +291 hata   -0  rota  1372 mm
  +11570 ms SOL      D/C/E/F  97  98  99  99  komut  283/ 792  yon   +293 rota   +295 hata   -1  rota  1376 mm
  +11580 ms SOL      D/C/E/F  97  98  99  99  komut  283/ 792  yon   +296 rota   +295 hata   +1  rota  1376 mm
  +11593 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon   +298 rota   +299 hata   -0  rota  1380 mm
  +11604 ms SOL      D/C/E/F  97  98  98  99  komut  283/ 792  yon   +302 rota   +304 hata   -2  rota  1387 mm
  +11616 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon   +304 rota   +308 hata   -3  rota  1392 mm
  +11628 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon   +307 rota   +311 hata   -4  rota  1398 mm
  +11639 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon   +310 rota   +313 hata   -3  rota  1450 mm
  +11650 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +313 rota   +315 hata   -1  rota  1490 mm
  +11662 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +316 rota   +314 hata   +2  rota  1540 mm
  +11674 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +319 rota   +315 hata   +4  rota  1565 mm
  +11684 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +322 rota   +317 hata   +6  rota  1570 mm
  +11695 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +325 rota   +319 hata   +6  rota  1573 mm
  +11706 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +328 rota   +321 hata   +6  rota  1578 mm
  +11718 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +330 rota   +325 hata   +6  rota  1582 mm
  +11729 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +333 rota   +331 hata   +2  rota  1588 mm
  +11740 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +336 rota   +337 hata   -1  rota  1592 mm
  +11752 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +338 rota   +337 hata   +1  rota  1592 mm
  +11765 ms SOL      D/C/E/F  69  99  99  99  komut  283/ 792  yon   +341 rota   +340 hata   +1  rota  1594 mm
  +11776 ms SOL      D/C/E/F   2  99  99  99  komut  283/ 792  yon   +344 rota   +348 hata   -5  rota  1599 mm
  +11786 ms SOL      D/C/E/F   1  99  99  99  komut  283/ 792  yon   +346 rota   +351 hata   -5  rota  1600 mm
  +11797 ms SOL      D/C/E/F  26  99  99  99  komut  283/ 792  yon   +348 rota   +350 hata   -2  rota  1600 mm
  +11810 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +351 rota   +350 hata   +0  rota  1600 mm
  +11822 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +354 rota   +351 hata   +3  rota  1600 mm
  +11834 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +356 rota   +350 hata   +6  rota  1600 mm
  +11840 ms SOL      D/C/E/F  98  16  99  99  komut  283/ 792  yon   +357 rota   +355 hata   +2  rota  1603 mm
  +11851 ms SOL_BIT  D/C/E/F  98   0  99  98  komut  729/-220  yon   +360 rota   +363 hata   -3  rota  1607 mm
  +11864 ms T        D/C/E/F  98  49  98  98  komut  729/-220  yon   +363 rota   +365 hata   -2  rota  1608 mm
  +11874 ms T        D/C/E/F  98  99  98  98  komut  729/-220  yon   +365 rota   +365 hata   -0  rota  1608 mm
  +11887 ms T        D/C/E/F  98  99  98  98  komut  729/-220  yon   +367 rota   +365 hata   +3  rota  1608 mm
  +11899 ms T        D/C/E/F  98  98  40  98  komut  729/-220  yon   +370 rota   +365 hata   +5  rota  1608 mm
  +11911 ms T        D/C/E/F  98  98   1  98  komut  852/ 291  yon   +371 rota   +366 hata   +5  rota  1608 mm
  +11924 ms T        D/C/E/F  97  98  38  98  komut  789/ 414  yon   +372 rota   +365 hata   +7  rota  1608 mm
  +11937 ms T        D/C/E/F  97  98  63  98  komut  612/ 651  yon   +373 rota   +365 hata   +7  rota  1608 mm
  +11950 ms T        D/C/E/F  97  98  59  98  komut  505/ 794  yon   +372 rota   +365 hata   +7  rota  1608 mm
  +11960 ms T        D/C/E/F  97  98  23  98  komut  513/ 786  yon   +371 rota   +365 hata   +6  rota  1608 mm
  +11973 ms T        D/C/E/F  97  98   0  98  komut  478/ 821  yon   +369 rota   +365 hata   +4  rota  1608 mm
  +11986 ms T        D/C/E/F  97  98  11  98  komut  444/ 855  yon   +367 rota   +365 hata   +2  rota  1608 mm
  +11997 ms T        D/C/E/F  97  98  83  98  komut  370/ 930  yon   +365 rota   +365 hata   +0  rota  1608 mm
  +12007 ms T        D/C/E/F  97  98  99  98  komut  370/ 930  yon   +364 rota   +365 hata   -1  rota  1608 mm
  +12017 ms T        D/C/E/F  97  98  99  99  komut  376/ 923  yon   +362 rota   +365 hata   -2  rota  1608 mm
  +12030 ms T        D/C/E/F  97  98  98  98  komut  430/ 869  yon   +361 rota   +365 hata   -4  rota  1608 mm
  +12042 ms T        D/C/E/F  97  98  98  98  komut  481/ 818  yon   +359 rota   +365 hata   -5  rota  1608 mm
  +12054 ms T        D/C/E/F  97   4  98  98  komut  380/ 919  yon   +358 rota   +365 hata   -6  rota  1608 mm
  +12068 ms T        D/C/E/F  97   2  98  99  komut  468/ 831  yon   +358 rota   +365 hata   -7  rota  1608 mm
  +12081 ms T        D/C/E/F  97   0  98  99  komut  508/ 791  yon   +358 rota   +365 hata   -7  rota  1608 mm
  +12094 ms T        D/C/E/F  97   1  98  98  komut  560/ 739  yon   +358 rota   +365 hata   -7  rota  1608 mm
  +12107 ms T        D/C/E/F  97   2  98  98  komut  595/ 704  yon   +358 rota   +365 hata   -7  rota  1608 mm
  +12120 ms T        D/C/E/F  97   6  98  98  komut  648/ 651  yon   +359 rota   +365 hata   -6  rota  1608 mm
  +12132 ms T        D/C/E/F  97  25  98  98  komut  687/ 612  yon   +359 rota   +365 hata   -5  rota  1608 mm
  +12145 ms T        D/C/E/F  97  40  98  98  komut  732/ 567  yon   +360 rota   +365 hata   -4  rota  1608 mm
  +12158 ms T        D/C/E/F  98  60  98  98  komut  782/ 517  yon   +361 rota   +365 hata   -3  rota  1608 mm
  +12171 ms T        D/C/E/F  98  99  98  98  komut  816/ 483  yon   +363 rota   +365 hata   -2  rota  1608 mm
  +12184 ms T        D/C/E/F  98  99  98  98  komut  789/ 510  yon   +364 rota   +365 hata   -1  rota  1608 mm
  +12194 ms T        D/C/E/F  98  98  98  98  komut  778/ 521  yon   +364 rota   +365 hata   -1  rota  1608 mm
  +12204 ms T        D/C/E/F  39  98  98  98  komut  693/ 606  yon   +365 rota   +365 hata   -0  rota  1608 mm
  +12209 ms SOL_BAS  D/C/E/F   2  98  98  98  komut  283/ 792  yon   +365 rota   +365 hata   +0  rota  1608 mm
  +12219 ms SOL      D/C/E/F   0  98  98  98  komut  283/ 792  yon   +365 rota   +365 hata   +1  rota  1608 mm
  +12229 ms SOL      D/C/E/F  12  98  98  98  komut  283/ 792  yon   +366 rota   +365 hata   +1  rota  1608 mm
  +12240 ms SOL      D/C/E/F  99  98  98  98  komut  283/ 792  yon   +366 rota   +365 hata   +1  rota  1608 mm
  +12250 ms SOL      D/C/E/F  97  98  98  98  komut  283/ 792  yon   +365 rota   +365 hata   +1  rota  1608 mm
  +12261 ms SOL      D/C/E/F  97  98  98  98  komut  283/ 792  yon   +365 rota   +365 hata   +1  rota  1608 mm
  +12273 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon   +365 rota   +365 hata   +0  rota  1608 mm
  +12284 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon   +365 rota   +365 hata   +0  rota  1608 mm
  +12295 ms SOL      D/C/E/F  98  99  98  99  komut  283/ 792  yon   +365 rota   +365 hata   +0  rota  1608 mm
  +12319 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +365 rota   +364 hata   +1  rota  1608 mm
  +12330 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +367 rota   +365 hata   +2  rota  1608 mm
  +12342 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +368 rota   +365 hata   +3  rota  1608 mm
  +12354 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +370 rota   +365 hata   +5  rota  1608 mm
  +12365 ms SOL      D/C/E/F  97  98  97  98  komut  283/ 792  yon   +371 rota   +365 hata   +6  rota  1608 mm
  +12378 ms SOL      D/C/E/F  97  97  97  98  komut  283/ 792  yon   +374 rota   +377 hata   -3  rota  1615 mm
  +12388 ms SOL      D/C/E/F  97  97  97  98  komut  283/ 792  yon   +376 rota   +379 hata   -3  rota  1616 mm
  +12399 ms SOL      D/C/E/F  97  97  97  98  komut  283/ 792  yon   +378 rota   +379 hata   -0  rota  1616 mm
  +12410 ms SOL      D/C/E/F  97  97  97  98  komut  283/ 792  yon   +381 rota   +379 hata   +2  rota  1616 mm
  +12421 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +384 rota   +381 hata   +2  rota  1618 mm
  +12432 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +387 rota   +387 hata   -0  rota  1621 mm
  +12443 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +389 rota   +393 hata   -4  rota  1627 mm
  +12454 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +392 rota   +399 hata   -7  rota  1632 mm
  +12466 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +395 rota   +401 hata   -6  rota  1636 mm
  +12477 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +398 rota   +403 hata   -5  rota  1641 mm
  +12487 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +400 rota   +404 hata   -3  rota  1646 mm
  +12497 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +403 rota   +404 hata   -2  rota  1720 mm
  +12507 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +405 rota   +405 hata   +1  rota  1900 mm
  +12518 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +408 rota   +407 hata   +1  rota  2116 mm
  +12529 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +411 rota   +410 hata   +1  rota  2225 mm
  +12539 ms SOL      D/C/E/F  97  97  96  97  komut  283/ 792  yon   +414 rota   +411 hata   +2  rota  2229 mm
  +12550 ms SOL      D/C/E/F  97  97  96  97  komut  283/ 792  yon   +416 rota   +413 hata   +3  rota  2233 mm
  +12561 ms SOL      D/C/E/F  97  97  96  97  komut  283/ 792  yon   +418 rota   +415 hata   +4  rota  2237 mm
  +12572 ms SOL      D/C/E/F  98  97  96  97  komut  283/ 792  yon   +421 rota   +417 hata   +4  rota  2242 mm
  +12582 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +423 rota   +419 hata   +4  rota  2246 mm
  +12593 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +425 rota   +421 hata   +4  rota  2250 mm
  +12605 ms SOL      D/C/E/F  97  97  96  97  komut  283/ 792  yon   +428 rota   +425 hata   +3  rota  2257 mm
  +12615 ms SOL      D/C/E/F  97  97  96  97  komut  283/ 792  yon   +430 rota   +427 hata   +3  rota  2261 mm
  +12627 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +433 rota   +430 hata   +2  rota  2266 mm
  +12638 ms SOL      D/C/E/F  88  98  97  97  komut  283/ 792  yon   +435 rota   +434 hata   +1  rota  2273 mm
  +12650 ms SOL      D/C/E/F   3  97  97  97  komut  283/ 792  yon   +438 rota   +437 hata   +1  rota  2278 mm
  +12663 ms SOL      D/C/E/F   0  98  97  97  komut  283/ 792  yon   +441 rota   +440 hata   +1  rota  2285 mm
  +12675 ms SOL      D/C/E/F  99  97  97  97  komut  283/ 792  yon   +443 rota   +442 hata   +1  rota  2288 mm
  +12686 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +446 rota   +445 hata   +1  rota  2293 mm
  +12698 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +448 rota   +449 hata   -0  rota  2300 mm
  +12710 ms SOL      D/C/E/F  98   2  97  97  komut  283/ 792  yon   +451 rota   +451 hata   -0  rota  2304 mm
  +12712 ms SOL      D/C/E/F  98   2  97  97  komut  283/ 792  yon   +451 rota   +451 hata   -0  rota  2304 mm
  +12723 ms SOL_BIT  D/C/E/F  98   3  98  97  komut  729/-220  yon   +454 rota   +455 hata   -1  rota  2311 mm
  +12733 ms T        D/C/E/F  98  99  97  97  komut  729/-220  yon   +456 rota   +456 hata   +0  rota  2312 mm
  +12743 ms T        D/C/E/F  98  98  97  97  komut  729/-220  yon   +458 rota   +456 hata   +2  rota  2312 mm
  +12754 ms T        D/C/E/F  98  98  97  97  komut  729/-220  yon   +461 rota   +456 hata   +5  rota  2312 mm
  +12764 ms T        D/C/E/F  98  97   1  97  komut  729/-220  yon   +463 rota   +456 hata   +7  rota  2312 mm
  +12775 ms T        D/C/E/F  97  97   0  98  komut  852/ 291  yon   +464 rota   +456 hata   +8  rota  2312 mm
  +12787 ms T        D/C/E/F  97  97  44  97  komut  832/ 371  yon   +466 rota   +457 hata   +9  rota  2312 mm
  +12797 ms T        D/C/E/F  97  97  98  97  komut  684/ 579  yon   +467 rota   +456 hata  +11  rota  2312 mm
  +12809 ms T        D/C/E/F  97  97  98  97  komut  582/ 717  yon   +467 rota   +456 hata  +10  rota  2312 mm
  +12822 ms T        D/C/E/F  97  97  98  97  komut  458/ 841  yon   +466 rota   +456 hata  +10  rota  2312 mm
  +12835 ms T        D/C/E/F  97  97  73  97  komut  404/ 895  yon   +464 rota   +456 hata   +8  rota  2312 mm
  +12848 ms T        D/C/E/F  97  97   5  97  komut  490/ 809  yon   +463 rota   +456 hata   +7  rota  2312 mm
  +12861 ms T        D/C/E/F  97  97   2  97  komut  462/ 837  yon   +460 rota   +455 hata   +5  rota  2312 mm
  +12873 ms T        D/C/E/F  97  97  63  97  komut  384/ 915  yon   +458 rota   +456 hata   +2  rota  2312 mm
  +12883 ms T        D/C/E/F  97  97  98  97  komut  370/ 930  yon   +457 rota   +456 hata   +1  rota  2312 mm
  +12897 ms T        D/C/E/F  97  97  97  97  komut  436/ 863  yon   +455 rota   +456 hata   -0  rota  2312 mm
  +12910 ms T        D/C/E/F  97  98  97  97  komut  513/ 786  yon   +454 rota   +456 hata   -2  rota  2312 mm
  +12923 ms T        D/C/E/F  97  66  97  97  komut  544/ 755  yon   +453 rota   +456 hata   -2  rota  2312 mm
  +12936 ms T        D/C/E/F  97  14  97  97  komut  481/ 818  yon   +453 rota   +456 hata   -3  rota  2312 mm
  +12946 ms T        D/C/E/F  97   2  97  97  komut  520/ 779  yon   +453 rota   +456 hata   -3  rota  2312 mm
  +12958 ms T        D/C/E/F  97   2  97  97  komut  557/ 742  yon   +453 rota   +456 hata   -3  rota  2312 mm
  +12971 ms T        D/C/E/F  97   2  97  97  komut  596/ 703  yon   +454 rota   +456 hata   -2  rota  2312 mm
  +12983 ms T        D/C/E/F  97   2  97  97  komut  635/ 664  yon   +454 rota   +456 hata   -2  rota  2312 mm
  +12993 ms T        D/C/E/F  97   3  97  97  komut  640/ 659  yon   +455 rota   +456 hata   -1  rota  2312 mm
  +13003 ms T        D/C/E/F  97   7  97  97  komut  677/ 622  yon   +455 rota   +456 hata   -1  rota  2312 mm
  +13016 ms T        D/C/E/F  98  36  97  97  komut  728/ 571  yon   +456 rota   +456 hata   +1  rota  2312 mm
  +13030 ms T        D/C/E/F  97  58  97  97  komut  749/ 550  yon   +457 rota   +456 hata   +2  rota  2312 mm
  +13043 ms T        D/C/E/F  97  85  97  97  komut  783/ 516  yon   +458 rota   +458 hata   +0  rota  2315 mm
  +13057 ms T        D/C/E/F  97  98  97  98  komut  759/ 540  yon   +459 rota   +461 hata   -2  rota  2320 mm
  +13070 ms T        D/C/E/F  38  98  97  98  komut  689/ 610  yon   +460 rota   +461 hata   -1  rota  2320 mm
  +13079 ms SOL_BAS  D/C/E/F   1  97  97  98  komut  283/ 792  yon   +460 rota   +461 hata   -0  rota  2320 mm
  +13092 ms SOL      D/C/E/F   0  97  97  97  komut  283/ 792  yon   +460 rota   +461 hata   -0  rota  2320 mm
  +13103 ms SOL      D/C/E/F  23  97  97  97  komut  283/ 792  yon   +461 rota   +461 hata   -0  rota  2320 mm
  +13113 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +460 rota   +461 hata   -0  rota  2320 mm
  +13123 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +460 rota   +461 hata   -0  rota  2320 mm
  +13133 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +460 rota   +461 hata   -0  rota  2320 mm
  +13144 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +460 rota   +461 hata   -0  rota  2320 mm
  +13155 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +460 rota   +461 hata   -0  rota  2320 mm
  +13167 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +461 rota   +461 hata   -0  rota  2320 mm
  +13178 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +461 rota   +461 hata   +0  rota  2320 mm
  +13189 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +462 rota   +461 hata   +1  rota  2320 mm
  +13199 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +462 rota   +463 hata   -1  rota  2324 mm
  +13212 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +464 rota   +466 hata   -2  rota  2328 mm
  +13222 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +465 rota   +465 hata   -0  rota  2328 mm
  +13234 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +467 rota   +468 hata   -1  rota  2333 mm
  +13246 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +470 rota   +472 hata   -2  rota  2338 mm
  +13259 ms SOL      D/C/E/F  97  98  97  97  komut  283/ 792  yon   +473 rota   +476 hata   -3  rota  2346 mm
  +13270 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +475 rota   +479 hata   -4  rota  2351 mm
  +13282 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +478 rota   +482 hata   -4  rota  2356 mm
  +13292 ms SOL      D/C/E/F  97  98  97  97  komut  283/ 792  yon   +480 rota   +484 hata   -4  rota  2361 mm
  +13302 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +483 rota   +487 hata   -4  rota  2367 mm
  +13331 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +486 rota   +489 hata   -2  rota  2373 mm
  +13341 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +493 rota   +494 hata   -1  rota  2453 mm
  +13353 ms SOL      D/C/E/F  98  98  97  96  komut  283/ 792  yon   +496 rota   +495 hata   +1  rota  2536 mm
  +13364 ms SOL      D/C/E/F  98  98  97  96  komut  283/ 792  yon   +499 rota   +497 hata   +2  rota  2564 mm
  +13377 ms SOL      D/C/E/F  98  98  98  97  komut  283/ 792  yon   +502 rota   +500 hata   +2  rota  2574 mm
  +13387 ms SOL      D/C/E/F  99  99  98  97  komut  283/ 792  yon   +505 rota   +504 hata   +1  rota  2586 mm
  +13397 ms SOL      D/C/E/F  99  99  98  97  komut  283/ 792  yon   +507 rota   +506 hata   +0  rota  2590 mm
  +13407 ms SOL      D/C/E/F  99  99  98  97  komut  283/ 792  yon   +509 rota   +510 hata   -0  rota  2597 mm
  +13417 ms SOL      D/C/E/F  99  99  99  97  komut  283/ 792  yon   +512 rota   +512 hata   -0  rota  2601 mm
  +13429 ms SOL      D/C/E/F  99  99  99  97  komut  283/ 792  yon   +514 rota   +514 hata   +0  rota  2605 mm
  +13440 ms SOL      D/C/E/F  99  99  99  97  komut  283/ 792  yon   +517 rota   +517 hata   +0  rota  2609 mm
  +13450 ms SOL      D/C/E/F  99  99  99  97  komut  283/ 792  yon   +519 rota   +519 hata   -0  rota  2614 mm
  +13460 ms SOL      D/C/E/F  99  99  99  97  komut  283/ 792  yon   +521 rota   +522 hata   -1  rota  2618 mm
  +13473 ms SOL      D/C/E/F  99  99  99  97  komut  283/ 792  yon   +524 rota   +525 hata   -1  rota  2623 mm
  +13484 ms SOL      D/C/E/F  17  99  99  97  komut  283/ 792  yon   +526 rota   +528 hata   -1  rota  2628 mm
  +13496 ms SOL      D/C/E/F   2  99  99  97  komut  283/ 792  yon   +529 rota   +530 hata   -2  rota  2633 mm
  +13507 ms SOL      D/C/E/F   4  99  99  97  komut  283/ 792  yon   +531 rota   +534 hata   -2  rota  2639 mm
  +13517 ms SOL      D/C/E/F  76  99  99  97  komut  283/ 792  yon   +534 rota   +535 hata   -1  rota  2640 mm
  +13528 ms SOL      D/C/E/F  99  99  99  97  komut  283/ 792  yon   +536 rota   +535 hata   +1  rota  2641 mm
  +13540 ms SOL      D/C/E/F  99  99  99  97  komut  283/ 792  yon   +539 rota   +538 hata   +1  rota  2646 mm
  +13546 ms SOL      D/C/E/F  99  19  98  97  komut  283/ 792  yon   +540 rota   +540 hata   +0  rota  2649 mm
  +13557 ms SOL_BIT  D/C/E/F  99   4  98  97  komut  729/-220  yon   +543 rota   +543 hata   -0  rota  2655 mm
  +13567 ms T        D/C/E/F  99  28  98  97  komut  729/-220  yon   +545 rota   +544 hata   +1  rota  2656 mm
  +13578 ms T        D/C/E/F  99  99  98  97  komut  729/-220  yon   +547 rota   +544 hata   +3  rota  2656 mm
  +13588 ms T        D/C/E/F  99  99  98  97  komut  729/-220  yon   +549 rota   +544 hata   +5  rota  2656 mm
  +13598 ms T        D/C/E/F  99  99  98  97  komut  729/-220  yon   +551 rota   +544 hata   +8  rota  2656 mm
  +13608 ms T        D/C/E/F  99  99   6  97  komut  852/ 291  yon   +553 rota   +545 hata   +8  rota  2656 mm
  +13618 ms T        D/C/E/F  99  99   3  97  komut  882/ 321  yon   +554 rota   +544 hata  +10  rota  2656 mm
  +13631 ms T        D/C/E/F  99  99   5  97  komut  809/ 454  yon   +555 rota   +544 hata  +11  rota  2656 mm
  +13644 ms T        D/C/E/F  99  99  50  97  komut  602/ 697  yon   +555 rota   +544 hata  +11  rota  2656 mm
  +13657 ms T        D/C/E/F  99  99  31  97  komut  512/ 787  yon   +554 rota   +544 hata  +10  rota  2656 mm
  +13667 ms T        D/C/E/F  99  98   6  97  komut  469/ 830  yon   +553 rota   +544 hata   +9  rota  2656 mm
  +13680 ms T        D/C/E/F  99  98   6  97  komut  410/ 889  yon   +551 rota   +544 hata   +7  rota  2656 mm
  +13693 ms T        D/C/E/F  99  98  60  97  komut  370/ 930  yon   +548 rota   +544 hata   +5  rota  2656 mm
  +13706 ms T        D/C/E/F  98  98  99  97  komut  370/ 930  yon   +546 rota   +544 hata   +2  rota  2656 mm
  +13719 ms T        D/C/E/F  99  98  98  97  komut  370/ 930  yon   +544 rota   +544 hata   -0  rota  2656 mm
  +13731 ms T        D/C/E/F  99  98  98  97  komut  386/ 913  yon   +542 rota   +544 hata   -2  rota  2656 mm
  +13744 ms T        D/C/E/F  99   5  98  97  komut  370/ 930  yon   +540 rota   +544 hata   -3  rota  2656 mm
  +13756 ms T        D/C/E/F  99   5  98  97  komut  370/ 930  yon   +539 rota   +544 hata   -4  rota  2656 mm
  +13768 ms T        D/C/E/F  99   5  98  97  komut  465/ 834  yon   +539 rota   +544 hata   -5  rota  2656 mm
  +13781 ms T        D/C/E/F  99   7  98  97  komut  501/ 798  yon   +538 rota   +544 hata   -6  rota  2656 mm
  +13794 ms T        D/C/E/F  99  14  98  97  komut  526/ 773  yon   +538 rota   +544 hata   -6  rota  2656 mm
  +13807 ms T        D/C/E/F  99  20  98  97  komut  615/ 684  yon   +538 rota   +544 hata   -6  rota  2656 mm
  +13820 ms T        D/C/E/F  99  23  97  96  komut  626/ 673  yon   +538 rota   +544 hata   -5  rota  2656 mm
  +13830 ms T        D/C/E/F  99  10  98  96  komut  641/ 658  yon   +539 rota   +544 hata   -5  rota  2656 mm
  +13843 ms T        D/C/E/F  99   6  98  97  komut  661/ 638  yon   +540 rota   +544 hata   -4  rota  2656 mm
  +13856 ms T        D/C/E/F  99   5  98  97  komut  672/ 627  yon   +541 rota   +544 hata   -3  rota  2656 mm
  +13866 ms T        D/C/E/F  99   4  98  97  komut  682/ 617  yon   +541 rota   +544 hata   -2  rota  2656 mm
  +13879 ms T        D/C/E/F  99   5  98  97  komut  690/ 609  yon   +542 rota   +544 hata   -1  rota  2656 mm
  +13893 ms T        D/C/E/F  99   8  98  97  komut  689/ 610  yon   +544 rota   +544 hata   -0  rota  2656 mm
  +13905 ms T        D/C/E/F  99  40  93  97  komut  732/ 567  yon   +545 rota   +544 hata   +1  rota  2656 mm
  +13915 ms SOL_BAS  D/C/E/F   4  25   6  64  komut  190/ 792  yon   +545 rota   +544 hata   +2  rota  2656 mm
  +13919 ms SOL_BIT  D/C/E/F   4   5   6   4  komut  584/ 584  yon   +546 rota   +544 hata   +2  rota  2656 mm
  +13930 ms K        D/C/E/F   3   4   4   5  komut  584/ 584  yon   +546 rota   +547 hata   -0  rota  2661 mm
  +13940 ms T        D/C/E/F  27  67  48  84  komut  701/ 598  yon   +547 rota   +548 hata   -2  rota  2664 mm
  +13952 ms T        D/C/E/F  99  99  99  98  komut  713/ 586  yon   +547 rota   +548 hata   -1  rota  2664 mm
  +13962 ms T        D/C/E/F  99  98  98  97  komut  679/ 620  yon   +547 rota   +548 hata   -1  rota  2664 mm
  +13972 ms T        D/C/E/F  98  98  98  97  komut  675/ 624  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +13984 ms T        D/C/E/F  98  98  98  97  komut  650/ 649  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +13996 ms T        D/C/E/F  99  98  98  97  komut  647/ 652  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +14006 ms T        D/C/E/F  99  98  98  97  komut  636/ 663  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +14016 ms T        D/C/E/F  99  99  98  97  komut  638/ 661  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +14026 ms T        D/C/E/F  99  99  98  97  komut  642/ 657  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +14039 ms T        D/C/E/F  99  99  98  97  komut  650/ 649  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +14051 ms T        D/C/E/F  99  99  98  97  komut  656/ 643  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +14061 ms T        D/C/E/F  99  99  98  97  komut  660/ 639  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +14075 ms T        D/C/E/F  99  99  98  97  komut  675/ 624  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +14088 ms T        D/C/E/F  99  99  98  97  komut  670/ 629  yon   +548 rota   +548 hata   -0  rota  2664 mm
  +14098 ms T        D/C/E/F  99  99  98  97  komut  674/ 625  yon   +548 rota   +548 hata   -0  rota  2664 mm
  +14111 ms T        D/C/E/F  99  98  98  97  komut  678/ 621  yon   +548 rota   +548 hata   -0  rota  2664 mm
  +14121 ms T        D/C/E/F  99  98  98  97  komut  667/ 632  yon   +548 rota   +548 hata   -0  rota  2664 mm
  +14133 ms T        D/C/E/F  99  98  98  97  komut  667/ 632  yon   +548 rota   +548 hata   +0  rota  2664 mm
  +14143 ms T        D/C/E/F  99  98  98  97  komut  666/ 633  yon   +548 rota   +548 hata   +0  rota  2664 mm
  +14156 ms T        D/C/E/F  99  98  98  97  komut  659/ 640  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14166 ms T        D/C/E/F  99  98  98  97  komut  652/ 647  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14178 ms T        D/C/E/F  99  98  98  97  komut  643/ 656  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14191 ms T        D/C/E/F  99  98  98  97  komut  645/ 654  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14204 ms T        D/C/E/F  98  98  98  97  komut  652/ 647  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14216 ms T        D/C/E/F  98  98  97  97  komut  642/ 657  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14229 ms T        D/C/E/F  99  98  97  97  komut  653/ 646  yon   +548 rota   +548 hata   +0  rota  2664 mm
  +14239 ms T        D/C/E/F  99  99  92  97  komut  653/ 646  yon   +548 rota   +548 hata   +0  rota  2664 mm
  +14253 ms T        D/C/E/F  99  99  80  97  komut  699/ 600  yon   +548 rota   +548 hata   +0  rota  2664 mm
  +14266 ms T        D/C/E/F  99  99  64  97  komut  706/ 593  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14297 ms T        D/C/E/F  99  99  57  97  komut  716/ 583  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14308 ms T        D/C/E/F  99  99  23  97  komut  754/ 545  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14321 ms T        D/C/E/F  99  98  13  97  komut  744/ 555  yon   +549 rota   +548 hata   +0  rota  2664 mm
  +14334 ms T        D/C/E/F  99  99   2  97  komut  771/ 528  yon   +548 rota   +548 hata   +0  rota  2664 mm
  +14347 ms T        D/C/E/F  99  99   0  98  komut  739/ 560  yon   +548 rota   +548 hata   -0  rota  2664 mm
  +14357 ms T        D/C/E/F  99  99   7  98  komut  729/ 570  yon   +548 rota   +548 hata   -0  rota  2664 mm
  +14370 ms T        D/C/E/F  99  98  20  97  komut  691/ 608  yon   +548 rota   +548 hata   -1  rota  2664 mm
  +14383 ms T        D/C/E/F  98  98  26  97  komut  678/ 621  yon   +547 rota   +548 hata   -1  rota  2664 mm
  +14393 ms T        D/C/E/F  98  98  36  97  komut  641/ 658  yon   +547 rota   +548 hata   -1  rota  2664 mm
  +14403 ms T        D/C/E/F  99  99  64  97  komut  610/ 689  yon   +546 rota   +548 hata   -2  rota  2664 mm
  +14416 ms T        D/C/E/F  99  99  76  98  komut  582/ 717  yon   +546 rota   +548 hata   -3  rota  2664 mm
  +14428 ms T        D/C/E/F  99  99  84  98  komut  564/ 735  yon   +545 rota   +548 hata   -3  rota  2664 mm
  +14438 ms T        D/C/E/F  99  99  77  97  komut  622/ 677  yon   +545 rota   +548 hata   -4  rota  2664 mm
  +14451 ms T        D/C/E/F  99  98  72  97  komut  635/ 664  yon   +544 rota   +548 hata   -4  rota  2664 mm
  +14462 ms T        D/C/E/F  99  99  61  98  komut  655/ 644  yon   +544 rota   +548 hata   -5  rota  2664 mm
  +14475 ms T        D/C/E/F  99  99  34  98  komut  698/ 601  yon   +544 rota   +548 hata   -5  rota  2664 mm
  +14487 ms T        D/C/E/F  99  99   2  98  komut  777/ 522  yon   +543 rota   +548 hata   -5  rota  2664 mm
  +14500 ms T        D/C/E/F  99  99   0  98  komut  767/ 532  yon   +543 rota   +548 hata   -5  rota  2664 mm
  +14510 ms T        D/C/E/F  99  99   1  97  komut  773/ 526  yon   +543 rota   +548 hata   -5  rota  2664 mm
  +14523 ms T        D/C/E/F  99  99  33  97  komut  744/ 555  yon   +543 rota   +548 hata   -5  rota  2664 mm
  +14535 ms T        D/C/E/F  99  99  99  97  komut  620/ 679  yon   +543 rota   +548 hata   -5  rota  2664 mm
  +14547 ms SAG_BAS  D/C/E/F  99  99  99   3  komut  792/ 283  yon   +543 rota   +548 hata   -5  rota  2664 mm
  +14558 ms SAG      D/C/E/F  99  98  98   1  komut  792/ 283  yon   +543 rota   +548 hata   -6  rota  2664 mm
  +14569 ms SAG      D/C/E/F  99  98  98  18  komut  792/ 283  yon   +543 rota   +548 hata   -6  rota  2664 mm
  +14581 ms SAG      D/C/E/F  99  98  98  98  komut  792/ 283  yon   +542 rota   +548 hata   -6  rota  2664 mm
  +14594 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +542 rota   +548 hata   -7  rota  2664 mm
  +14605 ms SAG      D/C/E/F  99  98  98  97  komut  792/ 283  yon   +541 rota   +548 hata   -7  rota  2664 mm
  +14616 ms SAG      D/C/E/F  99  98  98  97  komut  792/ 283  yon   +541 rota   +548 hata   -8  rota  2664 mm
  +14628 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +540 rota   +548 hata   -8  rota  2664 mm
  +14639 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +539 rota   +548 hata   -9  rota  2664 mm
  +14650 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +538 rota   +548 hata  -10  rota  2664 mm
  +14661 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +537 rota   +549 hata  -12  rota  2664 mm
  +14671 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +535 rota   +548 hata  -13  rota  2664 mm
  +14681 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +534 rota   +548 hata  -14  rota  2664 mm
  +14692 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +532 rota   +549 hata  -16  rota  2664 mm
  +14704 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +530 rota   +548 hata  -19  rota  2664 mm
  +14714 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +527 rota   +549 hata  -21  rota  2664 mm
  +14724 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +525 rota   +548 hata  -23  rota  2664 mm
  +14734 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +523 rota   +550 hata  -27  rota  2666 mm
  +14746 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +520 rota   +552 hata  -32  rota  2671 mm
  +14757 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +518 rota   +545 hata  -27  rota  2555 mm
  +14769 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +515  (ROTADAN KOPUK)
  +14781 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +512  (ROTADAN KOPUK)
  +14794 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +509  (ROTADAN KOPUK)
  +14804 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +506  (ROTADAN KOPUK)
  +14814 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +503  (ROTADAN KOPUK)
  +14824 ms SAG      D/C/E/F  99  99  98  97  komut  792/ 283  yon   +501  (ROTADAN KOPUK)
  +14837 ms SAG      D/C/E/F  98  98  98  97  komut  792/ 283  yon   +497  (ROTADAN KOPUK)
  +14848 ms SAG      D/C/E/F  98  98  98  97  komut  792/ 283  yon   +495  (ROTADAN KOPUK)
  +14860 ms SAG      D/C/E/F  98  98  98  97  komut  792/ 283  yon   +492 rota   +450 hata  +42  rota  1261 mm
  +14872 ms SAG      D/C/E/F  98  98  98  97  komut  792/ 283  yon   +489 rota   +450 hata  +39  rota  1256 mm
  +14885 ms SAG      D/C/E/F  98  98  98  97  komut  792/ 283  yon   +486 rota   +450 hata  +36  rota  1250 mm
  +14897 ms SAG      D/C/E/F  98  98  98  97  komut  792/ 283  yon   +483 rota   +449 hata  +34  rota  1246 mm
  +14909 ms SAG      D/C/E/F  98  98  98  97  komut  792/ 283  yon   +481 rota   +449 hata  +31  rota  1242 mm
  +14919 ms SAG      D/C/E/F  98  98  98  98  komut  792/ 283  yon   +478 rota   +450 hata  +28  rota  1236 mm
  +14929 ms SAG      D/C/E/F  98  98  98  58  komut  792/ 283  yon   +476 rota   +450 hata  +27  rota  1233 mm
  +14940 ms SAG      D/C/E/F  98  98  97   3  komut  792/ 283  yon   +474 rota   +450 hata  +24  rota  1226 mm
  +14951 ms SAG      D/C/E/F  98  98  97   4  komut  792/ 283  yon   +471 rota   +450 hata  +21  rota  1221 mm
  +14963 ms SAG      D/C/E/F  98  98  97  12  komut  792/ 283  yon   +468 rota   +449 hata  +19  rota  1217 mm
  +14975 ms SAG      D/C/E/F  98  98  97  98  komut  792/ 283  yon   +466 rota   +450 hata  +16  rota  1210 mm
  +14987 ms SAG      D/C/E/F  97  97  97  97  komut  792/ 283  yon   +463 rota   +450 hata  +13  rota  1205 mm
  +14999 ms SAG      D/C/E/F  97  97  22  97  komut  792/ 283  yon   +460 rota   +450 hata  +10  rota  1199 mm
  +15001 ms SAG      D/C/E/F  97  97  22  97  komut  792/ 283  yon   +460 rota   +450 hata  +10  rota  1199 mm
  +15012 ms SAG_BIT  D/C/E/F  97  97   3  97  komut -220/ 729  yon   +457 rota   +450 hata   +7  rota  1193 mm
  +15022 ms T        D/C/E/F  97  97  19  97  komut -220/ 729  yon   +455 rota   +450 hata   +5  rota  1188 mm
  +15035 ms T        D/C/E/F  97  97  98  97  komut -220/ 729  yon   +452 rota   +450 hata   +2  rota  1184 mm
  +15046 ms T        D/C/E/F  97  97  96  97  komut -220/ 729  yon   +450 rota   +451 hata   -1  rota  1178 mm
  +15058 ms T        D/C/E/F  97   5  96  97  komut -220/ 729  yon   +447 rota   +450 hata   -2  rota  1176 mm
  +15070 ms T        D/C/E/F  97   7  97  97  komut  291/ 852  yon   +446 rota   +449 hata   -3  rota  1174 mm
  +15083 ms T        D/C/E/F  97  69  97  97  komut  482/ 721  yon   +444 rota   +449 hata   -5  rota  1170 mm
  +15093 ms T        D/C/E/F  97  98  97  97  komut  684/ 579  yon   +444 rota   +449 hata   -5  rota  1167 mm
  +15105 ms T        D/C/E/F  97  97  97  97  komut  814/ 485  yon   +445 rota   +449 hata   -5  rota  1164 mm
  +15116 ms T        D/C/E/F  97  97  97  97  komut  894/ 405  yon   +446 rota   +450 hata   -4  rota  1160 mm
  +15129 ms T        D/C/E/F  97  92  97  97  komut  930/ 370  yon   +448 rota   +450 hata   -2  rota  1152 mm
  +15139 ms T        D/C/E/F  97  42  97  97  komut  879/ 420  yon   +449 rota   +450 hata   -1  rota  1140 mm
  +15151 ms T        D/C/E/F  97  10  97  97  komut  826/ 473  yon   +451 rota   +450 hata   +1  rota  1122 mm
  +15164 ms T        D/C/E/F  97   5  97  97  komut  775/ 524  yon   +453 rota   +450 hata   +3  rota  1107 mm
  +15176 ms T        D/C/E/F  98   5  97  97  komut  719/ 580  yon   +454 rota   +450 hata   +5  rota  1097 mm
  +15186 ms T        D/C/E/F  98   5  97  97  komut  700/ 599  yon   +455 rota   +450 hata   +6  rota  1092 mm
  +15199 ms T        D/C/E/F  97   4  97  97  komut  625/ 674  yon   +456 rota   +450 hata   +7  rota  1087 mm
  +15210 ms T        D/C/E/F  97   5  97  97  komut  571/ 728  yon   +457 rota   +450 hata   +7  rota  1081 mm
  +15223 ms T        D/C/E/F  97   5  97  97  komut  539/ 760  yon   +457 rota   +450 hata   +7  rota  1075 mm
  +15233 ms T        D/C/E/F  98  15  97  97  komut  541/ 758  yon   +457 rota   +450 hata   +8  rota  1070 mm
  +15246 ms T        D/C/E/F  98  98  97  97  komut  656/ 643  yon   +457 rota   +450 hata   +8  rota  1064 mm
  +15259 ms SOL_BAS  D/C/E/F   4  97  96  97  komut  283/ 792  yon   +457 rota   +450 hata   +7  rota  1057 mm
  +15282 ms SOL      D/C/E/F   5  97  97  97  komut  283/ 792  yon   +457 rota   +450 hata   +8  rota  1053 mm
  +15294 ms SOL      D/C/E/F  65  97  97  97  komut  283/ 792  yon   +457 rota   +450 hata   +8  rota  1042 mm
  +15306 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +458 rota   +450 hata   +8  rota  1035 mm
  +15318 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +458 rota   +450 hata   +9  rota  1032 mm
  +15330 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +459 rota   +450 hata   +9  rota  1026 mm
  +15342 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +460 rota   +451 hata   +9  rota  1020 mm
  +15352 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +461 rota   +452 hata   +9  rota  1016 mm
  +15363 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +461 rota   +454 hata   +8  rota  1011 mm
  +15374 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +462 rota   +457 hata   +5  rota  1006 mm
  +15385 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +464 rota   +462 hata   +1  rota  1001 mm
  +15397 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +465 rota   +463 hata   +2  rota  1000 mm
  +15409 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +467 rota   +463 hata   +3  rota  1000 mm
  +15420 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +469 rota   +463 hata   +5  rota  1000 mm
  +15433 ms SOL      D/C/E/F  97  97  97  97  komut  283/ 792  yon   +471 rota   +472 hata   -1  rota   994 mm
  +15445 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +473 rota   +475 hata   -2  rota   992 mm
  +15456 ms SOL      D/C/E/F  98  98  98  98  komut  283/ 792  yon   +475 rota   +475 hata   +1  rota   992 mm
  +15469 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +478 rota   +475 hata   +3  rota   992 mm
  +15479 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +480 rota   +480 hata   -0  rota   989 mm
  +15492 ms SOL      D/C/E/F  98  97  97  97  komut  283/ 792  yon   +483 rota   +488 hata   -5  rota   984 mm
  +15503 ms SOL      D/C/E/F  98  98  98  97  komut  283/ 792  yon   +485 rota   +489 hata   -3  rota   984 mm
  +15515 ms SOL      D/C/E/F  98  98  98  97  komut  283/ 792  yon   +488 rota   +489 hata   -0  rota   984 mm
  +15526 ms SOL      D/C/E/F  98  98  98  97  komut  283/ 792  yon   +491 rota   +489 hata   +2  rota   984 mm
  +15536 ms SOL      D/C/E/F  98  98  98  97  komut  283/ 792  yon   +493 rota   +488 hata   +5  rota   984 mm
  +15547 ms SOL      D/C/E/F  99  98  98  97  komut  283/ 792  yon   +496 rota   +492 hata   +4  rota   982 mm
  +15558 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +499 rota   +501 hata   -3  rota   977 mm
  +15570 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +501 rota   +503 hata   -2  rota   976 mm
  +15581 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +504 rota   +503 hata   +1  rota   976 mm
  +15592 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +507 rota   +503 hata   +4  rota   976 mm
  +15603 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +510 rota   +510 hata   -0  rota   972 mm
  +15614 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +512 rota   +517 hata   -4  rota   968 mm
  +15625 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +515 rota   +517 hata   -2  rota   968 mm
  +15638 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +518 rota   +517 hata   +1  rota   968 mm
  +15649 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +520 rota   +517 hata   +3  rota   968 mm
  +15661 ms SOL      D/C/E/F  57  99  99  98  komut  283/ 792  yon   +523 rota   +523 hata   -0  rota   963 mm
  +15673 ms SOL      D/C/E/F   0  99  98  98  komut  283/ 792  yon   +525 rota   +528 hata   -2  rota   960 mm
  +15684 ms SOL      D/C/E/F   0  99  98  98  komut  283/ 792  yon   +528 rota   +528 hata   +0  rota   960 mm
  +15694 ms SOL      D/C/E/F  32  99  98  98  komut  283/ 792  yon   +530 rota   +528 hata   +2  rota   959 mm
  +15704 ms SOL      D/C/E/F  99  99  98  97  komut  283/ 792  yon   +532 rota   +532 hata   +0  rota   955 mm
  +15717 ms SOL      D/C/E/F  99  99  98  97  komut  283/ 792  yon   +535 rota   +536 hata   -0  rota   948 mm
  +15729 ms SOL      D/C/E/F  99  97  98  97  komut  283/ 792  yon   +538 rota   +538 hata   -0  rota   944 mm
  +15738 ms SOL      D/C/E/F  99   9  98  97  komut  283/ 792  yon   +540 rota   +539 hata   +1  rota   940 mm
  +15750 ms SOL_BIT  D/C/E/F  99   1  98  97  komut  729/-220  yon   +543 rota   +540 hata   +3  rota   934 mm
  +15761 ms T        D/C/E/F  99   0  98  97  komut  729/-220  yon   +545 rota   +541 hata   +5  rota   929 mm
  +15773 ms T        D/C/E/F  99  34  98  97  komut  729/-220  yon   +548 rota   +541 hata   +7  rota   924 mm
  +15784 ms T        D/C/E/F  99  99  98  97  komut  729/-220  yon   +550 rota   +541 hata   +9  rota   919 mm
  +15795 ms T        D/C/E/F  99  99  98  97  komut  729/-220  yon   +552 rota   +540 hata  +12  rota   915 mm
  +15805 ms T        D/C/E/F  99  99  98  97  komut  825/ 318  yon   +553 rota   +541 hata  +12  rota   914 mm
  +15818 ms T        D/C/E/F  99  99  98  97  komut  716/ 487  yon   +555 rota   +541 hata  +14  rota   910 mm
  +15831 ms T        D/C/E/F  99  99  99  97  komut  589/ 674  yon   +555 rota   +541 hata  +14  rota   905 mm
  +15844 ms T        D/C/E/F  99  99  98  98  komut  468/ 831  yon   +554 rota   +541 hata  +14  rota   900 mm
  +15857 ms T        D/C/E/F  99  98  98  98  komut  381/ 918  yon   +553 rota   +541 hata  +13  rota   893 mm
  +15870 ms T        D/C/E/F  99   2  98  98  komut  370/ 930  yon   +551 rota   +540 hata  +11  rota   887 mm
  +15882 ms T        D/C/E/F  99  23  98  97  komut  370/ 930  yon   +549 rota   +540 hata   +9  rota   879 mm
  +15892 ms T        D/C/E/F  99  23  98  97  komut  370/ 930  yon   +548 rota   +539 hata   +9  rota   878 mm
  +15901 ms SOL_BAS  D/C/E/F   5  99  98  98  komut  283/ 792  yon   +547 rota   +540 hata   +7  rota   872 mm
  +15914 ms SOL      D/C/E/F   0  99  98  98  komut  283/ 792  yon   +545 rota   +540 hata   +5  rota   864 mm
  +15924 ms SOL      D/C/E/F   2  98  98  97  komut  283/ 792  yon   +544 rota   +540 hata   +4  rota   859 mm
  +15934 ms SOL      D/C/E/F  84  98  97  97  komut  283/ 792  yon   +543 rota   +540 hata   +4  rota   854 mm
  +15944 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +543 rota   +540 hata   +3  rota   850 mm
  +15957 ms SOL      D/C/E/F  98  98  97  97  komut  283/ 792  yon   +542 rota   +539 hata   +3  rota   845 mm
  +15967 ms SOL      D/C/E/F  99  98  97  97  komut  283/ 792  yon   +543 rota   +540 hata   +3  rota   842 mm
  +15977 ms SOL      D/C/E/F  99  98  97  97  komut  283/ 792  yon   +543 rota   +539 hata   +3  rota   837 mm
  +15987 ms SOL      D/C/E/F  99  98  97  97  komut  283/ 792  yon   +543 rota   +540 hata   +4  rota   834 mm
  +15998 ms SOL      D/C/E/F  99  98  97  97  komut  283/ 792  yon   +544 rota   +540 hata   +4  rota   830 mm
  +16010 ms SOL      D/C/E/F  99  98  97  97  komut  283/ 792  yon   +545 rota   +540 hata   +5  rota   824 mm
  +16020 ms SOL      D/C/E/F  99  99  97  97  komut  283/ 792  yon   +546 rota   +540 hata   +6  rota   821 mm
  +16032 ms SOL      D/C/E/F  99  99  97  97  komut  283/ 792  yon   +548 rota   +540 hata   +8  rota   816 mm
  +16043 ms SOL      D/C/E/F  99  99  98  97  komut  283/ 792  yon   +549 rota   +540 hata   +9  rota   812 mm
  +16055 ms SOL      D/C/E/F  99  99  98  97  komut  283/ 792  yon   +551 rota   +540 hata  +11  rota   807 mm
  +16065 ms SOL      D/C/E/F  99  98  98  97  komut  283/ 792  yon   +553 rota   +540 hata  +13  rota   802 mm
  +16078 ms SOL      D/C/E/F  99  98  98  97  komut  283/ 792  yon   +556 rota   +539 hata  +16  rota   795 mm
  +16089 ms SOL      D/C/E/F  99  98  98  97  komut  283/ 792  yon   +558 rota   +540 hata  +18  rota   792 mm
  +16100 ms SOL      D/C/E/F  99  98  98  97  komut  283/ 792  yon   +560 rota   +540 hata  +20  rota   787 mm
  +16112 ms SOL      D/C/E/F  99  98  98  97  komut  283/ 792  yon   +562 rota   +539 hata  +23  rota   781 mm
  +16123 ms SOL      D/C/E/F  99  98  98  97  komut  283/ 792  yon   +564 rota   +540 hata  +25  rota   777 mm
  +16134 ms SOL      D/C/E/F  99  98  98  98  komut  283/ 792  yon   +567 rota   +540 hata  +27  rota   773 mm
  +16146 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon   +569 rota   +539 hata  +30  rota   766 mm
  +16157 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon   +572 rota   +540 hata  +32  rota   762 mm
  +16169 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon   +575 rota   +543 hata  +32  rota   768 mm
  +16182 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon   +578  (ROTADAN KOPUK)
  +16192 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon   +580  (ROTADAN KOPUK)
  +16204 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon   +583  (ROTADAN KOPUK)
  +16214 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon   +585  (ROTADAN KOPUK)
  +16225 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon   +588  (ROTADAN KOPUK)
  +16236 ms SOL      D/C/E/F  99  99  98  98  komut  283/ 792  yon   +590  (ROTADAN KOPUK)
  +16247 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +593  (ROTADAN KOPUK)
  +16258 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +595  (ROTADAN KOPUK)
  +16268 ms SOL      D/C/E/F  99  99  99  98  komut  283/ 792  yon   +598  (ROTADAN KOPUK)
  +16280 ms SOL      D/C/E/F  99  99  99  99  komut  283/ 792  yon   +600  (ROTADAN KOPUK)
  +16293 ms SOL      D/C/E/F  99  99  99  99  komut  283/ 792  yon   +603  (ROTADAN KOPUK)
  +16318 ms SOL      D/C/E/F  99  99  99  99  komut  283/ 792  yon   +605  (ROTADAN KOPUK)
  +16330 ms SOL      D/C/E/F   6  99  99  99  komut  283/ 792  yon   +611 rota   +630 hata  -19  rota  1034 mm
  +16342 ms SOL      D/C/E/F   0  99  99  99  komut  283/ 792  yon   +614 rota   +630 hata  -16  rota  1040 mm
  +16354 ms SOL      D/C/E/F   1  99  99  99  komut  283/ 792  yon   +617 rota   +630 hata  -14  rota  1044 mm
  +16365 ms SOL      D/C/E/F  52  99  99  99  komut  283/ 792  yon   +619 rota   +630 hata  -11  rota  1049 mm
  +16377 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +622 rota   +630 hata   -8  rota  1056 mm
  +16388 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon   +624 rota   +631 hata   -7  rota  1059 mm
  +16393 ms SOL      D/C/E/F  98  34  99  99  komut  283/ 792  yon   +625 rota   +630 hata   -5  rota  1063 mm
  +16405 ms SOL_BIT  D/C/E/F  98   1  99  99  komut  729/-220  yon   +628 rota   +630 hata   -2  rota  1068 mm
  +16416 ms T        D/C/E/F  98   3  99  99  komut  729/-220  yon   +631 rota   +630 hata   +1  rota  1073 mm
  +16427 ms T        D/C/E/F  98  98  99  99  komut  729/-220  yon   +633 rota   +630 hata   +3  rota  1077 mm
  +16438 ms T        D/C/E/F  97  99  98  99  komut  729/-220  yon   +635 rota   +630 hata   +6  rota  1082 mm
  +16450 ms T        D/C/E/F  97  98  98  99  komut  729/-220  yon   +638 rota   +630 hata   +8  rota  1085 mm
  +16462 ms T        D/C/E/F  97  98  25  99  komut  852/ 291  yon   +639 rota   +630 hata   +9  rota  1088 mm
  +16474 ms T        D/C/E/F  97  98   0  99  komut  862/ 341  yon   +640 rota   +631 hata  +10  rota  1090 mm
  +16486 ms T        D/C/E/F  97  98   0  99  komut  744/ 519  yon   +641 rota   +630 hata  +11  rota  1095 mm
  +16499 ms T        D/C/E/F  97  98   0  99  komut  616/ 683  yon   +640 rota   +630 hata  +10  rota  1100 mm
  +16511 ms T        D/C/E/F  97  98   0  99  komut  504/ 795  yon   +639 rota   +630 hata   +9  rota  1107 mm
  +16521 ms T        D/C/E/F  97  98  13  99  komut  442/ 857  yon   +638 rota   +630 hata   +8  rota  1110 mm
  +16533 ms T        D/C/E/F  97  98  97  99  komut  370/ 930  yon   +636 rota   +630 hata   +6  rota  1117 mm
  +16544 ms T        D/C/E/F  97  98  99  99  komut  370/ 930  yon   +634 rota   +630 hata   +4  rota  1122 mm
  +16554 ms T        D/C/E/F  97  98  99  99  komut  370/ 930  yon   +632 rota   +630 hata   +2  rota  1127 mm
  +16564 ms T        D/C/E/F  97  98  99  99  komut  370/ 930  yon   +630 rota   +630 hata   +1  rota  1131 mm
  +16576 ms T        D/C/E/F  98   7  99  99  komut  370/ 930  yon   +628 rota   +630 hata   -2  rota  1140 mm
  +16590 ms T        D/C/E/F  98   0  99  99  komut  370/ 930  yon   +627 rota   +630 hata   -3  rota  1145 mm
  +16602 ms T        D/C/E/F  98  14  99  99  komut  416/ 883  yon   +626 rota   +630 hata   -4  rota  1152 mm
  +16612 ms T        D/C/E/F  98  61  99  99  komut  521/ 778  yon   +625 rota   +630 hata   -5  rota  1158 mm
  +16625 ms T        D/C/E/F  98  97  99  99  komut  647/ 652  yon   +625 rota   +630 hata   -5  rota  1163 mm
  +16638 ms T        D/C/E/F  98  99  99  99  komut  689/ 610  yon   +625 rota   +630 hata   -5  rota  1168 mm
  +16651 ms T        D/C/E/F  98  99  99  99  komut  722/ 577  yon   +625 rota   +630 hata   -5  rota  1176 mm
  +16663 ms T        D/C/E/F  98  99  99  99  komut  757/ 542  yon   +626 rota   +630 hata   -4  rota  1180 mm
  +16675 ms T        D/C/E/F  98  99  99  99  komut  770/ 529  yon   +626 rota   +630 hata   -4  rota  1185 mm
  +16686 ms T        D/C/E/F  98  99  99  99  komut  776/ 523  yon   +627 rota   +630 hata   -3  rota  1192 mm
  +16696 ms T        D/C/E/F  98  96  99  99  komut  793/ 506  yon   +628 rota   +630 hata   -3  rota  1194 mm
  +16708 ms T        D/C/E/F  98  41  99  99  komut  692/ 607  yon   +628 rota   +630 hata   -1  rota  1203 mm
  +16720 ms T        D/C/E/F  98  15  99  99  komut  644/ 655  yon   +629 rota   +630 hata   -1  rota  1211 mm
  +16733 ms T        D/C/E/F  98   3  99  99  komut  599/ 700  yon   +630 rota   +630 hata   -0  rota  1217 mm
  +16743 ms T        D/C/E/F  98   2  99  99  komut  576/ 723  yon   +630 rota   +630 hata   +0  rota  1222 mm
  +16755 ms T        D/C/E/F  98   2  99  99  komut  526/ 773  yon   +631 rota   +630 hata   +1  rota  1228 mm
  +16765 ms T        D/C/E/F  98   0  99  99  komut  486/ 813  yon   +631 rota   +630 hata   +1  rota  1233 mm
  +16777 ms T        D/C/E/F  98   1  99  99  komut  500/ 799  yon   +631 rota   +630 hata   +1  rota  1240 mm
  +16790 ms T        D/C/E/F  98   2  99  99  komut  485/ 814  yon   +630 rota   +630 hata   +1  rota  1245 mm
  +16804 ms T        D/C/E/F  98   7  99  99  komut  529/ 770  yon   +630 rota   +630 hata   +0  rota  1254 mm
  +16817 ms T        D/C/E/F  98  26  99  99  komut  566/ 733  yon   +630 rota   +630 hata   +1  rota  1262 mm
  +16829 ms T        D/C/E/F  98  29  99  99  komut  593/ 706  yon   +631 rota   +630 hata   +1  rota  1266 mm
  +16840 ms T        D/C/E/F  98  24  99  99  komut  620/ 679  yon   +631 rota   +630 hata   +1  rota  1273 mm
  +16853 ms T        D/C/E/F  98  15  99  99  komut  628/ 671  yon   +631 rota   +630 hata   +2  rota  1281 mm
  +16865 ms T        D/C/E/F  98   2  99  99  komut  618/ 681  yon   +632 rota   +630 hata   +2  rota  1288 mm
  +16875 ms T        D/C/E/F  98   0  99  99  komut  635/ 664  yon   +633 rota   +630 hata   +3  rota  1294 mm
  +16887 ms T        D/C/E/F  98   0  99  99  komut  653/ 646  yon   +633 rota   +630 hata   +4  rota  1300 mm
  +16900 ms T        D/C/E/F  98   0  99  99  komut  636/ 663  yon   +634 rota   +629 hata   +5  rota  1307 mm
  +16913 ms T        D/C/E/F  97   1  98  99  komut  642/ 657  yon   +635 rota   +630 hata   +6  rota  1315 mm
  +16925 ms T        D/C/E/F  98  13  98  99  komut  651/ 648  yon   +636 rota   +630 hata   +6  rota  1323 mm
  +16936 ms T        D/C/E/F  98  48  98  99  komut  704/ 595  yon   +636 rota   +630 hata   +6  rota  1328 mm
  +16949 ms T        D/C/E/F  98  82  98  99  komut  736/ 563  yon   +637 rota   +631 hata   +6  rota  1337 mm
  +16962 ms T        D/C/E/F  97  99  98  99  komut  730/ 569  yon   +638 rota   +634 hata   +4  rota  1346 mm
  +16974 ms T        D/C/E/F  97  98  98  99  komut  706/ 593  yon   +638 rota   +636 hata   +2  rota  1351 mm
  +16986 ms T        D/C/E/F  97  98  98  99  komut  678/ 621  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +16996 ms T        D/C/E/F  97  98  99  99  komut  657/ 642  yon   +639 rota   +636 hata   +2  rota  1352 mm
  +17009 ms T        D/C/E/F  97  98  99  99  komut  644/ 655  yon   +639 rota   +636 hata   +2  rota  1352 mm
  +17021 ms T        D/C/E/F  97  98  99  99  komut  630/ 669  yon   +639 rota   +636 hata   +2  rota  1352 mm
  +17031 ms T        D/C/E/F  97  98  99  99  komut  620/ 679  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +17044 ms T        D/C/E/F  97  98  99  99  komut  619/ 680  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +17057 ms T        D/C/E/F  97  98  99  99  komut  615/ 684  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +17069 ms T        D/C/E/F  97  98  99  99  komut  618/ 681  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +17080 ms T        D/C/E/F  97  98  99  99  komut  628/ 671  yon   +638 rota   +636 hata   +1  rota  1352 mm
  +17092 ms T        D/C/E/F  98  98  99  99  komut  645/ 654  yon   +638 rota   +636 hata   +1  rota  1352 mm
  +17105 ms T        D/C/E/F  98  98  99  99  komut  653/ 646  yon   +638 rota   +636 hata   +1  rota  1352 mm
  +17118 ms T        D/C/E/F  98  98  99  99  komut  674/ 625  yon   +638 rota   +636 hata   +1  rota  1352 mm
  +17131 ms T        D/C/E/F  98  99  99  99  komut  673/ 626  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +17144 ms T        D/C/E/F  98  98  99  99  komut  675/ 624  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +17156 ms T        D/C/E/F  98  98  99  99  komut  680/ 619  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +17169 ms T        D/C/E/F  98  35  99  99  komut  592/ 707  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +17178 ms SOL_BAS  D/C/E/F   7  35  99  99  komut  190/ 792  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +17189 ms SOL      D/C/E/F   0   2  99  99  komut  190/ 792  yon   +639 rota   +636 hata   +2  rota  1352 mm
  +17201 ms SOL      D/C/E/F  12  98  99  99  komut  190/ 792  yon   +639 rota   +636 hata   +2  rota  1352 mm
  +17211 ms SOL      D/C/E/F  99  98  99  99  komut  190/ 792  yon   +639 rota   +639 hata   -0  rota  1357 mm
  +17221 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +639 rota   +641 hata   -2  rota  1360 mm
  +17232 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +639 rota   +641 hata   -2  rota  1360 mm
  +17250 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +639 rota   +641 hata   -2  rota  1360 mm
  +17261 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +640 rota   +641 hata   -1  rota  1360 mm
  +17271 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +641 rota   +641 hata   +0  rota  1360 mm
  +17282 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +642 rota   +641 hata   +1  rota  1360 mm
  +17292 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +644 rota   +645 hata   -1  rota  1365 mm
  +17303 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +646 rota   +648 hata   -2  rota  1368 mm
  +17313 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +648 rota   +648 hata   -0  rota  1368 mm
  +17326 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +651 rota   +652 hata   -1  rota  1373 mm
  +17336 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +653 rota   +656 hata   -3  rota  1377 mm
  +17347 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +656 rota   +660 hata   -4  rota  1382 mm
  +17358 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +659 rota   +664 hata   -5  rota  1387 mm
  +17371 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +663 rota   +668 hata   -6  rota  1393 mm
  +17382 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +666 rota   +671 hata   -5  rota  1397 mm
  +17393 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +669 rota   +673 hata   -3  rota  1420 mm
  +17405 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +673 rota   +675 hata   -1  rota  1470 mm
  +17416 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +676 rota   +675 hata   +1  rota  1513 mm
  +17428 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +680 rota   +677 hata   +3  rota  1557 mm
  +17440 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +683 rota   +678 hata   +5  rota  1574 mm
  +17452 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +687 rota   +682 hata   +6  rota  1577 mm
  +17464 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +691 rota   +686 hata   +5  rota  1582 mm
  +17475 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon   +694 rota   +691 hata   +2  rota  1588 mm
  +17486 ms SOL      D/C/E/F   2  99  99  99  komut  190/ 792  yon   +697 rota   +697 hata   -0  rota  1592 mm
  +17497 ms SOL      D/C/E/F   0  99  99  99  komut  190/ 792  yon   +700 rota   +697 hata   +3  rota  1592 mm
  +17507 ms SOL      D/C/E/F  26  99  99  99  komut  190/ 792  yon   +702 rota   +697 hata   +5  rota  1592 mm
  +17517 ms SOL      D/C/E/F  99  99  98  99  komut  190/ 792  yon   +705 rota   +703 hata   +2  rota  1596 mm
  +17529 ms SOL      D/C/E/F  98  99  98  99  komut  190/ 792  yon   +708 rota   +709 hata   -1  rota  1599 mm
  +17541 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +711 rota   +710 hata   +1  rota  1600 mm
  +17546 ms SOL      D/C/E/F  98   3  99  99  komut  190/ 792  yon   +712 rota   +710 hata   +2  rota  1600 mm
  +17558 ms SOL_BIT  D/C/E/F  98   1  99  99  komut  729/-220  yon   +716 rota   +713 hata   +3  rota  1601 mm
  +17569 ms T        D/C/E/F  98  68  99  99  komut  729/-220  yon   +718 rota   +720 hata   -2  rota  1605 mm
  +17580 ms T        D/C/E/F  98  99  98  99  komut  729/-220  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +17590 ms T        D/C/E/F  98  98  83  98  komut  729/-220  yon   +724 rota   +725 hata   -1  rota  1608 mm
  +17600 ms T        D/C/E/F  98  98   0  98  komut  729/-220  yon   +726 rota   +725 hata   +1  rota  1608 mm
  +17610 ms T        D/C/E/F  97  98   1  98  komut  852/ 291  yon   +728 rota   +726 hata   +2  rota  1608 mm
  +17623 ms T        D/C/E/F  97  98  67  98  komut  853/ 350  yon   +730 rota   +725 hata   +4  rota  1608 mm
  +17635 ms T        D/C/E/F  97  98  98  98  komut  660/ 603  yon   +731 rota   +725 hata   +6  rota  1608 mm
  +17647 ms T        D/C/E/F  98  98  98  98  komut  606/ 693  yon   +731 rota   +726 hata   +6  rota  1608 mm
  +17658 ms T        D/C/E/F  98  98  98  98  komut  500/ 799  yon   +731 rota   +725 hata   +5  rota  1608 mm
  +17670 ms T        D/C/E/F  97  97  98  98  komut  421/ 878  yon   +729 rota   +725 hata   +4  rota  1608 mm
  +17683 ms T        D/C/E/F  97  97  88  98  komut  416/ 883  yon   +728 rota   +726 hata   +2  rota  1608 mm
  +17696 ms T        D/C/E/F  97  97   1  98  komut  516/ 783  yon   +726 rota   +725 hata   +1  rota  1608 mm
  +17709 ms T        D/C/E/F  97  98   0  98  komut  552/ 747  yon   +724 rota   +725 hata   -1  rota  1608 mm
  +17719 ms T        D/C/E/F  97  98   1  98  komut  557/ 742  yon   +723 rota   +725 hata   -2  rota  1608 mm
  +17731 ms T        D/C/E/F  97  98  30  98  komut  546/ 753  yon   +722 rota   +725 hata   -3  rota  1608 mm
  +17743 ms T        D/C/E/F  97  98  98  98  komut  518/ 781  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +17757 ms T        D/C/E/F  97  98  98  98  komut  571/ 728  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17767 ms T        D/C/E/F  97  98  98  98  komut  627/ 672  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17779 ms T        D/C/E/F  97  98  98  98  komut  657/ 642  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17791 ms T        D/C/E/F  97  98  98  98  komut  701/ 598  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17804 ms T        D/C/E/F  97  98  98  98  komut  704/ 595  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17816 ms T        D/C/E/F  97  98  98  98  komut  715/ 584  yon   +721 rota   +725 hata   -5  rota  1608 mm
  +17829 ms T        D/C/E/F  97  98  98  98  komut  706/ 593  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +17842 ms T        D/C/E/F  97  98  98  98  komut  689/ 610  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +17854 ms T        D/C/E/F  97  98  98  98  komut  665/ 634  yon   +722 rota   +725 hata   -4  rota  1608 mm
  +17864 ms T        D/C/E/F  97  98  98  98  komut  647/ 652  yon   +722 rota   +725 hata   -4  rota  1608 mm
  +17876 ms T        D/C/E/F  97  98  98  98  komut  625/ 674  yon   +722 rota   +725 hata   -4  rota  1608 mm
  +17889 ms T        D/C/E/F  97  98  98  98  komut  608/ 691  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +17902 ms T        D/C/E/F  97  98  98  98  komut  605/ 694  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +17915 ms T        D/C/E/F  97  98  98  98  komut  599/ 700  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +17925 ms T        D/C/E/F  97  98  98  98  komut  603/ 696  yon   +721 rota   +725 hata   -5  rota  1608 mm
  +17937 ms T        D/C/E/F  97  98  98  98  komut  622/ 677  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17950 ms T        D/C/E/F  97  99  98  98  komut  624/ 675  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17960 ms T        D/C/E/F  97  94  98  98  komut  653/ 646  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17973 ms T        D/C/E/F  97  81  98  98  komut  636/ 663  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17985 ms T        D/C/E/F  98  72  98  98  komut  636/ 663  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +17997 ms T        D/C/E/F  98  74  99  98  komut  668/ 631  yon   +721 rota   +725 hata   -5  rota  1608 mm
  +18010 ms T        D/C/E/F  98  74  98  98  komut  666/ 633  yon   +721 rota   +725 hata   -5  rota  1608 mm
  +18022 ms T        D/C/E/F  98  78  98  98  komut  667/ 632  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +18032 ms T        D/C/E/F  98  79  98  98  komut  671/ 628  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +18044 ms T        D/C/E/F  98  85  98  98  komut  660/ 639  yon   +722 rota   +725 hata   -4  rota  1608 mm
  +18056 ms T        D/C/E/F  98  84  99  99  komut  651/ 648  yon   +722 rota   +725 hata   -4  rota  1608 mm
  +18070 ms T        D/C/E/F  98  81  99  99  komut  639/ 660  yon   +722 rota   +725 hata   -3  rota  1608 mm
  +18083 ms SAG_BAS  D/C/E/F  98  61  16   4  komut  792/ 190  yon   +722 rota   +725 hata   -3  rota  1608 mm
  +18093 ms SAG      D/C/E/F  98  96  28   3  komut  792/ 190  yon   +722 rota   +725 hata   -3  rota  1608 mm
  +18105 ms SAG      D/C/E/F  97  99  99  72  komut  792/ 190  yon   +722 rota   +725 hata   -3  rota  1608 mm
  +18115 ms SAG      D/C/E/F  98  99  98  99  komut  792/ 190  yon   +722 rota   +725 hata   -4  rota  1608 mm
  +18127 ms SAG      D/C/E/F  98  99  99  99  komut  792/ 190  yon   +722 rota   +725 hata   -4  rota  1608 mm
  +18137 ms SAG      D/C/E/F  98  99  98  99  komut  792/ 190  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +18147 ms SAG      D/C/E/F  97  98  98  98  komut  792/ 190  yon   +721 rota   +725 hata   -4  rota  1608 mm
  +18159 ms SAG      D/C/E/F  97  98  98  98  komut  792/ 190  yon   +721 rota   +726 hata   -5  rota  1608 mm
  +18169 ms SAG      D/C/E/F  97  98  98  98  komut  792/ 190  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +18180 ms SAG      D/C/E/F  97  99  98  98  komut  792/ 190  yon   +719 rota   +726 hata   -6  rota  1608 mm
  +18190 ms SAG      D/C/E/F  98  99  98  98  komut  792/ 190  yon   +718 rota   +726 hata   -8  rota  1608 mm
  +18208 ms SAG      D/C/E/F  98  99  98  98  komut  792/ 190  yon   +717 rota   +726 hata   -8  rota  1608 mm
  +18220 ms SAG      D/C/E/F  98  99  99  98  komut  792/ 190  yon   +713 rota   +726 hata  -12  rota  1608 mm
  +18232 ms SAG      D/C/E/F  98  99  99  99  komut  792/ 190  yon   +710 rota   +726 hata  -15  rota  1608 mm
  +18243 ms SAG      D/C/E/F  98  99  99  99  komut  792/ 190  yon   +708 rota   +725 hata  -18  rota  1608 mm
  +18255 ms SAG      D/C/E/F  97  99  99  99  komut  792/ 190  yon   +705 rota   +725 hata  -21  rota  1608 mm
  +18266 ms SAG      D/C/E/F  97  99  99  99  komut  792/ 190  yon   +702 rota   +725 hata  -24  rota  1608 mm
  +18277 ms SAG      D/C/E/F  97  99  99  99  komut  792/ 190  yon   +698 rota   +721 hata  -23  rota  1565 mm
  +18288 ms SAG      D/C/E/F  97  99  99  99  komut  792/ 190  yon   +695  (ROTADAN KOPUK)
  +18300 ms SAG      D/C/E/F  97  99  99  99  komut  792/ 190  yon   +692  (ROTADAN KOPUK)
  +18310 ms SAG      D/C/E/F  97  99  99  99  komut  792/ 190  yon   +689  (ROTADAN KOPUK)
  +18320 ms SAG      D/C/E/F  97  98  99  99  komut  792/ 190  yon   +686  (ROTADAN KOPUK)
  +18330 ms SAG      D/C/E/F  97  98  99  99  komut  792/ 190  yon   +683  (ROTADAN KOPUK)
  +18340 ms SAG      D/C/E/F  97  98  99  99  komut  792/ 190  yon   +680  (ROTADAN KOPUK)
  +18352 ms SAG      D/C/E/F  97  98  99  99  komut  792/ 190  yon   +676  (ROTADAN KOPUK)
  +18364 ms SAG      D/C/E/F  97  98  98  98  komut  792/ 190  yon   +673  (ROTADAN KOPUK)
  +18374 ms SAG      D/C/E/F  97  98  98  98  komut  792/ 190  yon   +670  (ROTADAN KOPUK)
  +18385 ms SAG      D/C/E/F  97  98  98  98  komut  792/ 190  yon   +667  (ROTADAN KOPUK)
  +18397 ms SAG      D/C/E/F  98  98  98  73  komut  792/ 190  yon   +663  (ROTADAN KOPUK)
  +18408 ms SAG      D/C/E/F  98  98  98   4  komut  792/ 190  yon   +661  (ROTADAN KOPUK)
  +18420 ms SAG      D/C/E/F  98  98  98  58  komut  792/ 190  yon   +657  (ROTADAN KOPUK)
  +18431 ms SAG      D/C/E/F  98  98  99  99  komut  792/ 190  yon   +655  (ROTADAN KOPUK)
  +18441 ms SAG      D/C/E/F  98  98  99  99  komut  792/ 190  yon   +652  (ROTADAN KOPUK)
  +18453 ms SAG      D/C/E/F  98  98  98  99  komut  792/ 190  yon   +649 rota   +655 hata   -6  rota   992 mm
  +18459 ms SAG      D/C/E/F  98  98   5  99  komut  792/ 190  yon   +648 rota   +653 hata   -5  rota   994 mm
  +18471 ms SAG_BIT  D/C/E/F  98  98   4  99  komut -220/ 729  yon   +645 rota   +648 hata   -3  rota   997 mm
  +18484 ms T        D/C/E/F  98  98  99  99  komut -220/ 729  yon   +641 rota   +642 hata   -0  rota  1002 mm
  +18494 ms T        D/C/E/F  98  98  99  99  komut -220/ 729  yon   +639 rota   +638 hata   +1  rota  1006 mm
  +18506 ms T        D/C/E/F  98  18  99  99  komut -220/ 729  yon   +636 rota   +635 hata   +1  rota  1011 mm
  +18516 ms T        D/C/E/F  98   4  99  99  komut -220/ 729  yon   +634 rota   +633 hata   +1  rota  1014 mm
  +18530 ms T        D/C/E/F  98  30  99  99  komut  291/ 852  yon   +632 rota   +631 hata   +0  rota  1017 mm
  +18543 ms T        D/C/E/F  98  99  99  99  komut  510/ 693  yon   +630 rota   +631 hata   -0  rota  1021 mm
  +18556 ms T        D/C/E/F  98  99  99  99  komut  671/ 592  yon   +630 rota   +630 hata   -0  rota  1025 mm
  +18569 ms T        D/C/E/F  98  99  99  99  komut  826/ 473  yon   +630 rota   +630 hata   +0  rota  1029 mm
  +18583 ms T        D/C/E/F  98  98  99  99  komut  872/ 427  yon   +632 rota   +630 hata   +2  rota  1035 mm
  +18596 ms T        D/C/E/F  98  26  99  99  komut  806/ 493  yon   +633 rota   +630 hata   +3  rota  1040 mm
  +18609 ms T        D/C/E/F  98   5  99  99  komut  754/ 545  yon   +635 rota   +631 hata   +4  rota  1044 mm
  +18621 ms T        D/C/E/F  98   4  99  99  komut  756/ 543  yon   +636 rota   +630 hata   +6  rota  1050 mm
  +18634 ms T        D/C/E/F  98  45  98  99  komut  775/ 524  yon   +638 rota   +630 hata   +8  rota  1057 mm
  +18644 ms T        D/C/E/F  98  96  98  99  komut  814/ 485  yon   +639 rota   +630 hata   +9  rota  1062 mm
  +18657 ms T        D/C/E/F  98  99  98  99  komut  769/ 530  yon   +640 rota   +630 hata   +9  rota  1068 mm
  +18669 ms T        D/C/E/F  97  99  98  99  komut  682/ 617  yon   +640 rota   +630 hata  +10  rota  1073 mm
  +18682 ms T        D/C/E/F  98  99  86  98  komut  650/ 649  yon   +640 rota   +630 hata  +10  rota  1079 mm
  +18687 ms SAG_BAS  D/C/E/F  98  99  86  34  komut  792/ 283  yon   +640 rota   +630 hata  +10  rota  1081 mm
  +18699 ms SAG_BIT  D/C/E/F   2  29   0   0  komut  584/ 584  yon   +640 rota   +630 hata  +10  rota  1087 mm
  +18709 ms K        D/C/E/F   0   0   0   0  komut  584/ 584  yon   +640 rota   +630 hata  +10  rota  1090 mm
  +18721 ms T        D/C/E/F   9  42  44  86  komut  607/ 692  yon   +639 rota   +630 hata   +9  rota  1096 mm
  +18735 ms T        D/C/E/F  98  99  99  99  komut  555/ 744  yon   +639 rota   +630 hata   +8  rota  1101 mm
  +18748 ms T        D/C/E/F  97  98  99  99  komut  569/ 730  yon   +638 rota   +630 hata   +8  rota  1107 mm
  +18761 ms T        D/C/E/F  97  91  99  99  komut  557/ 742  yon   +637 rota   +630 hata   +7  rota  1113 mm
  +18771 ms T        D/C/E/F  97  72  99  99  komut  550/ 749  yon   +637 rota   +630 hata   +7  rota  1118 mm
  +18783 ms T        D/C/E/F  97  56  99  99  komut  543/ 756  yon   +637 rota   +630 hata   +6  rota  1124 mm
  +18793 ms T        D/C/E/F  97  45  99  99  komut  546/ 753  yon   +637 rota   +630 hata   +6  rota  1130 mm
  +18806 ms T        D/C/E/F  97  39  99  99  komut  572/ 727  yon   +636 rota   +630 hata   +6  rota  1137 mm
  +18819 ms T        D/C/E/F  98  41  99  99  komut  608/ 691  yon   +637 rota   +630 hata   +6  rota  1143 mm
  +18832 ms T        D/C/E/F  98  52  99  99  komut  649/ 650  yon   +637 rota   +630 hata   +7  rota  1150 mm
  +18845 ms T        D/C/E/F  98  70  98  99  komut  703/ 596  yon   +637 rota   +630 hata   +7  rota  1158 mm
  +18859 ms T        D/C/E/F  98  99  98  99  komut  761/ 538  yon   +638 rota   +630 hata   +8  rota  1166 mm
  +18871 ms T        D/C/E/F  98  99  98  99  komut  743/ 556  yon   +639 rota   +630 hata   +8  rota  1172 mm
  +18881 ms T        D/C/E/F  98  99  98  99  komut  746/ 553  yon   +639 rota   +630 hata   +9  rota  1178 mm
  +18893 ms T        D/C/E/F  98  98  98  99  komut  730/ 569  yon   +640 rota   +630 hata   +9  rota  1186 mm
  +18903 ms T        D/C/E/F  98  98  98  99  komut  706/ 593  yon   +640 rota   +630 hata  +10  rota  1192 mm
  +18916 ms T        D/C/E/F  98  98  99  99  komut  694/ 605  yon   +640 rota   +630 hata  +10  rota  1199 mm
  +18929 ms T        D/C/E/F  98  98  99  99  komut  659/ 640  yon   +640 rota   +630 hata  +10  rota  1207 mm
  +18942 ms T        D/C/E/F  98  98  99  99  komut  623/ 676  yon   +640 rota   +630 hata  +10  rota  1213 mm
  +18956 ms T        D/C/E/F  97  98  99  99  komut  621/ 678  yon   +640 rota   +630 hata  +10  rota  1222 mm
  +18966 ms T        D/C/E/F  98  98  99  99  komut  593/ 706  yon   +640 rota   +630 hata  +10  rota  1228 mm
  +18979 ms T        D/C/E/F  98  98  99  99  komut  589/ 710  yon   +640 rota   +630 hata   +9  rota  1235 mm
  +18992 ms T        D/C/E/F  97  98  99  99  komut  594/ 705  yon   +639 rota   +630 hata   +9  rota  1242 mm
  +19005 ms T        D/C/E/F  97  98  99  99  komut  590/ 709  yon   +639 rota   +630 hata   +9  rota  1250 mm
  +19015 ms T        D/C/E/F  97  98  99  99  komut  602/ 697  yon   +639 rota   +630 hata   +8  rota  1257 mm
  +19025 ms T        D/C/E/F  98  99  99  99  komut  620/ 679  yon   +639 rota   +630 hata   +8  rota  1262 mm
  +19038 ms T        D/C/E/F  98  99  99  99  komut  619/ 680  yon   +638 rota   +630 hata   +8  rota  1271 mm
  +19051 ms T        D/C/E/F  98  98  99  99  komut  651/ 648  yon   +638 rota   +630 hata   +8  rota  1277 mm
  +19064 ms T        D/C/E/F  98  99  99  99  komut  677/ 622  yon   +638 rota   +630 hata   +8  rota  1285 mm
  +19074 ms T        D/C/E/F  98  99  99  99  komut  672/ 627  yon   +639 rota   +630 hata   +9  rota  1290 mm
  +19087 ms T        D/C/E/F  98  99  99  99  komut  692/ 607  yon   +639 rota   +630 hata   +9  rota  1297 mm
  +19100 ms T        D/C/E/F  98  99  99  99  komut  695/ 604  yon   +639 rota   +630 hata   +9  rota  1307 mm
  +19112 ms T        D/C/E/F  98  99  99  99  komut  681/ 618  yon   +639 rota   +630 hata  +10  rota  1312 mm
  +19139 ms T        D/C/E/F  98  98  63  99  komut  734/ 565  yon   +640 rota   +630 hata  +10  rota  1321 mm
  +19152 ms T        D/C/E/F  98  98  50  99  komut  722/ 577  yon   +640 rota   +631 hata   +9  rota  1336 mm
  +19162 ms T        D/C/E/F  98  98  38  99  komut  727/ 572  yon   +640 rota   +633 hata   +7  rota  1342 mm
  +19175 ms T        D/C/E/F  98  98  34  99  komut  712/ 587  yon   +640 rota   +636 hata   +4  rota  1351 mm
  +19185 ms T        D/C/E/F  97  98  32  99  komut  687/ 612  yon   +640 rota   +637 hata   +3  rota  1352 mm
  +19198 ms T        D/C/E/F  98  98  37  99  komut  680/ 619  yon   +639 rota   +637 hata   +3  rota  1352 mm
  +19211 ms T        D/C/E/F  98  98  46  99  komut  658/ 641  yon   +639 rota   +637 hata   +2  rota  1352 mm
  +19225 ms T        D/C/E/F  98  98  57  99  komut  626/ 673  yon   +638 rota   +637 hata   +2  rota  1352 mm
  +19238 ms T        D/C/E/F  97  98  86  99  komut  584/ 715  yon   +638 rota   +637 hata   +1  rota  1352 mm
  +19251 ms T        D/C/E/F  98  98  99  99  komut  579/ 720  yon   +638 rota   +637 hata   +1  rota  1352 mm
  +19264 ms T        D/C/E/F  98  99  99  99  komut  604/ 695  yon   +637 rota   +637 hata   +1  rota  1352 mm
  +19277 ms T        D/C/E/F  98  99  99  99  komut  615/ 684  yon   +637 rota   +637 hata   +0  rota  1352 mm
  +19287 ms T        D/C/E/F  98  99  99  99  komut  617/ 682  yon   +637 rota   +637 hata   +0  rota  1352 mm
  +19300 ms T        D/C/E/F  98  99  99  99  komut  638/ 661  yon   +637 rota   +637 hata   +0  rota  1352 mm
  +19313 ms T        D/C/E/F  98  99  99  99  komut  657/ 642  yon   +637 rota   +637 hata   +0  rota  1352 mm
  +19326 ms T        D/C/E/F  98  99  99  99  komut  672/ 627  yon   +637 rota   +637 hata   +0  rota  1352 mm
  +19331 ms SOL_BAS  D/C/E/F  20   8  99  99  komut  190/ 792  yon   +637 rota   +637 hata   +0  rota  1352 mm
  +19343 ms SOL      D/C/E/F   0   1  99  99  komut  190/ 792  yon   +637 rota   +636 hata   +0  rota  1352 mm
  +19356 ms SOL      D/C/E/F  17  42  99  99  komut  190/ 792  yon   +637 rota   +637 hata   +1  rota  1352 mm
  +19368 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +637 rota   +637 hata   +1  rota  1352 mm
  +19378 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +637 rota   +637 hata   +1  rota  1352 mm
  +19391 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +638 rota   +636 hata   +2  rota  1352 mm
  +19403 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +638 rota   +637 hata   +1  rota  1353 mm
  +19415 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +639 rota   +641 hata   -2  rota  1359 mm
  +19426 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +640 rota   +641 hata   -1  rota  1360 mm
  +19437 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +641 rota   +641 hata   -0  rota  1360 mm
  +19450 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +643 rota   +641 hata   +1  rota  1360 mm
  +19462 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +645 rota   +646 hata   -0  rota  1365 mm
  +19474 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +647 rota   +648 hata   -0  rota  1368 mm
  +19486 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +650 rota   +648 hata   +2  rota  1368 mm
  +19498 ms SOL      D/C/E/F  98  98  99  99  komut  190/ 792  yon   +654 rota   +653 hata   +0  rota  1373 mm
  +19508 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +656 rota   +657 hata   -1  rota  1378 mm
  +19520 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +659 rota   +663 hata   -4  rota  1385 mm
  +19531 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +663 rota   +667 hata   -4  rota  1390 mm
  +19544 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +666 rota   +670 hata   -4  rota  1395 mm
  +19555 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +669 rota   +673 hata   -3  rota  1410 mm
  +19567 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +673 rota   +674 hata   -1  rota  1450 mm
  +19578 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +676 rota   +675 hata   +1  rota  1491 mm
  +19589 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +679 rota   +676 hata   +3  rota  1557 mm
  +19599 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +683 rota   +678 hata   +4  rota  1570 mm
  +19610 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +686 rota   +680 hata   +6  rota  1575 mm
  +19622 ms SOL      D/C/E/F  98  98  98  99  komut  190/ 792  yon   +689 rota   +683 hata   +6  rota  1578 mm
  +19635 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +693 rota   +687 hata   +6  rota  1584 mm
  +19648 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +696 rota   +693 hata   +3  rota  1588 mm
  +19660 ms SOL      D/C/E/F  20  99  99  99  komut  190/ 792  yon   +700 rota   +701 hata   -1  rota  1594 mm
  +19673 ms SOL      D/C/E/F   0  99  99  99  komut  190/ 792  yon   +703 rota   +706 hata   -4  rota  1597 mm
  +19685 ms SOL      D/C/E/F   7  99  99  99  komut  190/ 792  yon   +706 rota   +711 hata   -5  rota  1600 mm
  +19696 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +709 rota   +711 hata   -3  rota  1600 mm
  +19707 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +711 rota   +711 hata   +0  rota  1600 mm
  +19716 ms SOL      D/C/E/F  98  37  99  99  komut  190/ 792  yon   +714 rota   +711 hata   +3  rota  1600 mm
  +19727 ms SOL_BIT  D/C/E/F  98   1  99  99  komut  729/-220  yon   +717 rota   +711 hata   +6  rota  1600 mm
  +19739 ms T        D/C/E/F  98  22  99  99  komut  729/-220  yon   +720 rota   +720 hata   +0  rota  1605 mm
  +19750 ms T        D/C/E/F  98  99  99  99  komut  729/-220  yon   +722 rota   +726 hata   -3  rota  1608 mm
  +19762 ms T        D/C/E/F  98  99  34  99  komut  729/-220  yon   +726 rota   +725 hata   +1  rota  1608 mm
  +19773 ms T        D/C/E/F  98  99   0  99  komut  729/-220  yon   +728 rota   +726 hata   +2  rota  1608 mm
  +19784 ms T        D/C/E/F  98  99   4  99  komut  852/ 291  yon   +730 rota   +727 hata   +3  rota  1608 mm
  +19797 ms T        D/C/E/F  98  99  88  99  komut  788/ 415  yon   +731 rota   +726 hata   +5  rota  1608 mm
  +19811 ms T        D/C/E/F  98  99  99  99  komut  590/ 673  yon   +732 rota   +726 hata   +6  rota  1608 mm
  +19824 ms T        D/C/E/F  98  99  99  99  komut  499/ 800  yon   +732 rota   +726 hata   +6  rota  1608 mm
  +19834 ms T        D/C/E/F  98  98  84  99  komut  428/ 871  yon   +731 rota   +726 hata   +5  rota  1608 mm
  +19847 ms T        D/C/E/F  98  98  18  98  komut  479/ 820  yon   +729 rota   +726 hata   +4  rota  1608 mm
  +19857 ms T        D/C/E/F  98  98   0  98  komut  516/ 783  yon   +728 rota   +726 hata   +2  rota  1608 mm
  +19867 ms T        D/C/E/F  98  98   0  99  komut  503/ 796  yon   +726 rota   +725 hata   +1  rota  1608 mm
  +19880 ms T        D/C/E/F  98  99  12  99  komut  500/ 799  yon   +724 rota   +726 hata   -1  rota  1608 mm
  +19892 ms T        D/C/E/F  98  99  99  99  komut  408/ 891  yon   +723 rota   +725 hata   -2  rota  1608 mm
  +19905 ms T        D/C/E/F  98  99  99  98  komut  476/ 823  yon   +722 rota   +726 hata   -4  rota  1608 mm
  +19918 ms T        D/C/E/F  98  99  99  98  komut  552/ 747  yon   +721 rota   +725 hata   -5  rota  1608 mm
  +19931 ms T        D/C/E/F  98  99  99  99  komut  626/ 673  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +19944 ms T        D/C/E/F  98  99  99  99  komut  675/ 624  yon   +720 rota   +726 hata   -5  rota  1608 mm
  +19954 ms T        D/C/E/F  98  99  99  99  komut  718/ 581  yon   +720 rota   +725 hata   -5  rota  1608 mm
  +19965 ms T        D/C/E/F  98  99  99  99  komut  736/ 563  yon   +721 rota   +726 hata   -5  rota  1608 mm
  +19978 ms T        D/C/E/F  98  99  99  99  komut  744/ 555  yon   +721 rota   +726 hata   -4  rota  1608 mm
  +19991 ms T        D/C/E/F  98  99  99  99  komut  743/ 556  yon   +722 rota   +726 hata   -4  rota  1608 mm
  +20003 ms T        D/C/E/F  98  99  99  99  komut  721/ 578  yon   +723 rota   +726 hata   -3  rota  1608 mm
  +20014 ms T        D/C/E/F  98  99  98  99  komut  688/ 611  yon   +723 rota   +726 hata   -3  rota  1608 mm
  +20027 ms T        D/C/E/F  98  99  98  99  komut  664/ 635  yon   +723 rota   +726 hata   -2  rota  1608 mm
  +20050 ms T        D/C/E/F  89  99  98  98  komut  609/ 690  yon   +723 rota   +726 hata   -2  rota  1608 mm
  +20057 ms SOL_BAS  D/C/E/F   2  14  98  98  komut  190/ 792  yon   +723 rota   +726 hata   -3  rota  1608 mm
  +20067 ms SOL      D/C/E/F   0   6  98  98  komut  190/ 792  yon   +723 rota   +726 hata   -3  rota  1608 mm
  +20079 ms SOL      D/C/E/F  36  27  98  98  komut  190/ 792  yon   +722 rota   +726 hata   -3  rota  1608 mm
  +20091 ms SOL      D/C/E/F  98  99  98  98  komut  190/ 792  yon   +722 rota   +726 hata   -4  rota  1608 mm
  +20104 ms SOL      D/C/E/F  97  98  98  98  komut  190/ 792  yon   +721 rota   +726 hata   -4  rota  1608 mm
  +20117 ms SOL      D/C/E/F  97  98  98  98  komut  190/ 792  yon   +721 rota   +726 hata   -4  rota  1608 mm
  +20129 ms SOL      D/C/E/F  97  99  98  98  komut  190/ 792  yon   +721 rota   +726 hata   -4  rota  1608 mm
  +20141 ms SOL      D/C/E/F  98  99  99  98  komut  190/ 792  yon   +722 rota   +726 hata   -4  rota  1608 mm
  +20155 ms SOL      D/C/E/F  98  99  99  98  komut  190/ 792  yon   +723 rota   +725 hata   -2  rota  1608 mm
  +20166 ms SOL      D/C/E/F  98  99  99  98  komut  190/ 792  yon   +724 rota   +725 hata   -1  rota  1608 mm
  +20177 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +726 rota   +726 hata   +0  rota  1608 mm
  +20188 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +728 rota   +726 hata   +2  rota  1608 mm
  +20199 ms SOL      D/C/E/F  98  99  99  99  komut  190/ 792  yon   +730 rota   +725 hata   +5  rota  1608 mm
  +20211 ms SOL      D/C/E/F  98  99  99  98  komut  190/ 792  yon   +733 rota   +731 hata   +2  rota  1611 mm
  +20223 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +737 rota   +739 hata   -3  rota  1616 mm
  +20235 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +740 rota   +739 hata   +0  rota  1616 mm
  +20246 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +743 rota   +740 hata   +3  rota  1616 mm
  +20259 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +747 rota   +745 hata   +2  rota  1620 mm
  +20271 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +750 rota   +751 hata   -1  rota  1624 mm
  +20284 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +754 rota   +756 hata   -2  rota  1629 mm
  +20296 ms SOL      D/C/E/F  97  98  97  97  komut  190/ 792  yon   +758 rota   +760 hata   -2  rota  1668 mm
  +20307 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +761 rota   +763 hata   -2  rota  1776 mm
  +20317 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon   +764 rota   +766 hata   -1  rota  1957 mm
  +20329 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +768 rota   +767 hata   +1  rota  2179 mm
  +20339 ms SOL      D/C/E/F  98  98  97  98  komut  190/ 792  yon   +771 rota   +769 hata   +1  rota  2220 mm
  +20349 ms SOL      D/C/E/F  97  98  97  98  komut  190/ 792  yon   +773 rota   +771 hata   +2  rota  2224 mm
  +20360 ms SOL      D/C/E/F  97  98  97  97  komut  190/ 792  yon   +776 rota   +774 hata   +3  rota  2234 mm
  +20372 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +780 rota   +778 hata   +2  rota  2242 mm
  +20383 ms SOL      D/C/E/F  98  98  98  98  komut  190/ 792  yon   +783 rota   +781 hata   +2  rota  2248 mm
  +20394 ms SOL      D/C/E/F  98  98  98  97  komut  190/ 792  yon   +785 rota   +784 hata   +2  rota  2254 mm
  +20404 ms SOL      D/C/E/F  98  98  97  97  komut  190/ 792  yon   +788 rota   +787 hata   +1  rota  2258 mm
  +20417 ms SOL      D/C/E/F  98  97  97  97  komut  190/ 792  yon   +791 rota   +791 hata   -0  rota  2266 mm
  +20428 ms SOL      D/C/E/F   0  98  98  98  komut  190/ 792  yon   +794 rota   +795 hata   -1  rota  2273 mm
  +20439 ms SOL      D/C/E/F  23  98  98  98  komut  190/ 792  yon   +797 rota   +798 hata   -1  rota  2278 mm
  +20450 ms SOL      D/C/E/F  99  98  97  98  komut  190/ 792  yon   +799 rota   +800 hata   -0  rota  2282 mm
  +20462 ms SOL      D/C/E/F  98  97  97  98  komut  190/ 792  yon   +803 rota   +802 hata   +0  rota  2286 mm
  +20475 ms SOL      D/C/E/F  98  66  97  98  komut  190/ 792  yon   +806 rota   +805 hata   +1  rota  2292 mm
  +20481 ms SOL      D/C/E/F  98   1  97  98  komut  190/ 792  yon   +807 rota   +806 hata   +1  rota  2294 mm
  +20492 ms SOL_BIT  D/C/E/F  98  13  97  97  komut  729/-220  yon   +811 rota   +809 hata   +2  rota  2298 mm
  +20503 ms T        D/C/E/F  97  99  97  97  komut  729/-220  yon   +813 rota   +811 hata   +3  rota  2302 mm
  +20516 ms T        D/C/E/F  97  97  73  97  komut  729/-220  yon   +817 rota   +814 hata   +3  rota  2306 mm
  +20527 ms T        D/C/E/F  97  97   0  97  komut  729/-220  yon   +820 rota   +817 hata   +3  rota  2312 mm
  +20539 ms T        D/C/E/F  98  98  11  98  komut  729/-220  yon   +823 rota   +818 hata   +5  rota  2312 mm
  +20550 ms T        D/C/E/F  98  98  99  98  komut  852/ 291  yon   +825 rota   +817 hata   +7  rota  2312 mm
  +20560 ms T        D/C/E/F  97  97  97  98  komut  788/ 415  yon   +826 rota   +817 hata   +9  rota  2312 mm
  +20573 ms T        D/C/E/F  97  97  97  98  komut  722/ 541  yon   +827 rota   +817 hata  +10  rota  2312 mm
  +20586 ms T        D/C/E/F  98  97  97  98  komut  599/ 700  yon   +827 rota   +817 hata  +11  rota  2312 mm
  +20596 ms T        D/C/E/F  98  97  97  98  komut  485/ 814  yon   +827 rota   +817 hata  +10  rota  2312 mm
  +20606 ms T        D/C/E/F  98  97  97  98  komut  432/ 867  yon   +826 rota   +817 hata   +9  rota  2312 mm
  +20619 ms T        D/C/E/F  98  97  97  97  komut  439/ 860  yon   +825 rota   +817 hata   +8  rota  2312 mm
  +20632 ms T        D/C/E/F  98  97  97  97  komut  396/ 903  yon   +823 rota   +817 hata   +6  rota  2312 mm
  +20645 ms T        D/C/E/F  98  97  98  97  komut  421/ 878  yon   +822 rota   +817 hata   +5  rota  2312 mm
  +20658 ms T        D/C/E/F  98  97  48  97  komut  548/ 751  yon   +820 rota   +817 hata   +4  rota  2312 mm
  +20671 ms T        D/C/E/F  98  97   1  97  komut  667/ 632  yon   +819 rota   +817 hata   +2  rota  2312 mm
  +20681 ms T        D/C/E/F  98  97   0  97  komut  710/ 589  yon   +819 rota   +817 hata   +2  rota  2312 mm
  +20694 ms T        D/C/E/F  97  97   0  97  komut  762/ 537  yon   +818 rota   +817 hata   +1  rota  2312 mm
  +20704 ms T        D/C/E/F  97  97   0  97  komut  780/ 519  yon   +818 rota   +817 hata   +1  rota  2312 mm
  +20714 ms T        D/C/E/F  97  97   1  97  komut  800/ 499  yon   +818 rota   +817 hata   +1  rota  2312 mm
  +20727 ms T        D/C/E/F  97  97   1  97  komut  797/ 502  yon   +818 rota   +817 hata   +1  rota  2312 mm
  +20740 ms T        D/C/E/F  97  97   1  97  komut  784/ 515  yon   +818 rota   +817 hata   +1  rota  2312 mm
  +20753 ms T        D/C/E/F  97  97   1  97  komut  774/ 525  yon   +818 rota   +817 hata   +1  rota  2312 mm
  +20766 ms T        D/C/E/F  97  97   0  97  komut  730/ 569  yon   +818 rota   +817 hata   +1  rota  2312 mm
  +20779 ms T        D/C/E/F  97  97   0  97  komut  696/ 603  yon   +818 rota   +817 hata   +1  rota  2312 mm
  +20792 ms T        D/C/E/F  97  97   0  97  komut  675/ 624  yon   +817 rota   +817 hata   +0  rota  2312 mm
  +20805 ms T        D/C/E/F  97  97   0  97  komut  652/ 647  yon   +816 rota   +817 hata   -1  rota  2312 mm
  +20819 ms T        D/C/E/F  98  98  23  97  komut  603/ 696  yon   +815 rota   +817 hata   -1  rota  2312 mm
  +20832 ms T        D/C/E/F  94  18  64  97  komut  425/ 874  yon   +814 rota   +817 hata   -2  rota  2312 mm
  +20838 ms SOL_BAS  D/C/E/F   2  18  64  97  komut  190/ 792  yon   +814 rota   +817 hata   -3  rota  2312 mm
  +20850 ms SOL      D/C/E/F   1   0  98  97  komut  190/ 792  yon   +813 rota   +817 hata   -4  rota  2312 mm
  +20862 ms SOL      D/C/E/F  98  99  97  97  komut  190/ 792  yon   +812 rota   +817 hata   -4  rota  2312 mm
  +20875 ms SOL      D/C/E/F  98  97  97  97  komut  190/ 792  yon   +812 rota   +817 hata   -5  rota  2312 mm
  +20887 ms SOL      D/C/E/F  98  97  97  97  komut  190/ 792  yon   +811 rota   +817 hata   -5  rota  2312 mm
  +20899 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +811 rota   +817 hata   -5  rota  2312 mm
  +20910 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +811 rota   +817 hata   -5  rota  2312 mm
  +20921 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +812 rota   +817 hata   -5  rota  2312 mm
  +20932 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +813 rota   +817 hata   -4  rota  2312 mm
  +20944 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +814 rota   +816 hata   -2  rota  2312 mm
  +20970 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +816 rota   +817 hata   -0  rota  2312 mm
  +20982 ms SOL      D/C/E/F  97  97  97  97  komut  190/ 792  yon   +822 rota   +823 hata   -1  rota  2323 mm
  +20993 ms SOL      D/C/E/F  98  97  97  97  komut  190/ 792  yon   +825 rota   +827 hata   -2  rota  2329 mm
  +21005 ms SOL      D/C/E/F  98  97  97  97  komut  190/ 792  yon   +828 rota   +830 hata   -2  rota  2335 mm
  +21017 ms SOL      D/C/E/F  97  97  96  97  komut  190/ 792  yon   +831 rota   +834 hata   -2  rota  2340 mm
  +21029 ms SOL      D/C/E/F  97  97  96  97  komut  190/ 792  yon   +835 rota   +836 hata   -2  rota  2345 mm
  +21040 ms SOL      D/C/E/F  98  97  96  97  komut  190/ 792  yon   +838 rota   +839 hata   -0  rota  2350 mm
  +21052 ms SOL      D/C/E/F  98  97  96  97  komut  190/ 792  yon   +842 rota   +841 hata   +0  rota  2353 mm
  +21064 ms SOL      D/C/E/F  98  97  97  97  komut  190/ 792  yon   +845 rota   +843 hata   +2  rota  2358 mm
  +21076 ms SOL      D/C/E/F  98  97  97  97  komut  190/ 792  yon   +849 rota   +847 hata   +2  rota  2386 mm
  +21088 ms SOL      D/C/E/F  98  98  97  97  komut  190/ 792  yon   +852 rota   +853 hata   -0  rota  2438 mm
  +21100 ms SOL      D/C/E/F  98  98  98  97  komut  190/ 792  yon   +856 rota   +857 hata   -1  rota  2516 mm
  +21112 ms SOL      D/C/E/F  98  98  98  97  komut  190/ 792  yon   +859 rota   +859 hata   +0  rota  2570 mm
  +21124 ms SOL      D/C/E/F  98  98  98  97  komut  190/ 792  yon   +863 rota   +863 hata   +0  rota  2578 mm
  +21135 ms SOL      D/C/E/F  98  98  98  97  komut  190/ 792  yon   +866 rota   +865 hata   +1  rota  2586 mm
  +21148 ms SOL      D/C/E/F  98  98  98  97  komut  190/ 792  yon   +869 rota   +867 hata   +2  rota  2590 mm
  +21159 ms SOL      D/C/E/F  98  98  98  97  komut  190/ 792  yon   +872 rota   +871 hata   +1  rota  2598 mm
  +21171 ms SOL      D/C/E/F  99  98  98  97  komut  190/ 792  yon   +875 rota   +876 hata   -1  rota  2606 mm
  +21183 ms SOL      D/C/E/F  99  98  98  97  komut  190/ 792  yon   +878 rota   +879 hata   -1  rota  2612 mm
  +21195 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +881 rota   +881 hata   -0  rota  2616 mm
  +21207 ms SOL      D/C/E/F  78  99  98  97  komut  190/ 792  yon   +884 rota   +884 hata   -0  rota  2620 mm
  +21219 ms SOL      D/C/E/F   0  99  98  97  komut  190/ 792  yon   +887 rota   +887 hata   +0  rota  2627 mm
  +21231 ms SOL      D/C/E/F  54  99  98  97  komut  190/ 792  yon   +890 rota   +890 hata   +1  rota  2629 mm
  +21244 ms SOL      D/C/E/F  99  99  98  97  komut  190/ 792  yon   +893 rota   +892 hata   +2  rota  2635 mm
  +21256 ms SOL      D/C/E/F  99  54  98  97  komut  190/ 792  yon   +897 rota   +894 hata   +2  rota  2638 mm
  +21266 ms SOL      D/C/E/F  99   1  98  97  komut  190/ 792  yon   +899 rota   +897 hata   +3  rota  2642 mm
  +21278 ms SOL_BIT  D/C/E/F  99  31  98  97  komut  729/-220  yon   +903 rota   +900 hata   +3  rota  2648 mm
  +21288 ms T        D/C/E/F  99  99  98  97  komut  729/-220  yon   +906 rota   +902 hata   +4  rota  2651 mm
  +21299 ms T        D/C/E/F  99  99  98  98  komut  729/-220  yon   +909 rota   +904 hata   +5  rota  2654 mm
  +21310 ms T        D/C/E/F  99  99   0  98  komut  729/-220  yon   +911 rota   +903 hata   +9  rota  2656 mm
  +21321 ms T        D/C/E/F  99  99   5  98  komut  729/-220  yon   +915 rota   +903 hata  +12  rota  2656 mm
  +21333 ms T        D/C/E/F  99  98  99  98  komut  852/ 291  yon   +917 rota   +905 hata  +12  rota  2656 mm
  +21346 ms T        D/C/E/F  99  98  98  98  komut  821/ 382  yon   +919 rota   +905 hata  +14  rota  2656 mm
  +21359 ms T        D/C/E/F  98  98  98  41  komut  666/ 597  yon   +920 rota   +905 hata  +15  rota  2656 mm
  +21372 ms T        D/C/E/F  98  98  98  24  komut  603/ 696  yon   +920 rota   +905 hata  +15  rota  2656 mm
  +21385 ms T        D/C/E/F  98  98  98  63  komut  548/ 751  yon   +919 rota   +905 hata  +14  rota  2656 mm
  +21398 ms T        D/C/E/F  98  98  98  98  komut  403/ 896  yon   +918 rota   +905 hata  +13  rota  2656 mm
  +21411 ms T        D/C/E/F  98  98  98  98  komut  376/ 923  yon   +916 rota   +905 hata  +11  rota  2656 mm
  +21421 ms T        D/C/E/F  98  98  98  98  komut  381/ 918  yon   +915 rota   +905 hata  +10  rota  2656 mm
  +21434 ms T        D/C/E/F  99  98  98  98  komut  401/ 898  yon   +913 rota   +905 hata   +8  rota  2656 mm
  +21447 ms T        D/C/E/F  99  99  67  98  komut  496/ 803  yon   +911 rota   +904 hata   +7  rota  2656 mm
  +21457 ms T        D/C/E/F  99  99  18  98  komut  631/ 668  yon   +911 rota   +905 hata   +6  rota  2656 mm
  +21470 ms T        D/C/E/F  99  99   0  97  komut  701/ 598  yon   +910 rota   +905 hata   +5  rota  2656 mm
  +21482 ms T        D/C/E/F  99  99   0  97  komut  756/ 543  yon   +909 rota   +904 hata   +5  rota  2656 mm
  +21492 ms T        D/C/E/F  99  99   0  97  komut  773/ 526  yon   +909 rota   +905 hata   +5  rota  2656 mm
  +21502 ms T        D/C/E/F  99  99   0  97  komut  812/ 487  yon   +909 rota   +905 hata   +5  rota  2656 mm
  +21514 ms T        D/C/E/F  99  99   0  97  komut  814/ 485  yon   +909 rota   +905 hata   +5  rota  2656 mm
  +21524 ms T        D/C/E/F  99  99   0  97  komut  823/ 476  yon   +909 rota   +905 hata   +5  rota  2656 mm
  +21538 ms T        D/C/E/F  99  99   0  97  komut  810/ 489  yon   +910 rota   +905 hata   +5  rota  2656 mm
  +21550 ms T        D/C/E/F  99  98   0  97  komut  772/ 527  yon   +910 rota   +905 hata   +5  rota  2656 mm
  +21561 ms T        D/C/E/F  99  98   0  97  komut  751/ 548  yon   +910 rota   +905 hata   +5  rota  2656 mm
  +21574 ms T        D/C/E/F  99  98   0  98  komut  700/ 599  yon   +909 rota   +905 hata   +5  rota  2656 mm
  +21588 ms T        D/C/E/F  99  98   0  67  komut  727/ 572  yon   +909 rota   +905 hata   +4  rota  2656 mm
  +21593 ms K        D/C/E/F   7  84   0   5  komut  584/ 584  yon   +908 rota   +905 hata   +4  rota  2656 mm
  +21605 ms K        D/C/E/F   2   5   2   3  komut  584/ 584  yon   +907 rota   +905 hata   +3  rota  2656 mm
  +21618 ms T        D/C/E/F  55  94   2  14  komut  700/ 599  yon   +906 rota   +905 hata   +2  rota  2656 mm
  +21628 ms T        D/C/E/F  99  99   3  97  komut  650/ 649  yon   +906 rota   +904 hata   +1  rota  2656 mm
  +21640 ms T        D/C/E/F  98  99  84  98  komut  509/ 790  yon   +905 rota   +905 hata   +0  rota  2656 mm
  +21651 ms T        D/C/E/F  98  99  99  98  komut  485/ 814  yon   +904 rota   +905 hata   -1  rota  2656 mm
  +21665 ms T        D/C/E/F  99  99  99  98  komut  528/ 771  yon   +903 rota   +905 hata   -1  rota  2656 mm
  +21675 ms T        D/C/E/F  99  99  99  98  komut  544/ 755  yon   +902 rota   +905 hata   -2  rota  2656 mm
  +21687 ms T        D/C/E/F  99  99  98  98  komut  571/ 728  yon   +902 rota   +904 hata   -3  rota  2656 mm
  +21700 ms T        D/C/E/F  99  99  98  98  komut  609/ 690  yon   +901 rota   +905 hata   -3  rota  2656 mm
  +21714 ms T        D/C/E/F  99  73  98  98  komut  596/ 703  yon   +901 rota   +904 hata   -3  rota  2656 mm
  +21727 ms T        D/C/E/F  99  29  98  97  komut  554/ 745  yon   +901 rota   +905 hata   -3  rota  2656 mm
  +21740 ms T        D/C/E/F  99  15  98  97  komut  556/ 743  yon   +901 rota   +905 hata   -3  rota  2656 mm
  +21753 ms T        D/C/E/F  99   9  98  97  komut  576/ 723  yon   +901 rota   +905 hata   -3  rota  2656 mm
  +21763 ms T        D/C/E/F  99   7  98  97  komut  581/ 718  yon   +902 rota   +905 hata   -3  rota  2656 mm
  +21777 ms T        D/C/E/F  99   6  98  97  komut  588/ 711  yon   +902 rota   +905 hata   -2  rota  2656 mm
  +21790 ms T        D/C/E/F  99   7  98  97  komut  602/ 697  yon   +903 rota   +905 hata   -2  rota  2656 mm
  +21803 ms T        D/C/E/F  99  15  98  98  komut  616/ 683  yon   +903 rota   +905 hata   -1  rota  2656 mm
  +21813 ms T        D/C/E/F  99  15  98  98  komut  630/ 669  yon   +904 rota   +905 hata   -1  rota  2656 mm
  +21826 ms T        D/C/E/F  99  48  98  98  komut  677/ 622  yon   +904 rota   +905 hata   -0  rota  2656 mm
  +21839 ms T        D/C/E/F  99  67  98  98  komut  712/ 587  yon   +905 rota   +905 hata   +0  rota  2656 mm
  +21868 ms T        D/C/E/F  99  89  99  98  komut  746/ 553  yon   +905 rota   +905 hata   +1  rota  2656 mm
  +21881 ms T        D/C/E/F  98  99  98  98  komut  754/ 545  yon   +907 rota   +908 hata   -1  rota  2662 mm
  +21894 ms T        D/C/E/F  99  99  98  98  komut  751/ 548  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +21907 ms T        D/C/E/F  99  99  99  98  komut  730/ 569  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +21921 ms T        D/C/E/F  99  99  99  98  komut  708/ 591  yon   +909 rota   +909 hata   -0  rota  2664 mm
  +21934 ms T        D/C/E/F  99  99  98  98  komut  657/ 642  yon   +909 rota   +909 hata   +0  rota  2664 mm
  +21944 ms T        D/C/E/F  99  99  98  98  komut  666/ 633  yon   +909 rota   +909 hata   +0  rota  2664 mm
  +21954 ms T        D/C/E/F  99  99  98  98  komut  647/ 652  yon   +909 rota   +909 hata   +0  rota  2664 mm
  +21964 ms T        D/C/E/F  99  99  98  98  komut  624/ 675  yon   +909 rota   +909 hata   +0  rota  2664 mm
  +21977 ms T        D/C/E/F  99  99  98  98  komut  603/ 696  yon   +909 rota   +909 hata   -0  rota  2664 mm
  +21987 ms T        D/C/E/F  99  99  98  97  komut  590/ 709  yon   +909 rota   +909 hata   -1  rota  2664 mm
  +21998 ms T        D/C/E/F  99  98  98  97  komut  592/ 707  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22012 ms T        D/C/E/F  99  99  98  97  komut  590/ 709  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22025 ms T        D/C/E/F  99  99  98  98  komut  594/ 705  yon   +908 rota   +909 hata   -2  rota  2664 mm
  +22038 ms T        D/C/E/F  99  99  98  98  komut  601/ 698  yon   +907 rota   +909 hata   -2  rota  2664 mm
  +22048 ms T        D/C/E/F  99  99  98  97  komut  617/ 682  yon   +907 rota   +909 hata   -2  rota  2664 mm
  +22059 ms T        D/C/E/F  99  99  98  97  komut  645/ 654  yon   +907 rota   +909 hata   -2  rota  2664 mm
  +22072 ms T        D/C/E/F  99  99  98  98  komut  655/ 644  yon   +907 rota   +909 hata   -2  rota  2664 mm
  +22082 ms T        D/C/E/F  99  99  99  98  komut  660/ 639  yon   +907 rota   +909 hata   -2  rota  2664 mm
  +22095 ms T        D/C/E/F  99  99  99  98  komut  684/ 615  yon   +907 rota   +909 hata   -2  rota  2664 mm
  +22108 ms T        D/C/E/F  99  99  98  98  komut  693/ 606  yon   +907 rota   +909 hata   -2  rota  2664 mm
  +22120 ms T        D/C/E/F  99  99  98  98  komut  693/ 606  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22130 ms T        D/C/E/F  99  99  99  98  komut  705/ 594  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22143 ms T        D/C/E/F  99  99  99  98  komut  687/ 612  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22158 ms T        D/C/E/F  99  99  98  98  komut  667/ 632  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22171 ms T        D/C/E/F  99  99  98  98  komut  663/ 636  yon   +909 rota   +909 hata   -1  rota  2664 mm
  +22181 ms T        D/C/E/F  99  99  98  98  komut  650/ 649  yon   +909 rota   +909 hata   -1  rota  2664 mm
  +22191 ms T        D/C/E/F  99  99  99  98  komut  642/ 657  yon   +909 rota   +909 hata   -1  rota  2664 mm
  +22204 ms T        D/C/E/F  99  99  98  98  komut  623/ 676  yon   +909 rota   +909 hata   -1  rota  2664 mm
  +22217 ms T        D/C/E/F  99  99  98  98  komut  626/ 673  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22230 ms T        D/C/E/F  99  99  98  98  komut  626/ 673  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22243 ms T        D/C/E/F  99  99  98  98  komut  635/ 664  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22257 ms T        D/C/E/F  99  99  98  98  komut  629/ 670  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22270 ms T        D/C/E/F  99  99  98  98  komut  638/ 661  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22283 ms T        D/C/E/F  99  99  98  98  komut  647/ 652  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22295 ms T        D/C/E/F  99  99  98  98  komut  663/ 636  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22308 ms T        D/C/E/F  99  99  99  98  komut  662/ 637  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22321 ms T        D/C/E/F  99  99  99  98  komut  667/ 632  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22331 ms T        D/C/E/F  99  99  98  98  komut  665/ 634  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22341 ms T        D/C/E/F  99  99  98  98  komut  667/ 632  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22354 ms T        D/C/E/F  99  99  98  98  komut  671/ 628  yon   +908 rota   +909 hata   -1  rota  2664 mm
  +22367 ms T        D/C/E/F  99  99  98  98  komut  656/ 643  yon   +909 rota   +909 hata   -1  rota  2664 mm
  +22377 ms T        D/C/E/F  99  55  98  98  komut  594/ 705  yon   +909 rota   +909 hata   -1  rota  2664 mm
  +22386 ms SOL_BAS  D/C/E/F   3   1  98  98  komut  190/ 792  yon   +909 rota   +909 hata   -0  rota  2664 mm
  +22397 ms SOL      D/C/E/F   0   2  98  98  komut  190/ 792  yon   +909 rota   +909 hata   -0  rota  2664 mm
  +22410 ms SOL      D/C/E/F  56  97  98  98  komut  190/ 792  yon   +909 rota   +909 hata   -0  rota  2664 mm
  +22422 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +909 rota   +909 hata   -0  rota  2664 mm
  +22435 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +909 rota   +909 hata   -0  rota  2664 mm
  +22448 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +909 rota   +909 hata   +0  rota  2664 mm
  +22461 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +910 rota   +909 hata   +1  rota  2664 mm
  +22473 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +911 rota   +909 hata   +2  rota  2664 mm
  +22484 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +912 rota   +910 hata   +1  rota  2666 mm
  +22494 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +913 rota   +913 hata   -0  rota  2671 mm
  +22504 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +914 rota   +916 hata   -1  rota  2676 mm
  +22516 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +916 rota   +918 hata   -2  rota  2680 mm
  +22528 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +919 rota   +922 hata   -3  rota  2687 mm
  +22541 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +922 rota   +926 hata   -4  rota  2693 mm
  +22552 ms SOL      D/C/E/F  99  98  98  98  komut  190/ 792  yon   +925 rota   +929 hata   -4  rota  2698 mm
  +22564 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +929 rota   +932 hata   -4  rota  2705 mm
  +22578 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +932 rota   +935 hata   -3  rota  2709 mm
  +22590 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +936 rota   +937 hata   -1  rota  2715 mm
  +22601 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +940 rota   +939 hata   +1  rota  2719 mm
  +22613 ms SOL      D/C/E/F  99  99  98  98  komut  190/ 792  yon   +943 rota   +942 hata   +1  rota  2738 mm
  +22625 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +947 rota   +945 hata   +2  rota  2792 mm
  +22637 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +950 rota   +948 hata   +2  rota  2828 mm
  +22648 ms SOL      D/C/E/F  99  99  99  98  komut  190/ 792  yon   +954 rota   +952 hata   +2  rota  2868 mm
  +22658 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +957 rota   +955 hata   +1  rota  2876 mm
  +22668 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +959 rota   +958 hata   +1  rota  2880 mm
  +22681 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +963 rota   +961 hata   +2  rota  2886 mm
  +22694 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +967 rota   +966 hata   +1  rota  2894 mm
  +22705 ms SOL      D/C/E/F  11  99  99  99  komut  190/ 792  yon   +970 rota   +970 hata   -0  rota  2900 mm
  +22717 ms SOL      D/C/E/F   0  99  99  99  komut  190/ 792  yon   +973 rota   +974 hata   -1  rota  2907 mm
  +22729 ms SOL      D/C/E/F  23  99  99  99  komut  190/ 792  yon   +976 rota   +977 hata   -1  rota  2912 mm
  +22739 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +978 rota   +979 hata   -0  rota  2915 mm
  +22764 ms SOL      D/C/E/F  99  99  99  99  komut  190/ 792  yon   +981 rota   +981 hata   +0  rota  2919 mm
  +22771 ms SOL      D/C/E/F  99   0  99  99  komut  190/ 792  yon   +986 rota   +985 hata   +1  rota  2927 mm
  +22782 ms SOL_BIT  D/C/E/F  99  35  99  99  komut  729/-220  yon   +989 rota   +988 hata   +2  rota  2930 mm
  +22793 ms T        D/C/E/F  98  99  99  99  komut  729/-220  yon   +992 rota   +990 hata   +2  rota  2936 mm
  +22804 ms T        D/C/E/F  98  99  99  99  komut  729/-220  yon   +995 rota   +993 hata   +2  rota  2940 mm
  +22815 ms T        D/C/E/F  98  99   4  99  komut  729/-220  yon   +998 rota   +995 hata   +3  rota  2944 mm
  +22826 ms T        D/C/E/F  98  99   0  99  komut  729/-220  yon  +1000 rota   +995 hata   +6  rota  2944 mm
  +22838 ms T        D/C/E/F  98  98  92  99  komut  852/ 291  yon  +1003 rota   +995 hata   +7  rota  2944 mm
  +22850 ms T        D/C/E/F  98  98  99  99  komut  806/ 397  yon  +1005 rota   +995 hata   +9  rota  2944 mm
  +22861 ms T        D/C/E/F  98  98  99  99  komut  696/ 567  yon  +1005 rota   +995 hata  +10  rota  2944 mm
  +22874 ms T        D/C/E/F  98  98  99  99  komut  541/ 758  yon  +1005 rota   +995 hata  +10  rota  2944 mm
  +22884 ms T        D/C/E/F  98  98  99  99  komut  482/ 817  yon  +1005 rota   +995 hata  +10  rota  2944 mm
  +22897 ms T        D/C/E/F  98  98  99  99  komut  380/ 919  yon  +1003 rota   +995 hata   +9  rota  2944 mm
  +22909 ms T        D/C/E/F  97  98  98  99  komut  370/ 930  yon  +1002 rota   +996 hata   +6  rota  2944 mm
  +22919 ms T        D/C/E/F  97  98  98  99  komut  370/ 930  yon  +1000 rota   +995 hata   +5  rota  2944 mm
  +22929 ms T        D/C/E/F  98  98  55  99  komut  453/ 846  yon   +999 rota   +995 hata   +4  rota  2944 mm
  +22942 ms T        D/C/E/F  98  98   1  99  komut  563/ 736  yon   +997 rota   +995 hata   +2  rota  2944 mm
  +22956 ms T        D/C/E/F  98  98   0  99  komut  608/ 691  yon   +996 rota   +995 hata   +1  rota  2944 mm
  +22969 ms T        D/C/E/F  98  98   0  99  komut  667/ 632  yon   +995 rota   +995 hata   -0  rota  2944 mm
  +22982 ms T        D/C/E/F  98  98  15  99  komut  690/ 609  yon   +994 rota   +995 hata   -1  rota  2944 mm
  +22995 ms T        D/C/E/F  98  99  32  99  komut  695/ 604  yon   +994 rota   +995 hata   -1  rota  2944 mm
  +23008 ms T        D/C/E/F  98  99  51  99  komut  693/ 606  yon   +993 rota   +995 hata   -1  rota  2944 mm
  +23021 ms T        D/C/E/F  98  99  59  99  komut  694/ 605  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23034 ms T        D/C/E/F  98  99  65  99  komut  696/ 603  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23047 ms T        D/C/E/F  98  99  87  99  komut  653/ 646  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23057 ms T        D/C/E/F  98  99  93  99  komut  652/ 647  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23071 ms T        D/C/E/F  98  99  98  99  komut  623/ 676  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23084 ms T        D/C/E/F  98  98  99  99  komut  621/ 678  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23097 ms T        D/C/E/F  98  98  99  99  komut  621/ 678  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23110 ms T        D/C/E/F  98  98  99  99  komut  614/ 685  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23123 ms T        D/C/E/F  98  98  99  99  komut  621/ 678  yon   +992 rota   +995 hata   -2  rota  2944 mm
  +23135 ms T        D/C/E/F  98  98  99  99  komut  627/ 672  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23148 ms T        D/C/E/F  98  98  99  99  komut  633/ 666  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23158 ms T        D/C/E/F  98  98  99  99  komut  638/ 661  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23171 ms T        D/C/E/F  98  99  99  99  komut  648/ 651  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23184 ms T        D/C/E/F  98  99  99  99  komut  653/ 646  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23197 ms T        D/C/E/F  98  99  99  99  komut  667/ 632  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23210 ms T        D/C/E/F  98  99  98  99  komut  676/ 623  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23223 ms T        D/C/E/F  98  99  99  99  komut  671/ 628  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23236 ms T        D/C/E/F  98  99  99  99  komut  671/ 628  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23249 ms T        D/C/E/F  98  99  99  99  komut  667/ 632  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23262 ms T        D/C/E/F  98  99  99  99  komut  663/ 636  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23275 ms T        D/C/E/F  98  99  99  99  komut  649/ 650  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23288 ms T        D/C/E/F  98  99  99  99  komut  648/ 651  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23301 ms T        D/C/E/F  98  99  99  99  komut  644/ 655  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23314 ms T        D/C/E/F  98  99  99  99  komut  638/ 661  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23326 ms T        D/C/E/F  98  99  99  99  komut  639/ 660  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23336 ms T        D/C/E/F  98  99  99  99  komut  639/ 660  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23346 ms T        D/C/E/F  98  99  99  99  komut  642/ 657  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23356 ms T        D/C/E/F  98  99  99  99  komut  631/ 668  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23366 ms T        D/C/E/F  98  99  99  99  komut  634/ 665  yon   +992 rota   +995 hata   -2  rota  2944 mm
  +23379 ms T        D/C/E/F  98  99  99  99  komut  628/ 671  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23392 ms T        D/C/E/F  98  99  99  99  komut  636/ 663  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23405 ms T        D/C/E/F  98  97  99  99  komut  636/ 663  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23417 ms T        D/C/E/F  98  85  99  99  komut  621/ 678  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23430 ms T        D/C/E/F  98  78  99  99  komut  622/ 677  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23443 ms T        D/C/E/F  98  73  99  99  komut  620/ 679  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23454 ms T        D/C/E/F  98  70  99  99  komut  615/ 684  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23467 ms T        D/C/E/F  98  68  99  99  komut  630/ 669  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23479 ms T        D/C/E/F  98  66  99  99  komut  621/ 678  yon   +992 rota   +995 hata   -3  rota  2944 mm
  +23489 ms T        D/C/E/F  98  70  99  99  komut  642/ 657  yon   +992 rota   +995 hata   -2  rota  2944 mm
  +23502 ms T        D/C/E/F  98  68  99  99  komut  638/ 661  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23515 ms T        D/C/E/F  98  67  99  99  komut  633/ 666  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23525 ms T        D/C/E/F  98  65  99  99  komut  634/ 665  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23538 ms T        D/C/E/F  98  63  99  99  komut  622/ 677  yon   +993 rota   +995 hata   -2  rota  2944 mm
  +23552 ms T        D/C/E/F  98  58  99  99  komut  619/ 680  yon   +993 rota   +995 hata   -1  rota  2944 mm
  +23563 ms T        D/C/E/F  98  51  99  99  komut  615/ 684  yon   +994 rota   +995 hata   -1  rota  2944 mm
  +23576 ms T        D/C/E/F  98  44  99  99  komut  599/ 700  yon   +994 rota   +995 hata   -1  rota  2944 mm
  +23586 ms T        D/C/E/F  98  41  99  99  komut  607/ 692  yon   +994 rota   +995 hata   -1  rota  2944 mm
  +23606 ms T        D/C/E/F  98  36  99  99  komut  586/ 713  yon   +994 rota   +995 hata   -1  rota  2944 mm
  +23619 ms T        D/C/E/F  98  30  99  99  komut  593/ 706  yon   +995 rota   +995 hata   -0  rota  2944 mm
  +23632 ms T        D/C/E/F  98  30  99  99  komut  594/ 705  yon   +995 rota   +995 hata   -0  rota  2944 mm
  +23645 ms T        D/C/E/F  98  31  99  99  komut  621/ 678  yon   +995 rota   +995 hata   +0  rota  2944 mm
  +23659 ms T        D/C/E/F  98  32  99  99  komut  619/ 680  yon   +996 rota   +995 hata   +1  rota  2944 mm
  +23669 ms T        D/C/E/F  98  33  99  99  komut  623/ 676  yon   +996 rota   +995 hata   +1  rota  2944 mm
  +23682 ms T        D/C/E/F  98  33  99  99  komut  643/ 656  yon   +996 rota   +995 hata   +1  rota  2944 mm
  +23694 ms T        D/C/E/F  98  28  99  99  komut  634/ 665  yon   +997 rota   +995 hata   +2  rota  2944 mm
  +23704 ms T        D/C/E/F  98  25  99  99  komut  625/ 674  yon   +997 rota   +998 hata   -1  rota  2949 mm
  +23714 ms T        D/C/E/F  98  15  99  99  komut  612/ 687  yon   +998 rota  +1000 hata   -2  rota  2952 mm
  +23728 ms T        D/C/E/F  98   4  99  99  komut  582/ 717  yon   +998 rota  +1000 hata   -1  rota  2952 mm
  +23741 ms T        D/C/E/F  98   2  99  99  komut  585/ 714  yon   +999 rota  +1000 hata   -1  rota  2952 mm
  +23754 ms T        D/C/E/F  98   1  99  99  komut  586/ 713  yon   +999 rota  +1000 hata   -0  rota  2952 mm
  +23764 ms T        D/C/E/F  98   2  99  99  komut  590/ 709  yon   +999 rota  +1000 hata   -0  rota  2952 mm
  +23774 ms T        D/C/E/F  98   5  99  99  komut  598/ 701  yon  +1000 rota  +1000 hata   +0  rota  2952 mm
  +23787 ms T        D/C/E/F  98  46  99  99  komut  670/ 629  yon  +1000 rota  +1000 hata   +1  rota  2952 mm
  +23800 ms T        D/C/E/F  98  99  99  99  komut  764/ 535  yon  +1001 rota  +1000 hata   +1  rota  2952 mm
  +23811 ms T        D/C/E/F  62  99  99  99  komut  699/ 600  yon  +1002 rota  +1000 hata   +2  rota  2952 mm
  +23816 ms SOL_BAS  D/C/E/F   3  99  99  99  komut  283/ 792  yon  +1002 rota  +1001 hata   +1  rota  2954 mm
  +23827 ms SOL      D/C/E/F   1  98  99  99  komut  283/ 792  yon  +1002 rota  +1004 hata   -2  rota  2960 mm
  +23839 ms SOL      D/C/E/F  60  98  99  99  komut  283/ 792  yon  +1003 rota  +1005 hata   -1  rota  2960 mm
  +23851 ms SOL      D/C/E/F  99  98  99  99  komut  283/ 792  yon  +1004 rota  +1005 hata   -1  rota  2960 mm
  +23861 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1004 rota  +1004 hata   -0  rota  2960 mm
  +23873 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1005 rota  +1005 hata   +0  rota  2960 mm
  +23884 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1005 rota  +1004 hata   +1  rota  2960 mm
  +23896 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon  +1006 rota  +1004 hata   +2  rota  2960 mm
  +23908 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon  +1007 rota  +1009 hata   -2  rota  2967 mm
  +23919 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1008 rota  +1009 hata   -1  rota  2968 mm
  +23929 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1009 rota  +1009 hata   -0  rota  2968 mm
  +23940 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon  +1010 rota  +1009 hata   +1  rota  2968 mm
  +23953 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon  +1012 rota  +1012 hata   +0  rota  2973 mm
  +23964 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon  +1014 rota  +1015 hata   -1  rota  2978 mm
  +23974 ms SOL      D/C/E/F  98  98  98  99  komut  283/ 792  yon  +1016 rota  +1018 hata   -1  rota  2982 mm
  +23986 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1018 rota  +1021 hata   -2  rota  2988 mm
  +23998 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1021 rota  +1024 hata   -3  rota  2995 mm
  +24010 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1024 rota  +1027 hata   -3  rota  3001 mm
  +24021 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1027 rota  +1029 hata   -3  rota  3006 mm
  +24032 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1029 rota  +1031 hata   -2  rota  3012 mm
  +24042 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1032 rota  +1032 hata   -0  rota  3017 mm
  +24054 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1035 rota  +1033 hata   +1  rota  3023 mm
  +24065 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1038 rota  +1035 hata   +3  rota  3026 mm
  +24076 ms SOL      D/C/E/F  98  98  99  99  komut  283/ 792  yon  +1041 rota  +1035 hata   +6  rota  3031 mm
  +24087 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1043 rota  +1034 hata   +9  rota  3038 mm
  +24100 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1047 rota  +1035 hata  +12  rota  3043 mm
  +24111 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1050 rota  +1035 hata  +15  rota  3048 mm
  +24121 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1052 rota  +1035 hata  +18  rota  3053 mm
  +24134 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1056 rota  +1034 hata  +21  rota  3059 mm
  +24147 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1059 rota  +1034 hata  +25  rota  3065 mm
  +24159 ms SOL      D/C/E/F   4  99  99  99  komut  283/ 792  yon  +1062 rota  +1034 hata  +28  rota  3071 mm
  +24171 ms SOL      D/C/E/F   0  99  99  99  komut  283/ 792  yon  +1065 rota  +1034 hata  +30  rota  3075 mm
  +24182 ms SOL      D/C/E/F  12  99  99  99  komut  283/ 792  yon  +1067 rota  +1034 hata  +33  rota  3080 mm
  +24193 ms SOL      D/C/E/F  99  99  99  99  komut  283/ 792  yon  +1070 rota  +1037 hata  +33  rota  3080 mm
  +24203 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1072  (ROTADAN KOPUK)
  +24214 ms SOL      D/C/E/F  98  99  99  99  komut  283/ 792  yon  +1074  (ROTADAN KOPUK)
  +24223 ms SOL      D/C/E/F  98  47  99  99  komut  283/ 792  yon  +1076  (ROTADAN KOPUK)
  +24234 ms SOL_BIT  D/C/E/F  98   2  99  98  komut  729/-220  yon  +1079  (ROTADAN KOPUK)
  +24244 ms T        D/C/E/F  98   4  99  98  komut  729/-220  yon  +1081  (ROTADAN KOPUK)
  +24256 ms T        D/C/E/F  98  99  99  99  komut  729/-220  yon  +1084  (ROTADAN KOPUK)
  +24267 ms T        D/C/E/F  98  99  99  99  komut  729/-220  yon  +1086  (ROTADAN KOPUK)
  +24280 ms T        D/C/E/F  98  98  97  99  komut  729/-220  yon  +1089  (ROTADAN KOPUK)
  +24293 ms T        D/C/E/F  98  98   5  99  komut  852/ 291  yon  +1090  (ROTADAN KOPUK)
  +24306 ms T        D/C/E/F  98  98   0  98  komut  845/ 358  yon  +1092  (ROTADAN KOPUK)
  +24318 ms T        D/C/E/F  98  98   1  98  komut  715/ 548  yon  +1092  (ROTADAN KOPUK)
  +24331 ms T        D/C/E/F  98  98   0  98  komut  606/ 693  yon  +1091  (ROTADAN KOPUK)
  +24341 ms T        D/C/E/F  98  98   0  98  komut  515/ 784  yon  +1090  (ROTADAN KOPUK)
  +24352 ms T        D/C/E/F  98  98  22  98  komut  436/ 863  yon  +1089  (ROTADAN KOPUK)
  +24362 ms T        D/C/E/F  98  98  22  98  komut  405/ 894  yon  +1087  (ROTADAN KOPUK)
  +24375 ms T        D/C/E/F  98  98  98  98  komut  370/ 930  yon  +1085  (ROTADAN KOPUK)
  +24388 ms T        D/C/E/F  98  99  98  99  komut  370/ 930  yon  +1082  (ROTADAN KOPUK)
  +24401 ms T        D/C/E/F  98  36  98  99  komut  370/ 930  yon  +1080  (ROTADAN KOPUK)
  +24414 ms T        D/C/E/F  98   1  98  98  komut  370/ 930  yon  +1079  (ROTADAN KOPUK)
  +24426 ms T        D/C/E/F  98  19  98  98  komut  370/ 930  yon  +1077  (ROTADAN KOPUK)
  +24440 ms T        D/C/E/F  98  77  98  98  komut  494/ 805  yon  +1076  (ROTADAN KOPUK)
  +24453 ms T        D/C/E/F  98  99  98  98  komut  588/ 711  yon  +1075  (ROTADAN KOPUK)
  +24464 ms T        D/C/E/F  98  98  98  98  komut  630/ 669  yon  +1075  (ROTADAN KOPUK)
  +24477 ms T        D/C/E/F  98  98  98  98  komut  671/ 628  yon  +1075  (ROTADAN KOPUK)
  +24489 ms T        D/C/E/F  98  98  98  98  komut  717/ 582  yon  +1075  (ROTADAN KOPUK)
  +24499 ms T        D/C/E/F  98  98  98  98  komut  749/ 550  yon  +1075  (ROTADAN KOPUK)
  +24519 ms T        D/C/E/F  98  98  98  99  komut  793/ 506  yon  +1076  (ROTADAN KOPUK)
  +24531 ms T        D/C/E/F  98  99  98  99  komut  785/ 514  yon  +1078  (ROTADAN KOPUK)
  +24544 ms T        D/C/E/F  98  99  98  99  komut  782/ 517  yon  +1078  (ROTADAN KOPUK)
  +24557 ms T        D/C/E/F  98  99  98  99  komut  737/ 562  yon  +1079  (ROTADAN KOPUK)
  +24570 ms T        D/C/E/F  98  99  99  99  komut  714/ 585  yon  +1080  (ROTADAN KOPUK)
  +24582 ms T        D/C/E/F  98  99  99  99  komut  668/ 631  yon  +1080  (ROTADAN KOPUK)
  +24592 ms T        D/C/E/F  98  99  98  99  komut  629/ 670  yon  +1080  (ROTADAN KOPUK)
  +24602 ms T        D/C/E/F  98  99  98  99  komut  583/ 716  yon  +1080  (ROTADAN KOPUK)
  +24615 ms T        D/C/E/F  98  99  98  99  komut  567/ 732  yon  +1079  (ROTADAN KOPUK)
  +24629 ms T        D/C/E/F  98  99  98  99  komut  566/ 733  yon  +1079  (ROTADAN KOPUK)
  +24641 ms T        D/C/E/F  98  99  98  98  komut  565/ 734  yon  +1078  (ROTADAN KOPUK)
  +24651 ms T        D/C/E/F  98  99  98  98  komut  575/ 724  yon  +1078  (ROTADAN KOPUK)
  +24661 ms T        D/C/E/F  60  99  98  99  komut  613/ 686  yon  +1077  (ROTADAN KOPUK)
  +24670 ms SOL_BAS  D/C/E/F  23  99  98  99  komut  283/ 792  yon  +1077  (ROTADAN KOPUK)
  +24681 ms SOL      D/C/E/F   4  99  98  99  komut  283/ 792  yon  +1077  (ROTADAN KOPUK)
  +24692 ms SOL      D/C/E/F   0  99  98  99  komut  283/ 792  yon  +1077  (ROTADAN KOPUK)
  +24703 ms SOL      D/C/E/F   0  99  98  99  komut  283/ 792  yon  +1077  (ROTADAN KOPUK)
  +24716 ms SOL      D/C/E/F   0  99  98  99  komut  283/ 792  yon  +1077  (ROTADAN KOPUK)
  +24727 ms SOL      D/C/E/F   0  99  98  99  komut  283/ 792  yon  +1077  (ROTADAN KOPUK)
  +24738 ms SOL      D/C/E/F   0  99  99  99  komut  283/ 792  yon  +1078  (ROTADAN KOPUK)
  +24749 ms SOL      D/C/E/F   0  99  99  99  komut  283/ 792  yon  +1078  (ROTADAN KOPUK)
  +24759 ms SOL      D/C/E/F   0  99  99  99  komut  283/ 792  yon  +1079  (ROTADAN KOPUK)
  +24771 ms SOL      D/C/E/F   1  99  98  99  komut  283/ 792  yon  +1080  (ROTADAN KOPUK)
  +24781 ms SOL      D/C/E/F  23  99  98  99  komut  283/ 792  yon  +1081  (ROTADAN KOPUK)
  +24792 ms SOL      D/C/E/F  90  99  98  99  komut  283/ 792  yon  +1083  (ROTADAN KOPUK)
  +24803 ms SOL      D/C/E/F  99  99  98  99  komut  283/ 792  yon  +1085  (ROTADAN KOPUK)
  +24814 ms SOL      D/C/E/F  98  99  98  99  komut  283/ 792  yon  +1087  (ROTADAN KOPUK)
  +24824 ms SOL      D/C/E/F  98  99  98  99  komut  283/ 792  yon  +1089  (ROTADAN KOPUK)
  +24830 ms SOL      D/C/E/F  98   9  98  99  komut  283/ 792  yon  +1090  (ROTADAN KOPUK)
  +24841 ms SOL_BIT  D/C/E/F  98   0  98  98  komut  729/-220  yon  +1093  (ROTADAN KOPUK)
  +24851 ms T        D/C/E/F  98  66  98  98  komut  729/-220  yon  +1095  (ROTADAN KOPUK)
  +24862 ms T        D/C/E/F  98  99  98  98  komut  729/-220  yon  +1098  (ROTADAN KOPUK)
  +24872 ms T        D/C/E/F  98  98  87  98  komut  729/-220  yon  +1100  (ROTADAN KOPUK)
  +24884 ms T        D/C/E/F  98  98   0  98  komut  729/-220  yon  +1103  (ROTADAN KOPUK)
  +24894 ms T        D/C/E/F  98  98   6  98  komut  852/ 291  yon  +1105  (ROTADAN KOPUK)
  +24907 ms T        D/C/E/F  98  98  99  98  komut  841/ 362  yon  +1107  (ROTADAN KOPUK)
  +24919 ms T        D/C/E/F  98  98  98  98  komut  753/ 510  yon  +1108  (ROTADAN KOPUK)
  +24932 ms T        D/C/E/F  98  98  98  68  komut  626/ 673  yon  +1109  (ROTADAN KOPUK)
  +24945 ms T        D/C/E/F  98  98  98  71  komut  562/ 737  yon  +1108  (ROTADAN KOPUK)
  +24956 ms T        D/C/E/F  98  98  98  98  komut  385/ 914  yon  +1107  (ROTADAN KOPUK)
  +24968 ms T        D/C/E/F  98  98  98  99  komut  370/ 930  yon  +1105  (ROTADAN KOPUK)
  +24980 ms T        D/C/E/F  98  98  98  98  komut  370/ 930  yon  +1103  (ROTADAN KOPUK)
  +24992 ms T        D/C/E/F  98  98  98  98  komut  370/ 930  yon  +1101  (ROTADAN KOPUK)
  +25005 ms T        D/C/E/F  98  98  53  98  komut  465/ 834  yon  +1100  (ROTADAN KOPUK)
  +25017 ms T        D/C/E/F  98  98   0  98  komut  600/ 699  yon  +1098  (ROTADAN KOPUK)
  +25027 ms T        D/C/E/F  98  98   0  98  komut  650/ 649  yon  +1097  (ROTADAN KOPUK)
  +25039 ms T        D/C/E/F  98  98   0  98  komut  685/ 614  yon  +1096  (ROTADAN KOPUK)
  +25052 ms T        D/C/E/F  98  98   0  98  komut  718/ 581  yon  +1096  (ROTADAN KOPUK)
  +25064 ms T        D/C/E/F  98  98   0  98  komut  771/ 528  yon  +1095  (ROTADAN KOPUK)
  +25074 ms T        D/C/E/F  98  98   0  98  komut  765/ 534  yon  +1095  (ROTADAN KOPUK)
  +25086 ms T        D/C/E/F  98  98   0  98  komut  790/ 509  yon  +1095  (ROTADAN KOPUK)
  +25100 ms T        D/C/E/F  98  98   0  98  komut  803/ 496  yon  +1095  (ROTADAN KOPUK)
  +25110 ms T        D/C/E/F  98  98   0  98  komut  778/ 521  yon  +1095  (ROTADAN KOPUK)
  +25123 ms T        D/C/E/F  98  98   0  98  komut  771/ 528  yon  +1095  (ROTADAN KOPUK)
  +25136 ms T        D/C/E/F  98  98   0  98  komut  738/ 561  yon  +1095  (ROTADAN KOPUK)
  +25147 ms T        D/C/E/F  98  98   0  98  komut  705/ 594  yon  +1095  (ROTADAN KOPUK)
  +25157 ms T        D/C/E/F  98  98   0  98  komut  677/ 622  yon  +1094  (ROTADAN KOPUK)
  +25170 ms T        D/C/E/F  98  98   0  98  komut  660/ 639  yon  +1094  (ROTADAN KOPUK)
  +25182 ms T        D/C/E/F  98  98   1  98  komut  636/ 663  yon  +1093  (ROTADAN KOPUK)
  +25195 ms T        D/C/E/F  98  99   1  98  komut  639/ 660  yon  +1092  (ROTADAN KOPUK)
  +25207 ms T        D/C/E/F  98  99   3  98  komut  641/ 658  yon  +1091  (ROTADAN KOPUK)
  +25220 ms T        D/C/E/F  98  99  24  98  komut  617/ 682  yon  +1090  (ROTADAN KOPUK)
  +25230 ms T        D/C/E/F  98  99  52  98  komut  588/ 711  yon  +1090  (ROTADAN KOPUK)
  +25242 ms T        D/C/E/F  98  99  99  99  komut  544/ 755  yon  +1089  (ROTADAN KOPUK)
  +25256 ms T        D/C/E/F  98  99  99  99  komut  575/ 724  yon  +1088  (ROTADAN KOPUK)
  +25269 ms T        D/C/E/F  98  99  99  99  komut  610/ 689  yon  +1088  (ROTADAN KOPUK)
  +25280 ms T        D/C/E/F  98  99  99  99  komut  618/ 681  yon  +1088  (ROTADAN KOPUK)
  +25290 ms T        D/C/E/F  98  99  99  99  komut  641/ 658  yon  +1087  (ROTADAN KOPUK)
  +25302 ms T        D/C/E/F  98  99  99  99  komut  655/ 644  yon  +1087  (ROTADAN KOPUK)
  +25315 ms T        D/C/E/F  98  99  99  99  komut  669/ 630  yon  +1088  (ROTADAN KOPUK)
  +25325 ms T        D/C/E/F  98  98  99  99  komut  682/ 617  yon  +1088  (ROTADAN KOPUK)
  +25338 ms T        D/C/E/F  98  98  98  99  komut  680/ 619  yon  +1088  (ROTADAN KOPUK)
  +25351 ms T        D/C/E/F  98  99  99  99  komut  684/ 615  yon  +1088  (ROTADAN KOPUK)
  +25361 ms T        D/C/E/F  98  99  99  99  komut  683/ 616  yon  +1088  (ROTADAN KOPUK)
  +25374 ms T        D/C/E/F  98  99  99  98  komut  682/ 617  yon  +1089  (ROTADAN KOPUK)
  +25386 ms T        D/C/E/F  98  99  99  98  komut  669/ 630  yon  +1089  (ROTADAN KOPUK)
  +25399 ms T        D/C/E/F  98  99  97  99  komut  649/ 650  yon  +1089  (ROTADAN KOPUK)
  +25412 ms T        D/C/E/F  98  99  95  99  komut  629/ 670  yon  +1089  (ROTADAN KOPUK)
  +25425 ms T        D/C/E/F  98  99  88  98  komut  665/ 634  yon  +1089  (ROTADAN KOPUK)
  +25438 ms T        D/C/E/F  98  99  88  98  komut  639/ 660  yon  +1089  (ROTADAN KOPUK)
  +25459 ms T        D/C/E/F  98  99  88  98  komut  643/ 656  yon  +1089  (ROTADAN KOPUK)
  +25470 ms T        D/C/E/F  98  99  99  99  komut  626/ 673  yon  +1088  (ROTADAN KOPUK)
  +25482 ms T        D/C/E/F  98  99  99  99  komut  634/ 665  yon  +1088  (ROTADAN KOPUK)
  +25495 ms T        D/C/E/F  98  99  99  99  komut  643/ 656  yon  +1088  (ROTADAN KOPUK)
  +25507 ms T        D/C/E/F  98  99  99  99  komut  651/ 648  yon  +1088  (ROTADAN KOPUK)
  +25519 ms T        D/C/E/F  98  99  99  99  komut  659/ 640  yon  +1088  (ROTADAN KOPUK)
  +25532 ms T        D/C/E/F  98  99  99  99  komut  667/ 632  yon  +1088  (ROTADAN KOPUK)
  +25544 ms T        D/C/E/F  98  99  87  99  komut  688/ 611  yon  +1088  (ROTADAN KOPUK)
  +25556 ms T        D/C/E/F  98  99  77  99  komut  708/ 591  yon  +1088  (ROTADAN KOPUK)
  +25569 ms T        D/C/E/F  98  99  68  99  komut  724/ 575  yon  +1089  (ROTADAN KOPUK)
  +25582 ms T        D/C/E/F  99  99  60  99  komut  737/ 562  yon  +1089  (ROTADAN KOPUK)
  +25595 ms T        D/C/E/F  98  99  21  99  komut  800/ 499  yon  +1089  (ROTADAN KOPUK)
  +25608 ms T        D/C/E/F  98  99  10  99  komut  799/ 500  yon  +1089  (ROTADAN KOPUK)
  +25620 ms T        D/C/E/F  98  99   3  99  komut  791/ 508  yon  +1089  (ROTADAN KOPUK)
  +25633 ms T        D/C/E/F  98  99   2  99  komut  772/ 527  yon  +1089  (ROTADAN KOPUK)
  +25645 ms T        D/C/E/F  98  99   3  99  komut  740/ 559  yon  +1089  (ROTADAN KOPUK)
  +25658 ms T        D/C/E/F  98  99   5  99  komut  749/ 550  yon  +1089  (ROTADAN KOPUK)
  +25671 ms T        D/C/E/F  98  99  21  99  komut  691/ 608  yon  +1088  (ROTADAN KOPUK)
  +25683 ms T        D/C/E/F  98  99  28  99  komut  676/ 623  yon  +1088  (ROTADAN KOPUK)
  +25696 ms T        D/C/E/F  98  99  40  99  komut  658/ 641  yon  +1088  (ROTADAN KOPUK)
  +25710 ms T        D/C/E/F  98  99  56  99  komut  632/ 667  yon  +1087  (ROTADAN KOPUK)
  +25723 ms T        D/C/E/F  98  99  97  99  komut  563/ 736  yon  +1087  (ROTADAN KOPUK)
  +25736 ms T        D/C/E/F  98  99  99  99  komut  560/ 739  yon  +1086  (ROTADAN KOPUK)
  +25749 ms T        D/C/E/F  98  99  99  99  komut  560/ 739  yon  +1086  (ROTADAN KOPUK)
  +25762 ms T        D/C/E/F  98  99  99  99  komut  544/ 755  yon  +1085  (ROTADAN KOPUK)
  +25775 ms T        D/C/E/F  98  99  99  99  komut  530/ 769  yon  +1084  (ROTADAN KOPUK)
  +25788 ms T        D/C/E/F  98  99  99  99  komut  522/ 777  yon  +1083  (ROTADAN KOPUK)
  +25800 ms T        D/C/E/F  98  99  99  99  komut  517/ 782  yon  +1083  (ROTADAN KOPUK)
  +25810 ms T        D/C/E/F  98  99  99  99  komut  547/ 752  yon  +1082  (ROTADAN KOPUK)
  +25820 ms T        D/C/E/F  98  42  99  99  komut  482/ 817  yon  +1082  (ROTADAN KOPUK)
  +25830 ms T        D/C/E/F  98   2  99  99  komut  485/ 814  yon  +1081  (ROTADAN KOPUK)
  +25842 ms T        D/C/E/F  98   3  99  99  komut  565/ 734  yon  +1081  (ROTADAN KOPUK)
  +25852 ms T        D/C/E/F  98   3  99  99  komut  603/ 696  yon  +1082  (ROTADAN KOPUK)
  +25865 ms T        D/C/E/F  98   5  99  99  komut  660/ 639  yon  +1082  (ROTADAN KOPUK)
  +25878 ms T        D/C/E/F  98   6  99  99  komut  698/ 601  yon  +1083  (ROTADAN KOPUK)
  +25890 ms T        D/C/E/F  98  42  99  98  komut  765/ 534  yon  +1084  (ROTADAN KOPUK)
  +25903 ms T        D/C/E/F  98  81  99  98  komut  855/ 444  yon  +1086  (ROTADAN KOPUK)
  +25916 ms T        D/C/E/F  98  99  99  99  komut  847/ 452  yon  +1087  (ROTADAN KOPUK)
  +25929 ms T        D/C/E/F  99 100  99  99  komut  834/ 465  yon  +1088  (ROTADAN KOPUK)
  +25941 ms T        D/C/E/F 100 100 100  99  komut  809/ 490  yon  +1089  (ROTADAN KOPUK)
  +25951 ms T        D/C/E/F  71  87 100 100  komut  700/ 599  yon  +1090  (ROTADAN KOPUK)
  +25961 ms T        D/C/E/F  70  84 100  99  komut  693/ 606  yon  +1091  (ROTADAN KOPUK)
  +25974 ms T        D/C/E/F 100  35  99  96  komut  696/ 603  yon  +1092  (ROTADAN KOPUK)
  +25986 ms T        D/C/E/F  98   2  85  61  komut  615/ 684  yon  +1093  (ROTADAN KOPUK)
  +25995 ms SAG_BAS  D/C/E/F  77   0  42  31  komut  792/ 190  yon  +1093  (ROTADAN KOPUK)
  +26003 ms SAG_BIT  D/C/E/F  29   0  12  11  komut  584/ 584  yon  +1094  (ROTADAN KOPUK)
  +26015 ms K        D/C/E/F   8   0   0   2  komut  584/ 584  yon  +1096  (ROTADAN KOPUK)
  +26026 ms K        D/C/E/F   0   0   0   0  komut  584/ 584  yon  +1098  (ROTADAN KOPUK)
  +26039 ms T        D/C/E/F   0   0   0   0  komut  862/ 437  yon  +1101  (ROTADAN KOPUK)
  +26050 ms T        D/C/E/F   0   0   0   0  komut  882/ 417  yon  +1103  (ROTADAN KOPUK)
  +26060 ms T        D/C/E/F   0   0   0   0  komut  898/ 401  yon  +1106  (ROTADAN KOPUK)
  +26072 ms T        D/C/E/F   0   0   0   0  komut  906/ 393  yon  +1110  (ROTADAN KOPUK)
  +26078 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon  +1112  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X, 7.2 sn: K algisi VAR, donus [('SOL', 49), ('SAG', -50), ('SAG', -93), ('SOL', 78), ('SOL', 138), ('SAG', -84), ('SOL', 84), ('SAG', -97), ('SOL', 45), ('SOL', 86), ('SOL', 0), ('SOL', 85), ('SOL', 89), ('SOL', 83), ('SOL', 0), ('SAG', -86), ('SOL', 86), ('SOL', 82), ('SOL', 77), ('SAG', -77), ('SAG', 0), ('SOL', 80), ('SOL', 88)], yon degisimi +731 -> ZIKZAKLA gecti (23 donus)
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.68 | SOL |  +77 |  445 | 32 R90S (-20) | TERS | 31/99/99/98
  2.52 | SOL |  +18 |  195 | - | kopukken | 9/97/97/98
  3.29 | SAG |  -89 |  493 | - | kopukken | 98/98/98/32
  4.11 | SAG |  -84 |  476 | 30 R90S (-56) | kose | 98/99/99/21
  5.54 | SOL |  +88 |  472 | 29 L45S (-4) | kose | 20/99/99/99
  6.94 | SOL |  +82 |  443 | 28 L90S (+40) | kose | 2/99/99/99
  7.64 | SOL |  +49 |  307 | 26 L90C (+88) | kose | 34/98/97/98
  8.56 | SAG |  -50 |  285 | 25 L90C (+32) | TERS | 99/99/99/1
  9.27 | SAG |  -93 |  504 | - | kopukken | 98/97/98/31
 10.14 | SOL |  +78 |  399 | - | kopukken | 12/52/5/99
 11.52 | SOL | +138 |  605 | 30 R90S (+105) | TERS | 21/84/98/97
 12.63 | SAG |  -84 |  415 | 28 L90S (+159) | TERS | 99/99/99/29
 13.52 | SOL |  +84 |  414 | 28 L90S (+16) | kose | 8/45/99/99
 14.31 | SAG |  -97 |  475 | 28 L90S (+152) | TERS | 98/99/99/13
 15.34 | SOL |  +45 |  287 | 28 L90S (-51) | kose | 4/98/97/97
 16.05 | SOL |  +86 |  397 | - | kopukken | 31/3/98/97
 16.76 | SOL |   -0 |   27 | 30 R90S (+95) | ters_kipirti | 15/98/98/99
 17.48 | SOL |  +85 |  463 | 29 L45S (+12) | kose | 3/99/99/99
 18.30 | SOL |  +89 |  514 | 28 L90S (+40) | kose | 2/98/98/98
 19.17 | SOL |  +83 |  478 | 26 L90C (+104) | kose | 1/97/97/98
 20.00 | SOL |   +0 |    4 | 25 L90C (+88) | kose | 4/25/6/64
 20.64 | SAG |  -86 |  465 | 25 L90C (+96) | TERS | 99/99/99/3
 21.35 | SOL |  +86 |  491 | 30 R90S (+113) | TERS | 4/97/96/97
 21.99 | SOL |  +82 |  504 | 30 R90S (-72) | TERS | 5/99/98/98
 23.27 | SOL |  +77 |  380 | 29 L45S (+12) | kose | 7/35/99/99
 24.17 | SAG |  -77 |  388 | 28 L90S (+40) | TERS | 98/61/16/4
 24.78 | SAG |   -0 |   12 | 30 R90S (+137) | kose | 98/99/86/34
 25.42 | SOL |  +80 |  396 | 29 L45S (+12) | kose | 20/8/99/99
 26.15 | SOL |  +88 |  435 | 28 L90S (+40) | kose | 2/14/98/98
 26.93 | SOL |  +89 |  440 | 26 L90C (+96) | kose | 2/18/64/97
 28.48 | SOL |  +81 |  396 | 25 L90C (+96) | kose | 3/1/98/98
 29.91 | SOL |  +77 |  418 | 24 L90C (+102) | kose | 3/99/99/99
 30.76 | SOL |  +16 |  171 | - | kopukken | 23/99/98/99
 32.08 | SAG |   +1 |    8 | - | kopukken | 77/0/42/31

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 34 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.68 | Sol | 31 | 99 | Yay | zikzak 3. köşe |
| 2 | 2.52 | Sol | 9 | 97 | Yay | Konum belirsiz |
| 3 | 3.29 | Sağ | 32 | 98 | Yay | Konum belirsiz |
| 4 | 4.11 | Sağ | 21 | 99 | Yay | zikzak 1. köşe |
| 5 | 5.54 | Sol | 20 | 99 | Yay | zikzak girişi |
| 6 | 6.94 | Sol | 2 | 99 | Yay | sol kenar köşesi |
| 7 | 7.64 | Sol | 34 | 98 | Yay | yuvarlak kare 3. köşe |
| 8 | 8.56 | Sağ | 1 | 99 | Yay | yuvarlak kare 2. köşe |
| 9 | 9.27 | Sağ | 31 | 98 | Yay | Konum belirsiz |
| 10 | 10.14 | Sol | 12 | 52 | Yay | Konum belirsiz |
| 11 | 11.52 | Sol | 21 | 84 | Yay | zikzak 1. köşe |
| 12 | 12.63 | Sağ | 29 | 99 | Yay | sol kenar köşesi |
| 13 | 13.52 | Sol | 8 | 45 | Keskin | sol kenar köşesi |
| 14 | 14.31 | Sağ | 13 | 99 | Yay | sol kenar köşesi |
| 15 | 15.34 | Sol | 4 | 98 | Yay | sol kenar köşesi |
| 16 | 16.05 | Sol | 31 | 3 | Keskin | Konum belirsiz |
| 17 | 16.76 | Sol | 15 | 98 | Yay | zikzak 1. köşe |
| 18 | 17.48 | Sol | 3 | 99 | Yay | zikzak girişi |
| 19 | 18.30 | Sol | 2 | 98 | Yay | sol kenar köşesi |
| 20 | 19.17 | Sol | 1 | 97 | Yay | yuvarlak kare 3. köşe |
| 21 | 20.00 | Sol | 4 | 25 | Keskin | yuvarlak kare 2. köşe |
| 22 | 20.64 | Sağ | 3 | 99 | Yay | yuvarlak kare 2. köşe |
| 23 | 21.35 | Sol | 4 | 97 | Yay | zikzak 1. köşe |
| 24 | 21.99 | Sol | 5 | 99 | Yay | zikzak 1. köşe |
| 25 | 23.27 | Sol | 7 | 35 | Keskin | zikzak girişi |
| 26 | 24.17 | Sağ | 4 | 16 | Keskin | sol kenar köşesi |
| 27 | 24.78 | Sağ | 34 | 86 | Yay | zikzak 1. köşe |
| 28 | 25.42 | Sol | 20 | 8 | Keskin | zikzak girişi |
| 29 | 26.15 | Sol | 2 | 14 | Keskin | sol kenar köşesi |
| 30 | 26.93 | Sol | 2 | 18 | Keskin | yuvarlak kare 3. köşe |
| 31 | 28.48 | Sol | 3 | 1 | Keskin | yuvarlak kare 2. köşe |
| 32 | 29.91 | Sol | 3 | 99 | Yay | yuvarlak kare 1. köşe |
| 33 | 30.76 | Sol | 23 | 99 | Yay | Konum belirsiz |
| 34 | 32.08 | Sağ | 31 | 42 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.68 | 1.68 | Sol | 31 | altı | zikzak 3. köşe | 1.68 sn dönüş başladı (okuma 31), 77° / 445 ms, keskin köşe |
| 1.72 | 1.72 | Sol | 31 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 2.04 | 2.04 | Sol | 19 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.06 | 2.06 | Sol | 23 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.52 | 2.52 | Sol | 9 | altı | Konum belirsiz | 2.52 sn dönüş başladı (okuma 9), 18° / 195 ms |
| 2.58 | 2.58 | Sol | 21 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.63 | 2.63 | Sol | 26 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.67 | 2.67 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.81 | 2.82 | Sağ | 62 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.29 | 3.29 | Sağ | 32 | altı | Konum belirsiz | 3.29 sn dönüş başladı (okuma 32), 89° / 493 ms |
| 3.32 | 3.32 | Sağ | 27 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.70 | 3.70 | Sağ | 66 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 3.73 | 3.73 | Sağ | 26 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 4.11 | 4.11 | Sağ | 21 | altı | zikzak 1. köşe | 4.11 sn dönüş başladı (okuma 21), 84° / 476 ms, keskin köşe |
| 4.51 | 4.51 | Sağ | 56 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 5.54 | 5.54 | Sol | 20 | altı | zikzak girişi | 5.54 sn dönüş başladı (okuma 20), 88° / 472 ms, keskin köşe |
| 5.57 | 5.57 | Sol | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 5.90 | 5.91 | Sol | 28 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 6.96 | 6.96 | Sol | 36 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 7.31 | 7.31 | Sol | 22 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 7.64 | 7.64 | Sol | 34 | altı | yuvarlak kare 3. köşe | 7.64 sn dönüş başladı (okuma 34), 49° / 307 ms |
| 7.68 | 7.68 | Sol | 32 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 7.87 | 7.87 | Sol | 50 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 7.90 | 7.90 | Sol | 72 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.55 | 8.55 | Sağ | 53 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 8.58 | 8.58 | Sağ | 21 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 9.27 | 9.28 | Sağ | 11 | altı | Konum belirsiz | 9.27 sn dönüş başladı (okuma 31), 93° / 504 ms |
| 9.35 | 9.35 | Sağ | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 9.70 | 9.70 | Sağ | 52 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 9.72 | 9.72 | Sağ | 18 | altı | Konum belirsiz | Yeni dönüş yok |
| 10.14 | 10.14 | Sol | 12 | altı | Konum belirsiz | 10.14 sn dönüş başladı (okuma 12), 78° / 399 ms |
| 10.48 | 10.48 | Sol | 28 | altı | Konum belirsiz | Yeni dönüş yok |
| 11.52 | 11.52 | Sol | 21 | altı | zikzak 1. köşe | 11.52 sn dönüş başladı (okuma 21), 138° / 605 ms, keskin köşe |
| 12.63 | 12.63 | Sağ | 29 | altı | sol kenar köşesi | 12.63 sn dönüş başladı (okuma 29), 84° / 415 ms, keskin köşe |
| 12.65 | 12.65 | Sağ | 10 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.97 | 12.97 | Sağ | 34 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 13.52 | 13.52 | Sol | 8 | altı | sol kenar köşesi | 13.52 sn dönüş başladı (okuma 8), 84° / 414 ms, keskin köşe |
| 13.54 | 13.54 | Sol | 40 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 13.86 | 13.86 | Sol | 13 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 14.31 | 14.31 | Sağ | 13 | altı | sol kenar köşesi | 14.31 sn dönüş başladı (okuma 13), 97° / 475 ms, keskin köşe |
| 14.33 | 14.33 | Sağ | 10 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.71 | 14.71 | Sağ | 49 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 15.33 | 15.33 | Sol | 61 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 15.55 | 15.55 | Sol | 71 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 15.58 | 15.58 | Sol | 70 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 16.05 | 16.05 | Sol | 31 | altı | Konum belirsiz | 16.05 sn dönüş başladı (okuma 31), 86° / 397 ms |
| 16.07 | 16.07 | Sol | 13 | altı | Konum belirsiz | Yeni dönüş yok |
| 16.38 | 16.38 | Sol | 10 | altı | Konum belirsiz | Yeni dönüş yok |
| 16.76 | 16.76 | Sol | 15 | altı | zikzak 1. köşe | 16.76 sn dönüş başladı (okuma 15), 0° / 27 ms, keskin köşe |
| 16.78 | 16.78 | Sağ | 73 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 16.78 | 16.78 | Sol | 8 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 16.81 | 16.81 | Sağ | 41 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 17.47 | 17.47 | Sol | 70 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 17.50 | 17.50 | Sol | 9 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 17.85 | 17.85 | Sol | 69 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 17.89 | 17.89 | Sol | 26 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 18.29 | 18.29 | Sol | 39 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.32 | 18.32 | Sol | 12 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.16 | 19.16 | Sol | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 19.19 | 19.19 | Sol | 23 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 19.57 | 19.57 | Sol | 17 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 20.00 | 20.00 | Sağ | 64 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 20.03 | 20.03 | Sol | 27 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 20.66 | 20.66 | Sağ | 18 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 21.02 | 21.02 | Sağ | 58 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 21.05 | 21.05 | Sağ | 12 | altı | zikzak girişi | Yeni dönüş yok |
| 21.38 | 21.38 | Sol | 65 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 21.75 | 21.75 | Sol | 57 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 21.78 | 21.78 | Sol | 32 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 22.45 | 22.45 | Sol | 52 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 23.29 | 23.29 | Sol | 12 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 23.60 | 23.60 | Sol | 26 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 24.19 | 24.19 | Sağ | 72 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 24.49 | 24.49 | Sağ | 73 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 24.51 | 24.51 | Sağ | 58 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 24.78 | 24.78 | Sağ | 34 | altı | zikzak 1. köşe | 24.78 sn dönüş başladı (okuma 34), 0° / 12 ms, keskin köşe |
| 24.81 | 24.81 | Sol | 9 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 25.42 | 25.42 | Sol | 20 | altı | zikzak girişi | 25.42 sn dönüş başladı (okuma 20), 80° / 396 ms, keskin köşe |
| 25.45 | 25.45 | Sol | 17 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 25.75 | 25.75 | Sol | 20 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 26.17 | 26.17 | Sol | 36 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 26.53 | 26.53 | Sol | 23 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 27.32 | 27.32 | Sol | 54 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 27.45 | 27.47 | Sağ | 24 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 27.68 | 27.68 | Sağ | 67 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 27.71 | 27.71 | Sağ | 14 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 27.71 | 27.71 | Sol | 55 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 28.50 | 28.50 | Sol | 56 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 28.79 | 28.79 | Sol | 11 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 28.82 | 28.82 | Sol | 23 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 29.90 | 29.90 | Sol | 62 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 29.93 | 29.93 | Sol | 60 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 30.27 | 30.27 | Sol | 12 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 30.75 | 30.76 | Sol | 23 | altı | Konum belirsiz | 30.76 sn dönüş başladı (okuma 23), 16° / 171 ms |
| 30.87 | 30.87 | Sol | 23 | altı | Konum belirsiz | Yeni dönüş yok |
| 31.02 | 31.03 | Sağ | 68 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 32.04 | 32.05 | Sol | 70 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 32.08 | 32.09 | Sağ | 11 | altı | Konum belirsiz | 32.08 sn dönüş başladı (okuma 31), 1° / 8 ms |
| 32.09 | 32.10 | Sol | 8 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
32 R90S 1.9, 31 L90S 3.5, 30 R90S 4.2, 29 L45S 5.6, 28 L90S 5.9, 27 X 7.2, 26 L90C 7.2, 25 L90C 8.3, 24 L90C 28.7

Gorseller:
- docs/analiz/pyb2_yay_v2_065_ccw_kosu2/pyb2-v2-065-ccw-k2_kart.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu2/pyb2-v2-065-ccw-k2_donusler.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu2/pyb2-v2-065-ccw-k2_genel.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu2/pyb2-v2-065-ccw-k2_yon.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu2/pyb2-v2-065-ccw-k2_olay1.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu2/pyb2-v2-065-ccw-k2_olay2.png
