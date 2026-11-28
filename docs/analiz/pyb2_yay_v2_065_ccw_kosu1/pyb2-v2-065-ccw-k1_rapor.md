# Kosu analizi: pyb2-v2-065-ccw-k1

Kaynak: YOGUN bellek kaydi (1729 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 20.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-48. Beyaz 98, siyah 20.
Hizalama: robot ve rota yonu arasinda ortalama 7.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 4446 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 26 (kose 13, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 0, TERS 2), donuslerde toplam 8.1 sn. Ani teker komut degisimi 93 (4.6/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA  (0.06 - 2.65 sn)
Yer: rota 86 mm: onceki eleman 1 L90S (670 mm geride), sonraki 33 L45S (142 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -48 derece farkli
- geri girdigi yer: rota 2616 mm, eleman 27 X'den 184 mm sonra (robot arada 544 mm yol gitti)
- olaydan onceki 4 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
     -53 ms T        D/C/E/F  98  99  99  99  komut  571/ 572  yon     +0 rota    +48 hata  -48  rota    72 mm
     -40 ms T        D/C/E/F  98  99  99  99  komut  601/ 602  yon     +0 rota    +48 hata  -48  rota    72 mm
     -27 ms T        D/C/E/F  98  99  99  99  komut  630/ 633  yon     +0 rota    +47 hata  -47  rota    81 mm
     -14 ms T        D/C/E/F  98  99  98  99  komut  637/ 662  yon     +0 rota    +47 hata  -47  rota    86 mm
      +0 ms T        D/C/E/F  98  99  98  99  komut  615/ 684  yon     -0  (ROTADAN KOPUK)
     +10 ms T        D/C/E/F  98  99  98  99  komut  598/ 701  yon     -0  (ROTADAN KOPUK)
     +23 ms T        D/C/E/F  98  99  98  98  komut  590/ 709  yon     -0  (ROTADAN KOPUK)
     +36 ms T        D/C/E/F  98  99  98  98  komut  625/ 674  yon     -1  (ROTADAN KOPUK)
     +50 ms T        D/C/E/F  98  99  98  98  komut  631/ 668  yon     -1  (ROTADAN KOPUK)
     +62 ms T        D/C/E/F  98  99  98  98  komut  651/ 648  yon     -1  (ROTADAN KOPUK)
     +75 ms T        D/C/E/F  98  99  98  98  komut  700/ 599  yon     -1  (ROTADAN KOPUK)
     +86 ms T        D/C/E/F  98  99  98  98  komut  707/ 592  yon     -0  (ROTADAN KOPUK)
     +98 ms T        D/C/E/F  98  99  99  98  komut  702/ 597  yon     -0  (ROTADAN KOPUK)
    +111 ms T        D/C/E/F  98  99  99  98  komut  711/ 588  yon     +0  (ROTADAN KOPUK)
    +123 ms T        D/C/E/F  98  99  99  99  komut  666/ 633  yon     +0  (ROTADAN KOPUK)
    +136 ms T        D/C/E/F  98  99  99  99  komut  655/ 644  yon     +0  (ROTADAN KOPUK)
    +149 ms T        D/C/E/F  98  99  99  99  komut  638/ 661  yon     +0  (ROTADAN KOPUK)
    +161 ms T        D/C/E/F  98  99  99  99  komut  613/ 686  yon     +0  (ROTADAN KOPUK)
    +173 ms T        D/C/E/F  98  99  99  99  komut  604/ 695  yon     +0  (ROTADAN KOPUK)
    +186 ms T        D/C/E/F  98  99  99  99  komut  605/ 694  yon     -0  (ROTADAN KOPUK)
    +199 ms T        D/C/E/F  98  99  99  99  komut  603/ 696  yon     -0  (ROTADAN KOPUK)
    +209 ms T        D/C/E/F  98  99  99  99  komut  610/ 689  yon     -1  (ROTADAN KOPUK)
    +222 ms T        D/C/E/F  98  99  99  99  komut  631/ 668  yon     -1  (ROTADAN KOPUK)
    +235 ms T        D/C/E/F  98  99  98  99  komut  633/ 666  yon     -1  (ROTADAN KOPUK)
    +248 ms T        D/C/E/F  98  99  98  98  komut  661/ 638  yon     -1  (ROTADAN KOPUK)
    +261 ms T        D/C/E/F  98  99  98  98  komut  688/ 611  yon     -1  (ROTADAN KOPUK)
    +273 ms T        D/C/E/F  98  99  98  98  komut  695/ 604  yon     -0  (ROTADAN KOPUK)
    +286 ms T        D/C/E/F  98  99  99  99  komut  697/ 602  yon     -0  (ROTADAN KOPUK)
    +300 ms T        D/C/E/F  98  99  99  99  komut  701/ 598  yon     -0  (ROTADAN KOPUK)
    +310 ms T        D/C/E/F  98  99  99  99  komut  677/ 622  yon     +0  (ROTADAN KOPUK)
    +322 ms T        D/C/E/F  98  99  99  99  komut  675/ 624  yon     +0  (ROTADAN KOPUK)
    +333 ms T        D/C/E/F  98  99  99  99  komut  655/ 644  yon     +0  (ROTADAN KOPUK)
    +345 ms T        D/C/E/F  98  99  99  99  komut  641/ 658  yon     +0  (ROTADAN KOPUK)
    +357 ms T        D/C/E/F  98  99  99  99  komut  623/ 676  yon     +0  (ROTADAN KOPUK)
    +370 ms T        D/C/E/F  98  99  99  99  komut  611/ 688  yon     +0  (ROTADAN KOPUK)
    +382 ms T        D/C/E/F  98  99  99  99  komut  615/ 684  yon     -0  (ROTADAN KOPUK)
    +395 ms T        D/C/E/F  98  99  99  99  komut  622/ 677  yon     -0  (ROTADAN KOPUK)
    +405 ms T        D/C/E/F  98  99  99  99  komut  626/ 673  yon     -0  (ROTADAN KOPUK)
    +418 ms T        D/C/E/F  98  99  99  99  komut  636/ 663  yon     -0  (ROTADAN KOPUK)
    +431 ms T        D/C/E/F  98  99  99  99  komut  652/ 647  yon     -0  (ROTADAN KOPUK)
    +444 ms T        D/C/E/F  98  99  99  99  komut  659/ 640  yon     -0  (ROTADAN KOPUK)
    +456 ms T        D/C/E/F  98  99  99  99  komut  678/ 621  yon     -0  (ROTADAN KOPUK)
    +469 ms T        D/C/E/F  98  99  99  99  komut  686/ 613  yon     -0  (ROTADAN KOPUK)
    +481 ms T        D/C/E/F  98  99  98  99  komut  684/ 615  yon     -0  (ROTADAN KOPUK)
    +495 ms T        D/C/E/F  98  99  98  99  komut  677/ 622  yon     +0  (ROTADAN KOPUK)
    +505 ms T        D/C/E/F  98  99  98  98  komut  672/ 627  yon     +0  (ROTADAN KOPUK)
    +517 ms T        D/C/E/F  98  99  98  98  komut  665/ 634  yon     +0  (ROTADAN KOPUK)
    +530 ms T        D/C/E/F  98  99  98  98  komut  655/ 644  yon     +0  (ROTADAN KOPUK)
    +543 ms T        D/C/E/F  98  99  99  99  komut  639/ 660  yon     +0  (ROTADAN KOPUK)
    +553 ms T        D/C/E/F  98  99  99  99  komut  630/ 669  yon     +0  (ROTADAN KOPUK)
    +565 ms T        D/C/E/F  98  99  99  99  komut  624/ 675  yon     +0  (ROTADAN KOPUK)
    +575 ms T        D/C/E/F  98  99  99  99  komut  620/ 679  yon     +0  (ROTADAN KOPUK)
    +585 ms T        D/C/E/F  98  99  99  99  komut  621/ 678  yon     -0  (ROTADAN KOPUK)
    +597 ms T        D/C/E/F  98  99  99  99  komut  618/ 681  yon     -0  (ROTADAN KOPUK)
    +607 ms T        D/C/E/F  98  99  99  99  komut  623/ 676  yon     -0  (ROTADAN KOPUK)
    +620 ms T        D/C/E/F  98  99  99  99  komut  642/ 657  yon     -0  (ROTADAN KOPUK)
    +633 ms T        D/C/E/F  98  99  99  99  komut  647/ 652  yon     -0  (ROTADAN KOPUK)
    +646 ms T        D/C/E/F  98  99  99  99  komut  657/ 642  yon     -0  (ROTADAN KOPUK)
    +659 ms T        D/C/E/F  98  99  99  99  komut  668/ 631  yon     -0  (ROTADAN KOPUK)
    +672 ms T        D/C/E/F  98  99  99  99  komut  675/ 624  yon     -0  (ROTADAN KOPUK)
    +682 ms T        D/C/E/F  98  99  99  99  komut  673/ 626  yon     -0  (ROTADAN KOPUK)
    +695 ms T        D/C/E/F  98  99  99  99  komut  670/ 629  yon     +0  (ROTADAN KOPUK)
    +708 ms T        D/C/E/F  98  99  99  99  komut  671/ 628  yon     +0  (ROTADAN KOPUK)
    +721 ms T        D/C/E/F  98  99  99  99  komut  660/ 639  yon     +0  (ROTADAN KOPUK)
    +733 ms T        D/C/E/F  98  99  98  99  komut  643/ 656  yon     +0  (ROTADAN KOPUK)
    +743 ms T        D/C/E/F  98  99  99  99  komut  642/ 657  yon     +0  (ROTADAN KOPUK)
    +756 ms T        D/C/E/F  98  99  99  99  komut  639/ 660  yon     +0  (ROTADAN KOPUK)
    +768 ms T        D/C/E/F  98  99  99  99  komut  626/ 673  yon     +0  (ROTADAN KOPUK)
    +780 ms T        D/C/E/F  98  99  99  98  komut  617/ 682  yon     -0  (ROTADAN KOPUK)
    +790 ms T        D/C/E/F  98  99  99  99  komut  628/ 671  yon     -0  (ROTADAN KOPUK)
    +802 ms T        D/C/E/F  99  99  99  99  komut  619/ 680  yon     -0  (ROTADAN KOPUK)
    +815 ms T        D/C/E/F  98  99  99  99  komut  636/ 663  yon     -0  (ROTADAN KOPUK)
    +828 ms T        D/C/E/F  98  99  99  99  komut  648/ 651  yon     -0  (ROTADAN KOPUK)
    +841 ms T        D/C/E/F  98  99  99  99  komut  645/ 654  yon     -0  (ROTADAN KOPUK)
    +862 ms T        D/C/E/F  98  99  99  99  komut  660/ 639  yon     -0  (ROTADAN KOPUK)
    +872 ms T        D/C/E/F  98  99  99  99  komut  676/ 623  yon     -0  (ROTADAN KOPUK)
    +885 ms T        D/C/E/F  98  98  99  99  komut  678/ 621  yon     -0  (ROTADAN KOPUK)
    +898 ms T        D/C/E/F  98  99  99  99  komut  677/ 622  yon     -0  (ROTADAN KOPUK)
    +911 ms T        D/C/E/F  98  99  99  99  komut  667/ 632  yon     +0  (ROTADAN KOPUK)
    +924 ms T        D/C/E/F  98  99  99  99  komut  660/ 639  yon     +0  (ROTADAN KOPUK)
    +937 ms T        D/C/E/F  98  99  99  99  komut  651/ 648  yon     +0  (ROTADAN KOPUK)
    +949 ms T        D/C/E/F  98  99  98  99  komut  635/ 664  yon     +0  (ROTADAN KOPUK)
    +961 ms T        D/C/E/F  98  99  98  99  komut  630/ 669  yon     +0  (ROTADAN KOPUK)
    +974 ms T        D/C/E/F  98  99  98  99  komut  623/ 676  yon     +0  (ROTADAN KOPUK)
    +986 ms T        D/C/E/F  98  99  98  98  komut  614/ 685  yon     -0  (ROTADAN KOPUK)
    +996 ms T        D/C/E/F  98  99  98  98  komut  626/ 673  yon     -0  (ROTADAN KOPUK)
   +1009 ms T        D/C/E/F  98  99  98  99  komut  624/ 675  yon     -0  (ROTADAN KOPUK)
   +1019 ms T        D/C/E/F  99  99  99  99  komut  635/ 664  yon     -0  (ROTADAN KOPUK)
   +1032 ms T        D/C/E/F  98  99  99  99  komut  651/ 648  yon     -0  (ROTADAN KOPUK)
   +1044 ms T        D/C/E/F  98  99  99  99  komut  646/ 653  yon     -0  (ROTADAN KOPUK)
   +1056 ms T        D/C/E/F  98  99  99  99  komut  662/ 637  yon     -0 rota     -0 hata   -0  rota  2632 mm
   +1068 ms T        D/C/E/F  98  99  99  99  komut  662/ 637  yon     -0 rota     -0 hata   -0  rota  2626 mm
   +1081 ms T        D/C/E/F  98  99  99  99  komut  672/ 627  yon     -0 rota     -0 hata   -0  rota  2619 mm
   +1094 ms T        D/C/E/F  98  99  99  99  komut  675/ 624  yon     -0 rota     -0 hata   +0  rota  2611 mm
   +1107 ms T        D/C/E/F  98  99  99  99  komut  671/ 628  yon     -0 rota     -0 hata   +0  rota  2602 mm
   +1119 ms T        D/C/E/F  98  99  99  99  komut  670/ 629  yon     +0 rota     -0 hata   +0  rota  2596 mm
   +1131 ms T        D/C/E/F  98  99  99  99  komut  655/ 644  yon     +0 rota     -0 hata   +0  rota  2586 mm
   +1145 ms T        D/C/E/F  98  99  99  99  komut  652/ 647  yon     +0 rota     -0 hata   +0  rota  2579 mm
   +1158 ms T        D/C/E/F  98  99  99  99  komut  633/ 666  yon     +0 rota     -0 hata   +0  rota  2572 mm
   +1170 ms T        D/C/E/F  99  99  99  99  komut  628/ 671  yon     +0 rota     -0 hata   +0  rota  2565 mm
   +1183 ms T        D/C/E/F  99  99  99  99  komut  631/ 668  yon     -0 rota     -0 hata   +0  rota  2557 mm
   +1196 ms T        D/C/E/F  98  99  98  99  komut  623/ 676  yon     -0 rota     -0 hata   +0  rota  2550 mm
   +1209 ms T        D/C/E/F  98  99  98  99  komut  616/ 683  yon     -0 rota     -0 hata   -0  rota  2543 mm
   +1219 ms T        D/C/E/F  99  99  99  99  komut  635/ 664  yon     -0 rota     -0 hata   -0  rota  2537 mm
   +1231 ms T        D/C/E/F  99  99  99  99  komut  638/ 661  yon     -0 rota     -0 hata   -0  rota  2528 mm
   +1244 ms T        D/C/E/F  99  99  99  99  komut  648/ 651  yon     -0 rota     -0 hata   -0  rota  2523 mm
   +1257 ms T        D/C/E/F  99  99  99  99  komut  659/ 640  yon     -0 rota     -0 hata   -0  rota  2514 mm
   +1269 ms T        D/C/E/F  99  99  99  99  komut  670/ 629  yon     -0 rota     +0 hata   -0  rota  2507 mm
   +1281 ms T        D/C/E/F  99  99  99  99  komut  675/ 624  yon     -0 rota     +0 hata   -0  rota  2499 mm
   +1294 ms T        D/C/E/F  98  99  99  99  komut  671/ 628  yon     -0 rota     +0 hata   -0  rota  2494 mm
   +1307 ms T        D/C/E/F  98  99  99  99  komut  669/ 630  yon     +0 rota     +0 hata   -0  rota  2485 mm
   +1317 ms T        D/C/E/F  98  99  99  99  komut  668/ 631  yon     +0 rota     +0 hata   +0  rota  2481 mm
   +1331 ms T        D/C/E/F  98  99  99  99  komut  664/ 635  yon     +0 rota     +0 hata   +0  rota  2473 mm
   +1344 ms T        D/C/E/F  98  99  99  99  komut  645/ 654  yon     +0 rota     +0 hata   +0  rota  2465 mm
   +1354 ms T        D/C/E/F  98  99  99  99  komut  642/ 657  yon     +0 rota     +0 hata   +0  rota  2459 mm
   +1367 ms T        D/C/E/F  98  99  99  99  komut  628/ 671  yon     +0 rota     +0 hata   +0  rota  2450 mm
   +1379 ms T        D/C/E/F  99  99  99  99  komut  630/ 669  yon     -0 rota     +0 hata   -0  rota  2444 mm
   +1391 ms T        D/C/E/F  99  99  99  99  komut  622/ 677  yon     -0 rota     +0 hata   -0  rota  2435 mm
   +1401 ms T        D/C/E/F  99  99  99  99  komut  636/ 663  yon     -0 rota     +0 hata   -0  rota  2430 mm
   +1414 ms T        D/C/E/F  98  99  99  99  komut  631/ 668  yon     -0 rota     +0 hata   -0  rota  2423 mm
   +1424 ms T        D/C/E/F  99  99  99  99  komut  648/ 651  yon     -0 rota     +0 hata   -0  rota  2416 mm
   +1436 ms T        D/C/E/F  99  99  99  99  komut  653/ 646  yon     -0 rota     +0 hata   -0  rota  2408 mm
   +1449 ms T        D/C/E/F  99  99  99  99  komut  662/ 637  yon     -0 rota     +0 hata   -0  rota  2401 mm
   +1459 ms T        D/C/E/F  99  99  99  99  komut  664/ 635  yon     -0 rota     +0 hata   -0  rota  2395 mm
   +1469 ms T        D/C/E/F  99  99  99  99  komut  662/ 637  yon     -0 rota     +0 hata   -0  rota  2389 mm
   +1482 ms T        D/C/E/F  99  99  99  99  komut  665/ 634  yon     -0 rota     +0 hata   -0  rota  2381 mm
   +1495 ms T        D/C/E/F  99  99  99  99  komut  662/ 637  yon     -0 rota     -0 hata   -0  rota  2373 mm
   +1505 ms T        D/C/E/F  98  99  99  99  komut  656/ 643  yon     -0 rota     -0 hata   -0  rota  2369 mm
   +1515 ms T        D/C/E/F  98  99  99  99  komut  656/ 643  yon     -0 rota     -0 hata   +0  rota  2362 mm
   +1528 ms T        D/C/E/F  98  99  99  99  komut  648/ 651  yon     -0 rota     -0 hata   +0  rota  2354 mm
   +1538 ms T        D/C/E/F  98  99  99  99  komut  646/ 653  yon     -0 rota     -0 hata   +0  rota  2349 mm
   +1548 ms T        D/C/E/F  98  99  99  99  komut  636/ 663  yon     -0 rota     -0 hata   +0  rota  2343 mm
   +1562 ms T        D/C/E/F  98  99  99  99  komut  629/ 670  yon     -0 rota     -0 hata   +0  rota  2334 mm
   +1573 ms T        D/C/E/F  98  99  99  99  komut  639/ 660  yon     -0 rota     -0 hata   +0  rota  2329 mm
   +1586 ms T        D/C/E/F  99  99  99  99  komut  632/ 667  yon     -0 rota     -0 hata   -0  rota  2320 mm
   +1599 ms T        D/C/E/F  99  99  99  99  komut  639/ 660  yon     -0 rota     -0 hata   -0  rota  2314 mm
   +1610 ms T        D/C/E/F  99  99  99  99  komut  634/ 665  yon     -0 rota     -0 hata   -0  rota  2308 mm
   +1623 ms T        D/C/E/F  99  99  99  99  komut  646/ 653  yon     -0 rota     -0 hata   -0  rota  2299 mm
   +1635 ms T        D/C/E/F  99  99  99  99  komut  657/ 642  yon     -0 rota     -0 hata   -0  rota  2292 mm
   +1647 ms T        D/C/E/F  99 100  99  99  komut  663/ 636  yon     -0 rota     -0 hata   -0  rota  2284 mm
   +1657 ms T        D/C/E/F  99  97  99  99  komut  663/ 636  yon     -0 rota     -0 hata   -0  rota  2278 mm
   +1670 ms T        D/C/E/F  99  53  99  99  komut  605/ 694  yon     -0 rota     -0 hata   -0  rota  2273 mm
   +1683 ms T        D/C/E/F  99   3  99  99  komut  541/ 758  yon     -0 rota     -0 hata   -0  rota  2264 mm
   +1695 ms T        D/C/E/F  99   3  99  99  komut  556/ 743  yon     -0 rota     -0 hata   -0  rota  2254 mm
   +1706 ms T        D/C/E/F  99   4  99  99  komut  564/ 735  yon     -0 rota     +0 hata   -0  rota  2251 mm
   +1719 ms T        D/C/E/F  99  18  99  99  komut  588/ 711  yon     +0 rota     +0 hata   -0  rota  2243 mm
   +1731 ms T        D/C/E/F  99 100  99  99  komut  705/ 594  yon     +0 rota     +0 hata   -0  rota  2234 mm
   +1744 ms T        D/C/E/F  99 100  99  99  komut  712/ 587  yon     +0 rota     +0 hata   +0  rota  2228 mm
   +1757 ms SOL_BAS  D/C/E/F   7  99  99  99  komut  209/ 747  yon     +1 rota     +0 hata   +0  rota  2218 mm
   +1767 ms SOL      D/C/E/F   3  99  99  99  komut  209/ 747  yon     +1 rota     +0 hata   +1  rota  2213 mm
   +1791 ms SOL      D/C/E/F   3  99  99  99  komut  209/ 747  yon     +1 rota     +0 hata   +1  rota  2207 mm
   +1804 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +2 rota     +0 hata   +2  rota  2194 mm
   +1816 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +3 rota     +0 hata   +3  rota  2186 mm
   +1826 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +3 rota     +0 hata   +3  rota  2181 mm
   +1839 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +4 rota     +0 hata   +4  rota  2177 mm
   +1850 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +5 rota     +0 hata   +5  rota  2170 mm
   +1860 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +5 rota     -0 hata   +5  rota  2166 mm
   +1870 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +7 rota     +0 hata   +7  rota  2162 mm
   +1882 ms SOL      D/C/E/F  98  99  98  99  komut  209/ 747  yon     +8 rota     +0 hata   +8  rota  2158 mm
   +1893 ms SOL      D/C/E/F  98  99  98  99  komut  209/ 747  yon    +10 rota     +0 hata  +10  rota  2153 mm
   +1903 ms SOL      D/C/E/F  98  99  98  99  komut  209/ 747  yon    +12 rota     +0 hata  +11  rota  2149 mm
   +1914 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +14 rota     +0 hata  +14  rota  2144 mm
   +1925 ms SOL      D/C/E/F  99  99  98  98  komut  209/ 747  yon    +17 rota     +0 hata  +16  rota  2137 mm
   +1935 ms SOL      D/C/E/F  98  99  98  98  komut  209/ 747  yon    +19 rota     -0 hata  +19  rota  2132 mm
   +1947 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +22 rota     +0 hata  +22  rota  2128 mm
   +1958 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +25 rota     +0 hata  +24  rota  2123 mm
   +1969 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +27 rota     -0 hata  +27  rota  2118 mm
   +1981 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +30 rota     -0 hata  +31  rota  2113 mm
   +1992 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +34 rota     +3 hata  +31  rota  2134 mm
   +2003 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +36 rota     +6 hata  +30  rota  2164 mm
   +2014 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +39  (ROTADAN KOPUK)
   +2025 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +43  (ROTADAN KOPUK)
   +2037 ms SOL      D/C/E/F  99  99  98  98  komut  209/ 747  yon    +46  (ROTADAN KOPUK)
   +2049 ms SOL      D/C/E/F  99  99  98  98  komut  209/ 747  yon    +49  (ROTADAN KOPUK)
   +2060 ms SOL      D/C/E/F  44  98  98  98  komut  209/ 747  yon    +52  (ROTADAN KOPUK)
   +2071 ms SOL      D/C/E/F   1  98  98  98  komut  209/ 747  yon    +55  (ROTADAN KOPUK)
   +2082 ms SOL      D/C/E/F   1  99  98  98  komut  209/ 747  yon    +58  (ROTADAN KOPUK)
   +2093 ms SOL      D/C/E/F  99  99  98  98  komut  209/ 747  yon    +61  (ROTADAN KOPUK)
   +2103 ms SOL      D/C/E/F  99  99  98  98  komut  209/ 747  yon    +63  (ROTADAN KOPUK)
   +2115 ms SOL      D/C/E/F  98  90  98  98  komut  209/ 747  yon    +66  (ROTADAN KOPUK)
   +2124 ms SOL      D/C/E/F  98  10  98  98  komut  209/ 747  yon    +68  (ROTADAN KOPUK)
   +2134 ms SOL_BIT  D/C/E/F  98   0  98  98  komut  920/-500  yon    +71  (ROTADAN KOPUK)
   +2144 ms T        D/C/E/F  98   5  98  98  komut  920/-500  yon    +73  (ROTADAN KOPUK)
   +2154 ms T        D/C/E/F  98  99  98  99  komut  920/-500  yon    +75  (ROTADAN KOPUK)
   +2164 ms T        D/C/E/F  99  99  99  99  komut  920/-500  yon    +77  (ROTADAN KOPUK)
   +2175 ms T        D/C/E/F  99  99  98  99  komut  920/-500  yon    +79  (ROTADAN KOPUK)
   +2185 ms T        D/C/E/F  98  99  99  98  komut  920/-300  yon    +81  (ROTADAN KOPUK)
   +2195 ms T        D/C/E/F  98  98  38  98  komut  920/   0  yon    +82  (ROTADAN KOPUK)
   +2206 ms T        D/C/E/F  98  98   9  98  komut  692/ 451  yon    +83  (ROTADAN KOPUK)
   +2217 ms T        D/C/E/F  98  98  11  99  komut  418/ 785  yon    +83  (ROTADAN KOPUK)
   +2230 ms T        D/C/E/F  99  99  48  99  komut  411/ 852  yon    +82  (ROTADAN KOPUK)
   +2240 ms T        D/C/E/F  99  99  99  99  komut  430/ 870  yon    +80  (ROTADAN KOPUK)
   +2252 ms T        D/C/E/F  98  99  98  98  komut  430/ 870  yon    +78  (ROTADAN KOPUK)
   +2265 ms T        D/C/E/F  98  10  98  98  komut  430/ 870  yon    +75  (ROTADAN KOPUK)
   +2279 ms T        D/C/E/F  98   0  98  98  komut  430/ 870  yon    +73  (ROTADAN KOPUK)
   +2289 ms T        D/C/E/F  99  30  99  99  komut  430/ 870  yon    +71  (ROTADAN KOPUK)
   +2299 ms T        D/C/E/F  99  99  99  99  komut  430/ 870  yon    +69  (ROTADAN KOPUK)
   +2309 ms T        D/C/E/F  99  99  99  99  komut  430/ 870  yon    +68  (ROTADAN KOPUK)
   +2322 ms SOL_BAS  D/C/E/F   5  98  98  98  komut  209/ 747  yon    +66  (ROTADAN KOPUK)
   +2333 ms SOL      D/C/E/F   0  98  98  98  komut  209/ 747  yon    +64  (ROTADAN KOPUK)
   +2343 ms SOL      D/C/E/F   3  98  98  98  komut  209/ 747  yon    +63  (ROTADAN KOPUK)
   +2354 ms SOL      D/C/E/F  72  98  98  99  komut  209/ 747  yon    +62  (ROTADAN KOPUK)
   +2365 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +61  (ROTADAN KOPUK)
   +2377 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +61  (ROTADAN KOPUK)
   +2387 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +61  (ROTADAN KOPUK)
   +2398 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +61  (ROTADAN KOPUK)
   +2411 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +62  (ROTADAN KOPUK)
   +2422 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +63  (ROTADAN KOPUK)
   +2433 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +64  (ROTADAN KOPUK)
   +2444 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +66  (ROTADAN KOPUK)
   +2455 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +68  (ROTADAN KOPUK)
   +2467 ms SOL      D/C/E/F  98  99  98  98  komut  209/ 747  yon    +70  (ROTADAN KOPUK)
   +2478 ms SOL      D/C/E/F  30  99  99  98  komut  209/ 747  yon    +72  (ROTADAN KOPUK)
   +2490 ms SOL      D/C/E/F   0  98  98  98  komut  209/ 747  yon    +74  (ROTADAN KOPUK)
   +2501 ms SOL      D/C/E/F   0  98  98  98  komut  209/ 747  yon    +76  (ROTADAN KOPUK)
   +2512 ms SOL      D/C/E/F  30  98  98  98  komut  209/ 747  yon    +78  (ROTADAN KOPUK)
   +2524 ms SOL      D/C/E/F  99  98  98  98  komut  209/ 747  yon    +80  (ROTADAN KOPUK)
   +2534 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +83  (ROTADAN KOPUK)
   +2544 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +85  (ROTADAN KOPUK)
   +2550 ms SOL      D/C/E/F  98  32  98  98  komut  209/ 747  yon    +86  (ROTADAN KOPUK)
   +2561 ms SOL_BIT  D/C/E/F  98   0  98  98  komut  920/-500  yon    +89 rota    +90 hata   -1  rota  3712 mm
   +2571 ms T        D/C/E/F  98  22  98  98  komut  920/-500  yon    +91 rota    +90 hata   +1  rota  3715 mm
   +2581 ms T        D/C/E/F  99  99  98  98  komut  920/-500  yon    +93 rota    +90 hata   +3  rota  3719 mm
   +2592 ms T        D/C/E/F  98  98  98  98  komut  920/-500  yon    +96 rota    +90 hata   +6  rota  3723 mm
   +2603 ms T        D/C/E/F  98  98  17  98  komut  920/-300  yon    +98 rota    +90 hata   +7  rota  3726 mm
   +2615 ms T        D/C/E/F  98  98   0  98  komut  792/ 351  yon    +99 rota    +90 hata   +9  rota  3729 mm
   +2627 ms T        D/C/E/F  98  97   2  98  komut  797/ 406  yon   +101 rota    +91 hata  +10  rota  3733 mm
   +2640 ms T        D/C/E/F  98  97  12  98  komut  536/ 727  yon   +101 rota    +90 hata  +10  rota  3737 mm
```

### 2. TERS_DONUS + FAZLA_YOL, ROTADAN_KOPMA  (4.43 - 8.47 sn)
Yer: rota 4416 mm: onceki eleman 22 R90C (40 mm geride), sonraki 21 L90C (136 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -86 derece farkli
- geri girdigi yer: rota 4160 mm, eleman 23 X'den 412 mm sonra (robot arada 296 mm yol gitti)
- robot SAG dondu (-72 derece, 494 ms); burada beklenen eleman 21 L90C (+87 derece)
- donusu tetikleyen okuma D/C/E/F = 98/98/98/5
- olaydan once cizgi: -121 ms robotun SAGINDA 16 mm, -110 ms robotun SAGINDA 16 mm, -33 ms robotun SAGINDA 16 mm, -21 ms robotun SAGINDA 16 mm, -10 ms robotun SAGINDA 19 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -110 ms T        D/C/E/F  98  99  21  99  komut -500/ 920  yon     -7 rota     +0 hata   -7  rota  4381 mm
     -99 ms T        D/C/E/F  98  99  97  99  komut -500/ 920  yon     -9 rota     +1 hata  -11  rota  4387 mm
     -89 ms T        D/C/E/F  98  99  99  99  komut -500/ 920  yon    -12 rota     +1 hata  -12  rota  4390 mm
     -79 ms T        D/C/E/F  98  99  99  99  komut -300/ 920  yon    -13 rota     +0 hata  -14  rota  4392 mm
     -68 ms T        D/C/E/F  98  99  99  99  komut    0/ 920  yon    -14 rota     -0 hata  -14  rota  4395 mm
     -56 ms T        D/C/E/F  98  99  99  99  komut  645/ 498  yon    -15 rota     -0 hata  -15  rota  4398 mm
     -44 ms T        D/C/E/F  98  99  99  99  komut  822/ 381  yon    -14 rota     +0 hata  -14  rota  4402 mm
     -33 ms T        D/C/E/F  98  99  52  99  komut  852/ 411  yon    -13 rota     +0 hata  -13  rota  4407 mm
     -21 ms T        D/C/E/F  98  99   0  99  komut  870/ 430  yon    -10 rota     -0 hata  -10  rota  4411 mm
     -10 ms T        D/C/E/F  98  98   8  87  komut 1000/ 250  yon     -8 rota     -0 hata   -8  rota  4414 mm
      +0 ms SAG_BAS  D/C/E/F  98  98  98   5  komut  747/ 209  yon     -6 rota     +0 hata   -6  rota  4416 mm
     +11 ms SAG      D/C/E/F  98  98  99   0  komut  747/ 209  yon     -4 rota     +1 hata   -5  rota  4420 mm
     +22 ms SAG      D/C/E/F  98  99  99  39  komut  747/ 209  yon     -1 rota     +1 hata   -2  rota  4426 mm
     +34 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon     +1 rota     +0 hata   +0  rota  4433 mm
     +46 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon     +2 rota     +1 hata   +1  rota  4436 mm
     +56 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon     +3 rota     +1 hata   +3  rota  4440 mm
     +67 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon     +4 rota     +1 hata   +4  rota  4445 mm
     +79 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon     +5 rota     +1 hata   +4  rota  4449 mm
     +90 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon     +5 rota     +1 hata   +4  rota  4452 mm
    +102 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon     +5 rota     +1 hata   +4  rota  4456 mm
    +112 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon     +4 rota     +1 hata   +3  rota  4461 mm
    +122 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon     +3 rota     +1 hata   +3  rota  4463 mm
    +133 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon     +2 rota     +1 hata   +1  rota  4468 mm
    +145 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon     +0 rota     +1 hata   -1  rota  4471 mm
    +156 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon     -1 rota     +1 hata   -2  rota  4475 mm
    +166 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon     -3 rota     +1 hata   -4  rota  4478 mm
    +177 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon     -5 rota     +1 hata   -6  rota  4482 mm
    +188 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon     -7 rota     +1 hata   -8  rota  4486 mm
    +199 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -10 rota     +1 hata  -11  rota  4490 mm
    +210 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -12 rota     +0 hata  -13  rota  4493 mm
    +222 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -15 rota     +1 hata  -16  rota  4498 mm
    +232 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -17 rota     +1 hata  -18  rota  4502 mm
    +244 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -20 rota     +1 hata  -21  rota  4506 mm
    +256 ms SAG      D/C/E/F  98  99  98  99  komut  747/ 209  yon    -22 rota     +1 hata  -23  rota  4509 mm
    +267 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -25 rota     +1 hata  -26  rota  4514 mm
    +278 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -28 rota     +1 hata  -29  rota  4518 mm
    +289 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon    -30 rota     -0 hata  -30  rota  4518 mm
    +301 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -33 rota     -4 hata  -29  rota  4510 mm
    +312 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon    -36  (ROTADAN KOPUK)
    +322 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon    -38  (ROTADAN KOPUK)
    +332 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -41  (ROTADAN KOPUK)
    +343 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -43  (ROTADAN KOPUK)
    +354 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -46  (ROTADAN KOPUK)
    +379 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -48  (ROTADAN KOPUK)
    +389 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -53  (ROTADAN KOPUK)
    +400 ms SAG      D/C/E/F  98  98  98  99  komut  747/ 209  yon    -56  (ROTADAN KOPUK)
    +410 ms SAG      D/C/E/F  98  98  98  53  komut  747/ 209  yon    -58  (ROTADAN KOPUK)
    +421 ms SAG      D/C/E/F  98  98  98   2  komut  747/ 209  yon    -61  (ROTADAN KOPUK)
    +434 ms SAG      D/C/E/F  98  98  99   0  komut  747/ 209  yon    -64  (ROTADAN KOPUK)
    +446 ms SAG      D/C/E/F  98  98  99   2  komut  747/ 209  yon    -66  (ROTADAN KOPUK)
    +457 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon    -69  (ROTADAN KOPUK)
    +469 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon    -72  (ROTADAN KOPUK)
    +481 ms SAG      D/C/E/F  98  99  17  99  komut  747/ 209  yon    -75  (ROTADAN KOPUK)
    +483 ms SAG      D/C/E/F  98  99  17  99  komut  747/ 209  yon    -75  (ROTADAN KOPUK)
    +494 ms SAG_BIT  D/C/E/F  98  99   0  99  komut -500/ 920  yon    -78  (ROTADAN KOPUK)
    +505 ms T        D/C/E/F  99  99   2  99  komut -500/ 920  yon    -80  (ROTADAN KOPUK)
    +516 ms T        D/C/E/F  99  99  97  99  komut -500/ 920  yon    -83  (ROTADAN KOPUK)
    +526 ms T        D/C/E/F  99  99  99  99  komut -500/ 920  yon    -85  (ROTADAN KOPUK)
    +536 ms T        D/C/E/F  99  95  99  99  komut -500/ 920  yon    -87  (ROTADAN KOPUK)
    +548 ms T        D/C/E/F  99  13  99  99  komut    0/ 920  yon    -89  (ROTADAN KOPUK)
    +558 ms T        D/C/E/F  99   2  99  99  komut  394/ 749  yon    -89  (ROTADAN KOPUK)
    +571 ms T        D/C/E/F  99   2  99  99  komut  723/ 480  yon    -89  (ROTADAN KOPUK)
    +582 ms T        D/C/E/F  99   5  99  99  komut  852/ 411  yon    -89  (ROTADAN KOPUK)
    +592 ms T        D/C/E/F  99  67  99  99  komut  870/ 430  yon    -87  (ROTADAN KOPUK)
    +605 ms T        D/C/E/F  99  99  99  99  komut  870/ 430  yon    -85  (ROTADAN KOPUK)
    +617 ms T        D/C/E/F  99  99  99  99  komut  870/ 430  yon    -82  (ROTADAN KOPUK)
    +630 ms T        D/C/E/F  99  99   0  99  komut  870/ 430  yon    -80  (ROTADAN KOPUK)
    +643 ms T        D/C/E/F  99  99   1  99  komut  870/ 430  yon    -77  (ROTADAN KOPUK)
    +653 ms T        D/C/E/F  98  99  78  99  komut  870/ 430  yon    -76  (ROTADAN KOPUK)
    +666 ms T        D/C/E/F  98  99  99  99  komut  870/ 430  yon    -74  (ROTADAN KOPUK)
    +678 ms T        D/C/E/F  98  99  98  99  komut  870/ 430  yon    -72  (ROTADAN KOPUK)
    +691 ms T        D/C/E/F  98  99  99  61  komut  895/ 404  yon    -71  (ROTADAN KOPUK)
    +697 ms SAG_BAS  D/C/E/F  98  99  99  10  komut  747/ 209  yon    -71  (ROTADAN KOPUK)
    +708 ms SAG      D/C/E/F  98  99  99   1  komut  747/ 209  yon    -70  (ROTADAN KOPUK)
    +718 ms SAG      D/C/E/F  98  99  99   1  komut  747/ 209  yon    -70  (ROTADAN KOPUK)
    +730 ms SAG      D/C/E/F  98  99  99   5  komut  747/ 209  yon    -70  (ROTADAN KOPUK)
    +742 ms SAG      D/C/E/F  98  99  99  22  komut  747/ 209  yon    -70  (ROTADAN KOPUK)
    +753 ms SAG      D/C/E/F  98  99  99  33  komut  747/ 209  yon    -71  (ROTADAN KOPUK)
    +763 ms SAG      D/C/E/F  98  99  99  30  komut  747/ 209  yon    -71  (ROTADAN KOPUK)
    +775 ms SAG      D/C/E/F  98  99  99   2  komut  747/ 209  yon    -73  (ROTADAN KOPUK)
    +787 ms SAG      D/C/E/F  98  99  99   0  komut  747/ 209  yon    -75 rota    -89 hata  +14  rota  4135 mm
    +797 ms SAG      D/C/E/F  99  99  99   0  komut  747/ 209  yon    -76 rota    -89 hata  +13  rota  4131 mm
    +810 ms SAG      D/C/E/F  99  99  99   7  komut  747/ 209  yon    -78 rota    -89 hata  +11  rota  4127 mm
    +822 ms SAG      D/C/E/F  99  99  99  69  komut  747/ 209  yon    -80 rota    -89 hata   +9  rota  4122 mm
    +834 ms SAG      D/C/E/F  99  99  99  99  komut  747/ 209  yon    -83 rota    -89 hata   +6  rota  4116 mm
    +845 ms SAG      D/C/E/F  99  99  99  99  komut  747/ 209  yon    -85 rota    -89 hata   +4  rota  4112 mm
    +855 ms SAG      D/C/E/F  99  99  11  99  komut  747/ 209  yon    -87 rota    -89 hata   +1  rota  4107 mm
    +857 ms SAG      D/C/E/F  99  99  11  99  komut  747/ 209  yon    -87 rota    -89 hata   +1  rota  4107 mm
    +868 ms SAG_BIT  D/C/E/F  99  99   0  99  komut -500/ 920  yon    -90 rota    -89 hata   -2  rota  4102 mm
    +878 ms T        D/C/E/F  99  99  16  99  komut -500/ 920  yon    -92 rota    -89 hata   -4  rota  4099 mm
    +888 ms T        D/C/E/F  99  99  99  99  komut -500/ 920  yon    -95 rota    -89 hata   -6  rota  4096 mm
    +898 ms T        D/C/E/F  99  99  99  99  komut -300/ 920  yon    -97 rota    -89 hata   -8  rota  4093 mm
    +909 ms T        D/C/E/F  99   4  99  99  komut    0/ 920  yon    -99 rota    -89 hata  -10  rota  4090 mm
    +919 ms T        D/C/E/F  99   4  99  99  komut  351/ 792  yon   -101 rota    -89 hata  -12  rota  4087 mm
    +931 ms T        D/C/E/F  99  23  99  99  komut  381/ 822  yon   -102 rota    -90 hata  -13  rota  4084 mm
    +944 ms T        D/C/E/F  99  80  99  99  komut  605/ 658  yon   -103 rota    -89 hata  -14  rota  4078 mm
    +954 ms T        D/C/E/F  99  96  99  99  komut  852/ 411  yon   -103 rota    -89 hata  -14  rota  4075 mm
    +966 ms T        D/C/E/F  99  74  99  99  komut  870/ 430  yon   -102 rota    -89 hata  -13  rota  4070 mm
    +978 ms T        D/C/E/F  99  22  99  99  komut  870/ 430  yon   -100 rota    -89 hata  -11  rota  4066 mm
    +991 ms T        D/C/E/F  99   1  99  99  komut  870/ 430  yon    -98 rota    -89 hata   -9  rota  4059 mm
   +1003 ms T        D/C/E/F  99  17  99  99  komut  870/ 430  yon    -96 rota    -89 hata   -7  rota  4054 mm
   +1016 ms T        D/C/E/F  99  97  99  99  komut  870/ 430  yon    -94 rota    -89 hata   -5  rota  4049 mm
   +1028 ms T        D/C/E/F  99  99  99  99  komut  870/ 430  yon    -92 rota    -89 hata   -4  rota  4043 mm
   +1041 ms T        D/C/E/F  99  99  99  99  komut  870/ 430  yon    -91 rota    -89 hata   -2  rota  4036 mm
   +1053 ms T        D/C/E/F  99  99  99  99  komut  870/ 430  yon    -90 rota    -89 hata   -1  rota  4030 mm
   +1066 ms T        D/C/E/F  99  99  80  99  komut  756/ 543  yon    -89 rota    -89 hata   -0  rota  4024 mm
   +1078 ms T        D/C/E/F  99  99  41  99  komut  769/ 530  yon    -89 rota    -89 hata   +0  rota  4017 mm
   +1091 ms T        D/C/E/F  99  99  32  99  komut  728/ 571  yon    -89 rota    -89 hata   +0  rota  4013 mm
   +1104 ms T        D/C/E/F  99  99  25  99  komut  657/ 642  yon    -89 rota    -89 hata   +0  rota  4006 mm
   +1117 ms T        D/C/E/F  99  99  34  99  komut  635/ 664  yon    -89 rota    -89 hata   -0  rota  4001 mm
   +1129 ms T        D/C/E/F  99  99  49  99  komut  563/ 736  yon    -90 rota    -89 hata   -1  rota  3995 mm
   +1139 ms T        D/C/E/F  99  99  74  99  komut  505/ 794  yon    -90 rota    -89 hata   -1  rota  3991 mm
   +1149 ms T        D/C/E/F  99  99  99  99  komut  452/ 847  yon    -91 rota    -89 hata   -2  rota  3986 mm
   +1159 ms T        D/C/E/F  99  99  99  99  komut  453/ 846  yon    -91 rota    -89 hata   -3  rota  3981 mm
   +1172 ms T        D/C/E/F  99  99  99  99  komut  458/ 841  yon    -92 rota    -89 hata   -3  rota  3977 mm
   +1185 ms T        D/C/E/F  99  99  99  99  komut  478/ 821  yon    -93 rota    -89 hata   -4  rota  3968 mm
   +1197 ms T        D/C/E/F  99  99  99  99  komut  538/ 761  yon    -94 rota    -89 hata   -5  rota  3963 mm
   +1211 ms T        D/C/E/F  99  99  99  99  komut  613/ 686  yon    -94 rota    -89 hata   -5  rota  3955 mm
   +1223 ms T        D/C/E/F  99  99  99  99  komut  663/ 636  yon    -94 rota    -89 hata   -5  rota  3948 mm
   +1236 ms T        D/C/E/F  99  99  99  99  komut  731/ 568  yon    -94 rota    -89 hata   -5  rota  3942 mm
   +1246 ms T        D/C/E/F  99  99  99  99  komut  765/ 534  yon    -94 rota    -89 hata   -5  rota  3937 mm
   +1258 ms T        D/C/E/F  99  99  99  99  komut  789/ 510  yon    -93 rota    -89 hata   -5  rota  3931 mm
   +1272 ms T        D/C/E/F  99  99  99  99  komut  809/ 490  yon    -93 rota    -89 hata   -4  rota  3925 mm
   +1282 ms T        D/C/E/F  99  99  99  99  komut  792/ 507  yon    -92 rota    -89 hata   -3  rota  3919 mm
   +1294 ms T        D/C/E/F  99  99  99  99  komut  784/ 515  yon    -91 rota    -89 hata   -3  rota  3911 mm
   +1307 ms T        D/C/E/F  99  99  99  99  komut  760/ 539  yon    -91 rota    -89 hata   -2  rota  3904 mm
   +1320 ms T        D/C/E/F  99  99  99  99  komut  718/ 581  yon    -90 rota    -89 hata   -2  rota  3894 mm
   +1344 ms T        D/C/E/F  99  99  99  99  komut  691/ 608  yon    -90 rota    -89 hata   -2  rota  3890 mm
   +1354 ms T        D/C/E/F  99  99  99  99  komut  609/ 690  yon    -90 rota    -89 hata   -2  rota  3876 mm
   +1367 ms T        D/C/E/F  99  99  99  99  komut  558/ 741  yon    -90 rota    -89 hata   -2  rota  3869 mm
   +1379 ms T        D/C/E/F  99  99  99  99  komut  554/ 745  yon    -91 rota    -89 hata   -2  rota  3861 mm
   +1389 ms T        D/C/E/F  99  99  99  99  komut  532/ 767  yon    -91 rota    -89 hata   -2  rota  3856 mm
   +1402 ms T        D/C/E/F  99  99  99  99  komut  536/ 763  yon    -92 rota    -89 hata   -3  rota  3848 mm
   +1414 ms T        D/C/E/F  99  99  99  99  komut  518/ 781  yon    -92 rota    -89 hata   -4  rota  3840 mm
   +1427 ms T        D/C/E/F  99  99  99  99  komut  528/ 771  yon    -93 rota    -89 hata   -4  rota  3834 mm
   +1437 ms T        D/C/E/F  99  99  99  99  komut  528/ 771  yon    -93 rota    -89 hata   -5  rota  3828 mm
   +1450 ms T        D/C/E/F  99  99  99  99  komut  544/ 755  yon    -94 rota    -89 hata   -5  rota  3819 mm
   +1462 ms T        D/C/E/F  99  99  99  99  komut  570/ 729  yon    -94 rota    -89 hata   -5  rota  3812 mm
   +1475 ms T        D/C/E/F  99  99  99  99  komut  594/ 705  yon    -95 rota    -89 hata   -6  rota  3802 mm
   +1485 ms T        D/C/E/F  99  99  99  99  komut  635/ 664  yon    -95 rota    -89 hata   -6  rota  3798 mm
   +1498 ms T        D/C/E/F  99  99  99  99  komut  683/ 616  yon    -95 rota    -89 hata   -6  rota  3790 mm
   +1511 ms T        D/C/E/F  99  99  99  99  komut  712/ 587  yon    -94 rota    -89 hata   -6  rota  3783 mm
   +1523 ms T        D/C/E/F  99  99  99  99  komut  740/ 559  yon    -94 rota    -89 hata   -6  rota  3776 mm
   +1536 ms T        D/C/E/F  99  99  99  99  komut  764/ 535  yon    -94 rota    -89 hata   -5  rota  3770 mm
   +1548 ms T        D/C/E/F  99  99  99  99  komut  763/ 536  yon    -93 rota    -89 hata   -5  rota  3763 mm
   +1561 ms T        D/C/E/F  99  99  99  99  komut  773/ 526  yon    -93 rota    -89 hata   -4  rota  3756 mm
   +1574 ms T        D/C/E/F  99  99  99  99  komut  764/ 535  yon    -92 rota    -89 hata   -4  rota  3749 mm
   +1587 ms T        D/C/E/F  99  99  99  99  komut  749/ 550  yon    -92 rota    -89 hata   -3  rota  3741 mm
   +1598 ms T        D/C/E/F  99  99  99  99  komut  741/ 558  yon    -91 rota    -89 hata   -3  rota  3733 mm
   +1608 ms T        D/C/E/F  99  99  99  99  komut  721/ 578  yon    -91 rota    -89 hata   -2  rota  3727 mm
   +1621 ms T        D/C/E/F  99  99  99  99  komut  685/ 614  yon    -91 rota    -88 hata   -2  rota  3718 mm
   +1633 ms T        D/C/E/F  99  99  99  99  komut  654/ 645  yon    -91 rota    -88 hata   -2  rota  3711 mm
   +1646 ms T        D/C/E/F  99  61  99  99  komut  547/ 752  yon    -91 rota    -88 hata   -2  rota  3703 mm
   +1658 ms T        D/C/E/F  99   3  99  99  komut  467/ 832  yon    -91 rota    -88 hata   -2  rota  3697 mm
   +1670 ms T        D/C/E/F  99   7  99  99  komut  461/ 838  yon    -91 rota    -89 hata   -3  rota  3690 mm
   +1681 ms T        D/C/E/F  99  88  99  99  komut  557/ 742  yon    -91 rota    -88 hata   -3  rota  3684 mm
   +1693 ms SOL_BAS  D/C/E/F   4  99  99  99  komut  209/ 747  yon    -92 rota    -88 hata   -3  rota  3676 mm
   +1704 ms SOL      D/C/E/F   2  99  99  99  komut  209/ 747  yon    -92 rota    -88 hata   -4  rota  3669 mm
   +1715 ms SOL      D/C/E/F  63  99  99  99  komut  209/ 747  yon    -93 rota    -88 hata   -4  rota  3663 mm
   +1726 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -93 rota    -88 hata   -5  rota  3656 mm
   +1738 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -93 rota    -88 hata   -5  rota  3650 mm
   +1748 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -93 rota    -89 hata   -5  rota  3644 mm
   +1759 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -93 rota    -88 hata   -5  rota  3640 mm
   +1770 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -92 rota    -89 hata   -4  rota  3635 mm
   +1781 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -91 rota    -88 hata   -3  rota  3631 mm
   +1792 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -90 rota    -88 hata   -2  rota  3626 mm
   +1802 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -89 rota    -89 hata   +0  rota  3621 mm
   +1812 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -87 rota    -88 hata   +1  rota  3618 mm
   +1823 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -85 rota    -88 hata   +3  rota  3612 mm
   +1834 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -82 rota    -88 hata   +6  rota  3606 mm
   +1847 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -79 rota    -88 hata   +9  rota  3601 mm
   +1859 ms SOL      D/C/E/F  99  99  98  99  komut  209/ 747  yon    -76 rota    -87 hata  +12  rota  3596 mm
   +1870 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -73 rota    -87 hata  +14  rota  3592 mm
   +1881 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -70 rota    -86 hata  +17  rota  3589 mm
   +1893 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -67 rota    -87 hata  +20  rota  3584 mm
   +1904 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -64 rota    -88 hata  +24  rota  3579 mm
   +1914 ms SOL      D/C/E/F  99  98  98  99  komut  209/ 747  yon    -61 rota    -87 hata  +26  rota  3576 mm
   +1926 ms SOL      D/C/E/F  99  98  99  99  komut  209/ 747  yon    -58 rota    -87 hata  +29  rota  3572 mm
   +1936 ms SOL      D/C/E/F  99  98  99  99  komut  209/ 747  yon    -54 rota    -85 hata  +31  rota  3555 mm
   +1948 ms SOL      D/C/E/F  98  98  99  99  komut  209/ 747  yon    -51 rota    -80 hata  +29  rota  3530 mm
   +1960 ms SOL      D/C/E/F  98  98  99  99  komut  209/ 747  yon    -48  (ROTADAN KOPUK)
   +1970 ms SOL      D/C/E/F  98  98  99  99  komut  209/ 747  yon    -46  (ROTADAN KOPUK)
   +1983 ms SOL      D/C/E/F  98  98  99  99  komut  209/ 747  yon    -43  (ROTADAN KOPUK)
   +1993 ms SOL      D/C/E/F  81  98  99  99  komut  209/ 747  yon    -40  (ROTADAN KOPUK)
   +2004 ms SOL      D/C/E/F  13  98  99  99  komut  209/ 747  yon    -37  (ROTADAN KOPUK)
   +2014 ms SOL      D/C/E/F   2  98  99  99  komut  209/ 747  yon    -35  (ROTADAN KOPUK)
   +2025 ms SOL      D/C/E/F   2  98  99  99  komut  209/ 747  yon    -33  (ROTADAN KOPUK)
   +2035 ms SOL      D/C/E/F  23  99  99  99  komut  209/ 747  yon    -30  (ROTADAN KOPUK)
   +2046 ms SOL      D/C/E/F  98  99  99  99  komut  209/ 747  yon    -28  (ROTADAN KOPUK)
   +2058 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -25  (ROTADAN KOPUK)
   +2070 ms SOL      D/C/E/F  99  32  98  99  komut  209/ 747  yon    -22  (ROTADAN KOPUK)
   +2072 ms SOL      D/C/E/F  99  32  98  99  komut  209/ 747  yon    -22  (ROTADAN KOPUK)
   +2083 ms SOL_BIT  D/C/E/F  99   4  99  99  komut  920/-500  yon    -19  (ROTADAN KOPUK)
   +2094 ms T        D/C/E/F  99  68  99  99  komut  920/-500  yon    -16  (ROTADAN KOPUK)
   +2104 ms T        D/C/E/F  99  99  98  99  komut  920/-500  yon    -13  (ROTADAN KOPUK)
   +2114 ms T        D/C/E/F  99  99  98  99  komut  920/-500  yon    -11  (ROTADAN KOPUK)
   +2125 ms T        D/C/E/F  99  99  98  99  komut  920/-500  yon     -9  (ROTADAN KOPUK)
   +2135 ms T        D/C/E/F  99  99  98  99  komut  920/-300  yon     -7  (ROTADAN KOPUK)
   +2147 ms T        D/C/E/F  98  99  98  99  komut  920/   0  yon     -6  (ROTADAN KOPUK)
   +2158 ms T        D/C/E/F  98  99  99  99  komut  506/ 637  yon     -5  (ROTADAN KOPUK)
   +2169 ms T        D/C/E/F  98  99  99  99  komut  381/ 822  yon     -5  (ROTADAN KOPUK)
   +2181 ms T        D/C/E/F  98  99  99  99  komut  411/ 852  yon     -7  (ROTADAN KOPUK)
   +2193 ms T        D/C/E/F  98  99  99  99  komut  430/ 870  yon     -9  (ROTADAN KOPUK)
   +2203 ms T        D/C/E/F  98  99  99  99  komut  430/ 870  yon    -11  (ROTADAN KOPUK)
   +2215 ms T        D/C/E/F  98  99  99  99  komut  430/ 870  yon    -14  (ROTADAN KOPUK)
   +2228 ms T        D/C/E/F  99  99  99  99  komut  430/ 870  yon    -17  (ROTADAN KOPUK)
   +2240 ms T        D/C/E/F  99  99  99  99  komut  430/ 870  yon    -19  (ROTADAN KOPUK)
   +2253 ms T        D/C/E/F  99  99  99  99  komut  430/ 870  yon    -21  (ROTADAN KOPUK)
   +2266 ms T        D/C/E/F  99  99  99  99  komut  430/ 870  yon    -23  (ROTADAN KOPUK)
   +2279 ms SOL_BAS  D/C/E/F   3  99  98  99  komut  209/ 747  yon    -25  (ROTADAN KOPUK)
   +2305 ms SOL      D/C/E/F  38  99  99  99  komut  209/ 747  yon    -27  (ROTADAN KOPUK)
   +2316 ms SOL      D/C/E/F  99  99  98  99  komut  209/ 747  yon    -27 rota     +3 hata  -30  rota  2655 mm
   +2329 ms SOL      D/C/E/F  99  99  98  99  komut  209/ 747  yon    -27 rota     +2 hata  -30  rota  2650 mm
   +2342 ms SOL      D/C/E/F  99  99  98  99  komut  209/ 747  yon    -27 rota     +2 hata  -29  rota  2645 mm
   +2352 ms SOL      D/C/E/F  99  99  98  99  komut  209/ 747  yon    -26 rota     +2 hata  -28  rota  2641 mm
   +2364 ms SOL      D/C/E/F  99  99  98  99  komut  209/ 747  yon    -25 rota     +2 hata  -27  rota  2638 mm
   +2377 ms SOL      D/C/E/F  99  99  98  99  komut  209/ 747  yon    -24 rota     +2 hata  -25  rota  2633 mm
   +2388 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -22 rota     +2 hata  -24  rota  2629 mm
   +2400 ms SOL      D/C/E/F  38  99  99  99  komut  209/ 747  yon    -20 rota     +2 hata  -21  rota  2624 mm
   +2412 ms SOL      D/C/E/F   3  99  99  99  komut  209/ 747  yon    -18 rota     +1 hata  -19  rota  2619 mm
   +2424 ms SOL      D/C/E/F   2  99  99  99  komut  209/ 747  yon    -15 rota     +2 hata  -17  rota  2615 mm
   +2435 ms SOL      D/C/E/F  95  99  99  99  komut  209/ 747  yon    -13 rota     +2 hata  -15  rota  2611 mm
   +2447 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    -10 rota     +1 hata  -11  rota  2605 mm
   +2457 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     -8 rota     +1 hata   -9  rota  2602 mm
   +2468 ms SOL      D/C/E/F  99  97  99  99  komut  209/ 747  yon     -6 rota     +2 hata   -8  rota  2599 mm
   +2474 ms SOL      D/C/E/F  99   5  99  99  komut  209/ 747  yon     -5 rota     +1 hata   -5  rota  2595 mm
   +2485 ms SOL_BIT  D/C/E/F  99   3  99  99  komut  920/-500  yon     -2 rota     +2 hata   -4  rota  2592 mm
   +2495 ms T        D/C/E/F  99  65  99  99  komut  920/-500  yon     +0 rota     +2 hata   -2  rota  2589 mm
   +2505 ms T        D/C/E/F  99  99  99  99  komut  920/-500  yon     +2 rota     +2 hata   +1  rota  2585 mm
   +2516 ms T        D/C/E/F  99  99  99  99  komut  920/-500  yon     +5 rota     +1 hata   +4  rota  2579 mm
   +2526 ms T        D/C/E/F  99  99  14  99  komut  920/-300  yon     +7 rota     +2 hata   +5  rota  2576 mm
   +2537 ms T        D/C/E/F  99  99   4  99  komut  920/   0  yon     +9 rota     +3 hata   +6  rota  2574 mm
   +2549 ms T        D/C/E/F  99  99   7  99  komut  792/ 351  yon    +10 rota     +3 hata   +7  rota  2571 mm
   +2562 ms T        D/C/E/F  98  99  41  99  komut  601/ 602  yon    +11 rota     +2 hata   +9  rota  2567 mm
   +2575 ms T        D/C/E/F  98  99  99  99  komut  411/ 852  yon    +10 rota     +2 hata   +8  rota  2563 mm
   +2587 ms T        D/C/E/F  97  99  98  99  komut  430/ 870  yon     +9 rota     +2 hata   +7  rota  2557 mm
   +2597 ms T        D/C/E/F  92  99  98  98  komut  430/ 870  yon     +7 rota     +2 hata   +6  rota  2552 mm
   +2610 ms T        D/C/E/F  98  99  98  98  komut  430/ 870  yon     +5 rota     +2 hata   +4  rota  2548 mm
   +2623 ms T        D/C/E/F  98  99  98  98  komut  430/ 870  yon     +3 rota     +2 hata   +2  rota  2543 mm
   +2636 ms T        D/C/E/F  98  99  99  99  komut  430/ 870  yon     +1 rota     +1 hata   +0  rota  2539 mm
   +2650 ms T        D/C/E/F  98  99  99  99  komut  430/ 870  yon     -0 rota     +2 hata   -2  rota  2531 mm
   +2662 ms T        D/C/E/F  98  99  99  98  komut  430/ 870  yon     -2 rota     +2 hata   -4  rota  2523 mm
   +2672 ms T        D/C/E/F  98  99  99  98  komut  430/ 870  yon     -3 rota     +2 hata   -5  rota  2518 mm
   +2685 ms T        D/C/E/F  98  99  99  99  komut  503/ 796  yon     -4 rota     +2 hata   -6  rota  2512 mm
   +2698 ms T        D/C/E/F  99  99  99  99  komut  535/ 764  yon     -5 rota     +2 hata   -7  rota  2504 mm
   +2711 ms T        D/C/E/F  99  99  99  99  komut  573/ 726  yon     -5 rota     +2 hata   -7  rota  2499 mm
   +2724 ms T        D/C/E/F  98  99  99  99  komut  637/ 662  yon     -5 rota     +2 hata   -7  rota  2493 mm
   +2736 ms T        D/C/E/F  98  99  99  99  komut  704/ 595  yon     -5 rota     +2 hata   -7  rota  2487 mm
   +2748 ms T        D/C/E/F  99  99  99  99  komut  754/ 545  yon     -5 rota     +2 hata   -7  rota  2482 mm
   +2759 ms T        D/C/E/F  99  25  99  99  komut  715/ 584  yon     -5 rota     +2 hata   -7  rota  2478 mm
   +2772 ms T        D/C/E/F  99   3  99  99  komut  706/ 593  yon     -4 rota     +2 hata   -6  rota  2470 mm
   +2785 ms T        D/C/E/F  98   3  99  99  komut  703/ 596  yon     -3 rota     +2 hata   -5  rota  2465 mm
   +2797 ms T        D/C/E/F  98   4  99  99  komut  678/ 621  yon     -2 rota     +2 hata   -4  rota  2457 mm
   +2808 ms T        D/C/E/F  98   7  99  99  komut  649/ 650  yon     -2 rota     +2 hata   -4  rota  2452 mm
   +2821 ms T        D/C/E/F  98  12  99  99  komut  613/ 686  yon     -1 rota     +2 hata   -4  rota  2445 mm
   +2834 ms T        D/C/E/F  98  16  99  98  komut  571/ 728  yon     -1 rota     +2 hata   -3  rota  2438 mm
   +2844 ms T        D/C/E/F  98  16  98  98  komut  545/ 754  yon     -1 rota     +2 hata   -3  rota  2434 mm
   +2857 ms T        D/C/E/F  98  11  99  98  komut  508/ 791  yon     -1 rota     +2 hata   -4  rota  2426 mm
   +2867 ms T        D/C/E/F  98   8  99  99  komut  522/ 777  yon     -1 rota     +2 hata   -4  rota  2421 mm
   +2878 ms T        D/C/E/F  98   6  99  99  komut  504/ 795  yon     -2 rota     +2 hata   -4  rota  2416 mm
   +2890 ms T        D/C/E/F  98   5  99  99  komut  538/ 761  yon     -2 rota     +2 hata   -4  rota  2410 mm
   +2900 ms T        D/C/E/F  98   4  99  99  komut  550/ 749  yon     -2 rota     +2 hata   -4  rota  2406 mm
   +2913 ms T        D/C/E/F  98   4  99  99  komut  590/ 709  yon     -2 rota     +2 hata   -4  rota  2397 mm
   +2924 ms T        D/C/E/F  99   4  99  99  komut  622/ 677  yon     -1 rota     +2 hata   -4  rota  2391 mm
   +2937 ms T        D/C/E/F  99   5  99  99  komut  624/ 675  yon     -1 rota     +2 hata   -3  rota  2385 mm
   +2950 ms T        D/C/E/F  99  77  99  99  komut  762/ 537  yon     -1 rota     +2 hata   -3  rota  2376 mm
   +2962 ms T        D/C/E/F  99  99  99  99  komut  797/ 502  yon     -0 rota     +2 hata   -2  rota  2369 mm
   +2975 ms T        D/C/E/F  99  99  99  99  komut  802/ 497  yon     +0 rota     +2 hata   -2  rota  2363 mm
   +2989 ms T        D/C/E/F  99  99  99  99  komut  801/ 498  yon     +1 rota     +2 hata   -1  rota  2354 mm
   +3002 ms T        D/C/E/F  99  99  99  99  komut  785/ 514  yon     +2 rota     +2 hata   -0  rota  2346 mm
   +3012 ms T        D/C/E/F  98  99  99  99  komut  773/ 526  yon     +2 rota     +2 hata   +0  rota  2340 mm
   +3024 ms T        D/C/E/F  98  99  99  99  komut  731/ 568  yon     +3 rota     +2 hata   +1  rota  2332 mm
   +3037 ms T        D/C/E/F  98  99  99  99  komut  703/ 596  yon     +3 rota     +2 hata   +1  rota  2323 mm
   +3050 ms T        D/C/E/F  98  99  99  99  komut  647/ 652  yon     +3 rota     +2 hata   +1  rota  2316 mm
   +3063 ms T        D/C/E/F  98  99  99  99  komut  619/ 680  yon     +3 rota     +2 hata   +1  rota  2308 mm
   +3076 ms T        D/C/E/F  98  99  99  99  komut  591/ 708  yon     +3 rota     +2 hata   +1  rota  2302 mm
   +3089 ms T        D/C/E/F  98  99  99  99  komut  569/ 730  yon     +3 rota     +2 hata   +1  rota  2293 mm
   +3101 ms T        D/C/E/F  98  99  99  99  komut  556/ 743  yon     +2 rota     +2 hata   +0  rota  2287 mm
   +3114 ms T        D/C/E/F  98  99  99  99  komut  563/ 736  yon     +2 rota     +2 hata   -0  rota  2277 mm
   +3126 ms T        D/C/E/F  98  99  99  99  komut  546/ 753  yon     +2 rota     +2 hata   -1  rota  2271 mm
   +3138 ms T        D/C/E/F  98  99  99  99  komut  562/ 737  yon     +1 rota     +2 hata   -1  rota  2263 mm
   +3151 ms T        D/C/E/F  99  99  99  99  komut  546/ 753  yon     +1 rota     +2 hata   -1  rota  2256 mm
   +3164 ms T        D/C/E/F  99 100  99  99  komut  554/ 745  yon     +0 rota     +2 hata   -2  rota  2247 mm
   +3176 ms T        D/C/E/F  99  88  99  99  komut  544/ 755  yon     -0 rota     +2 hata   -2  rota  2240 mm
   +3186 ms T        D/C/E/F  99  59  99  99  komut  514/ 785  yon     -0 rota     +2 hata   -3  rota  2234 mm
   +3198 ms T        D/C/E/F  99   1  99  99  komut  480/ 819  yon     -1 rota     +2 hata   -3  rota  2224 mm
   +3209 ms T        D/C/E/F  99   0  99  99  komut  506/ 793  yon     -1 rota     +2 hata   -3  rota  2219 mm
   +3222 ms T        D/C/E/F  99   2  99  99  komut  577/ 722  yon     -1 rota     +2 hata   -3  rota  2212 mm
   +3244 ms T        D/C/E/F  99  99  99  99  komut  799/ 500  yon     -0 rota     +2 hata   -3  rota  2199 mm
   +3256 ms T        D/C/E/F  99  99  99  99  komut  819/ 480  yon     +0 rota     +2 hata   -2  rota  2192 mm
   +3265 ms SOL_BAS  D/C/E/F  34  99  99  99  komut  209/ 747  yon     +1 rota     +2 hata   -2  rota  2186 mm
   +3276 ms SOL      D/C/E/F   1  99  99  99  komut  209/ 747  yon     +2 rota     +2 hata   -1  rota  2179 mm
   +3287 ms SOL      D/C/E/F   0  99  99  99  komut  209/ 747  yon     +2 rota     +2 hata   -0  rota  2173 mm
   +3297 ms SOL      D/C/E/F  22  99  99  99  komut  209/ 747  yon     +3 rota     +2 hata   +1  rota  2167 mm
   +3307 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +4 rota     +2 hata   +2  rota  2161 mm
   +3317 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +5 rota     +2 hata   +2  rota  2157 mm
   +3328 ms SOL      D/C/E/F  98  99  99  99  komut  209/ 747  yon     +6 rota     +2 hata   +3  rota  2151 mm
   +3340 ms SOL      D/C/E/F  98  99  99  99  komut  209/ 747  yon     +7 rota     +2 hata   +4  rota  2146 mm
   +3351 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon     +8 rota     +3 hata   +6  rota  2140 mm
   +3363 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +10 rota     +2 hata   +8  rota  2132 mm
   +3374 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +11 rota     +2 hata   +9  rota  2128 mm
   +3385 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +13 rota     +2 hata  +11  rota  2123 mm
   +3395 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +15 rota     +2 hata  +13  rota  2118 mm
   +3407 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +18 rota     +2 hata  +15  rota  2111 mm
   +3418 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +20 rota     +2 hata  +18  rota  2106 mm
   +3429 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +23 rota     +2 hata  +20  rota  2101 mm
   +3439 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +25 rota     +2 hata  +23  rota  2096 mm
   +3449 ms SOL      D/C/E/F  99  99  99  99  komut  209/ 747  yon    +28 rota     +1 hata  +27  rota  2092 mm
   +3462 ms SOL      D/C/E/F  98  98  99  99  komut  209/ 747  yon    +31 rota     +1 hata  +30  rota  2067 mm
   +3472 ms SOL      D/C/E/F  98  98  99  99  komut  209/ 747  yon    +34 rota     +2 hata  +31  rota  2003 mm
   +3482 ms SOL      D/C/E/F  98  98  99  99  komut  209/ 747  yon    +36  (ROTADAN KOPUK)
   +3492 ms SOL      D/C/E/F  98  98  98  99  komut  209/ 747  yon    +39  (ROTADAN KOPUK)
   +3503 ms SOL      D/C/E/F  98  98  98  99  komut  209/ 747  yon    +42  (ROTADAN KOPUK)
   +3516 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +46  (ROTADAN KOPUK)
   +3527 ms SOL      D/C/E/F  73  98  98  98  komut  209/ 747  yon    +49  (ROTADAN KOPUK)
   +3540 ms SOL      D/C/E/F   4  98  98  98  komut  209/ 747  yon    +52  (ROTADAN KOPUK)
   +3550 ms SOL      D/C/E/F   3  98  98  98  komut  209/ 747  yon    +55  (ROTADAN KOPUK)
   +3561 ms SOL      D/C/E/F  23  98  98  98  komut  209/ 747  yon    +58  (ROTADAN KOPUK)
   +3572 ms SOL      D/C/E/F  99  98  98  98  komut  209/ 747  yon    +61  (ROTADAN KOPUK)
   +3583 ms SOL      D/C/E/F  98  91  98  98  komut  209/ 747  yon    +64  (ROTADAN KOPUK)
   +3591 ms SOL      D/C/E/F  98  10  98  98  komut  209/ 747  yon    +65  (ROTADAN KOPUK)
   +3601 ms SOL_BIT  D/C/E/F  98   3  98  98  komut  920/-500  yon    +69  (ROTADAN KOPUK)
   +3612 ms T        D/C/E/F  98   6  98  98  komut  920/-500  yon    +71  (ROTADAN KOPUK)
   +3622 ms T        D/C/E/F  98  83  98  98  komut  920/-500  yon    +73  (ROTADAN KOPUK)
   +3632 ms T        D/C/E/F  98  99  98  98  komut  920/-500  yon    +75  (ROTADAN KOPUK)
   +3644 ms T        D/C/E/F  98  98  98  98  komut  920/-500  yon    +77  (ROTADAN KOPUK)
   +3654 ms T        D/C/E/F  98  98  93  98  komut  920/-300  yon    +79  (ROTADAN KOPUK)
   +3665 ms T        D/C/E/F  98  98  62  98  komut  920/   0  yon    +80  (ROTADAN KOPUK)
   +3676 ms T        D/C/E/F  98  98  70  98  komut  503/ 640  yon    +80  (ROTADAN KOPUK)
   +3688 ms T        D/C/E/F  98  98  99  98  komut  381/ 822  yon    +79  (ROTADAN KOPUK)
   +3701 ms T        D/C/E/F  98  98  98  98  komut  411/ 852  yon    +78  (ROTADAN KOPUK)
   +3713 ms T        D/C/E/F  98  98  98  98  komut  430/ 870  yon    +75  (ROTADAN KOPUK)
   +3723 ms T        D/C/E/F  98   6  98  98  komut  430/ 870  yon    +73  (ROTADAN KOPUK)
   +3733 ms T        D/C/E/F  98   5  98  98  komut  430/ 870  yon    +71 rota     +9 hata  +62  rota    42 mm
   +3746 ms T        D/C/E/F  98  85  98  98  komut  430/ 870  yon    +68 rota    +10 hata  +58  rota    45 mm
   +3759 ms T        D/C/E/F  98  98  98  98  komut  430/ 870  yon    +66 rota    +21 hata  +45  rota    54 mm
   +3772 ms SOL_BAS  D/C/E/F   3  98  98  98  komut  209/ 747  yon    +63 rota    +31 hata  +32  rota    61 mm
   +3784 ms SOL      D/C/E/F   3  98  97  98  komut  209/ 747  yon    +61 rota    +41 hata  +20  rota    67 mm
   +3796 ms SOL      D/C/E/F  51  98  97  98  komut  209/ 747  yon    +60 rota    +50 hata  +10  rota    72 mm
   +3806 ms SOL      D/C/E/F  98  98  97  98  komut  209/ 747  yon    +59 rota    +57 hata   +2  rota    76 mm
   +3818 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +58 rota    +64 hata   -6  rota    80 mm
   +3829 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +58 rota    +64 hata   -6  rota    80 mm
   +3842 ms SOL      D/C/E/F  98  98  97  98  komut  209/ 747  yon    +58 rota    +64 hata   -6  rota    80 mm
   +3854 ms SOL      D/C/E/F  98  98  97  98  komut  209/ 747  yon    +58 rota    +64 hata   -6  rota    80 mm
   +3865 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +59 rota    +64 hata   -5  rota    80 mm
   +3876 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +60 rota    +64 hata   -3  rota    80 mm
   +3887 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +62 rota    +64 hata   -2  rota    80 mm
   +3897 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +63 rota    +63 hata   +0  rota    80 mm
   +3908 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +66 rota    +64 hata   +1  rota    80 mm
   +3919 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +68 rota    +70 hata   -2  rota    84 mm
   +3931 ms SOL      D/C/E/F  88  98  98  98  komut  209/ 747  yon    +70 rota    +75 hata   -5  rota    87 mm
   +3943 ms SOL      D/C/E/F   6  98  98  98  komut  209/ 747  yon    +73 rota    +76 hata   -3  rota    88 mm
   +3953 ms SOL      D/C/E/F   2  98  98  98  komut  209/ 747  yon    +75 rota    +77 hata   -2  rota    89 mm
   +3964 ms SOL      D/C/E/F   8  98  97  98  komut  209/ 747  yon    +77 rota    +80 hata   -3  rota    91 mm
   +3974 ms SOL      D/C/E/F  97  98  97  98  komut  209/ 747  yon    +80 rota    +84 hata   -4  rota    95 mm
   +3985 ms SOL      D/C/E/F  98  98  97  98  komut  209/ 747  yon    +82 rota    +86 hata   -4  rota    99 mm
   +3994 ms SOL      D/C/E/F  98  46  98  98  komut  209/ 747  yon    +84 rota    +88 hata   -4  rota   102 mm
   +4005 ms SOL_BIT  D/C/E/F  98   4  98  98  komut  920/-500  yon    +87 rota    +90 hata   -3  rota   106 mm
   +4015 ms T        D/C/E/F  98   7  98  98  komut  920/-500  yon    +89 rota    +91 hata   -2  rota   110 mm
   +4025 ms T        D/C/E/F  98  28  98  98  komut  920/-500  yon    +91 rota    +92 hata   -0  rota   113 mm
   +4035 ms T        D/C/E/F  98  73  98  98  komut  920/-500  yon    +94 rota    +92 hata   +2  rota   117 mm
   +4046 ms T        D/C/E/F  98  99  96  98  komut  920/-300  yon    +96 rota    +92 hata   +4  rota   120 mm
   +4056 ms T        D/C/E/F  98  99  97  98  komut  920/   0  yon    +97 rota    +93 hata   +4  rota   122 mm
   +4066 ms T        D/C/E/F  98  99  98  98  komut  920/   0  yon    +98 rota    +93 hata   +6  rota   125 mm
   +4076 ms T        D/C/E/F  98  98  98  98  komut  589/ 554  yon    +99 rota    +93 hata   +6  rota   127 mm
   +4088 ms T        D/C/E/F  98  66  98  98  komut  381/ 822  yon    +99 rota    +93 hata   +6  rota   132 mm
```

### 3. ROTADAN_KOPMA  (11.45 - 17.30 sn)
Yer: rota 855 mm: onceki eleman 32 R90S (171 mm geride), sonraki 31 L90S (145 mm ileride)
- ROBOT ROTADAN KOPTU: robot 2848 mm sonra rotaya yakin bir yerden geri girdi
- kopus aninda robotun yonu rotadan -40 derece farkli
- geri girdigi yer: rota 3792 mm, eleman 23 X'den 44 mm sonra (robot arada 2848 mm yol gitti)
- olaydan once cizgi: -68 ms robotun SAGINDA 48 mm, -57 ms robotun SAGINDA 48 mm, -45 ms robotun SAGINDA 48 mm, -34 ms robotun SAGINDA 48 mm, -10 ms robotun SAGINDA 16 mm
- olaydan onceki 9 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -114 ms SAG      D/C/E/F  98  98  98  98  komut  747/ 209  yon    +32 rota    +48 hata  -17  rota   818 mm
    -102 ms SAG      D/C/E/F  98  98  98  98  komut  747/ 209  yon    +30 rota    +48 hata  -18  rota   821 mm
     -92 ms SAG      D/C/E/F  98  98  98  98  komut  747/ 209  yon    +28 rota    +48 hata  -20  rota   824 mm
     -80 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon    +26 rota    +48 hata  -22  rota   828 mm
     -68 ms SAG      D/C/E/F  98  98  99  54  komut  747/ 209  yon    +23 rota    +48 hata  -24  rota   833 mm
     -57 ms SAG      D/C/E/F  98  98  99   2  komut  747/ 209  yon    +21 rota    +48 hata  -27  rota   837 mm
     -45 ms SAG      D/C/E/F  98  98  99   0  komut  747/ 209  yon    +19 rota    +48 hata  -29  rota   841 mm
     -34 ms SAG      D/C/E/F  98  99  99  61  komut  747/ 209  yon    +16 rota    +48 hata  -32  rota   847 mm
     -22 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    +14 rota    +46 hata  -32  rota   850 mm
     -10 ms SAG      D/C/E/F  98  99  61  99  komut  747/ 209  yon    +11 rota    +43 hata  -32  rota   855 mm
      +0 ms SAG      D/C/E/F  98  99   1  99  komut  747/ 209  yon     +9  (ROTADAN KOPUK)
      +2 ms SAG      D/C/E/F  98  99   1  99  komut  747/ 209  yon     +9  (ROTADAN KOPUK)
     +13 ms SAG_BIT  D/C/E/F  98  99   0  99  komut -500/ 920  yon     +5  (ROTADAN KOPUK)
     +24 ms T        D/C/E/F  98  99  70  99  komut -500/ 920  yon     +3  (ROTADAN KOPUK)
     +35 ms T        D/C/E/F  98  99  99  99  komut -500/ 920  yon     +0  (ROTADAN KOPUK)
     +45 ms T        D/C/E/F  98  71  99  99  komut -500/ 920  yon     -2  (ROTADAN KOPUK)
     +56 ms T        D/C/E/F  99   1  99  99  komut -300/ 920  yon     -4  (ROTADAN KOPUK)
     +66 ms T        D/C/E/F  99   1  99  99  komut    0/ 920  yon     -6  (ROTADAN KOPUK)
     +77 ms T        D/C/E/F  99  14  99  99  komut  367/ 776  yon     -7  (ROTADAN KOPUK)
     +90 ms T        D/C/E/F  99  53  99  99  komut  676/ 527  yon     -7  (ROTADAN KOPUK)
    +102 ms T        D/C/E/F  99  55  99  99  komut  852/ 411  yon     -6  (ROTADAN KOPUK)
    +114 ms T        D/C/E/F  99   4  99  99  komut  870/ 430  yon     -5  (ROTADAN KOPUK)
    +125 ms T        D/C/E/F  99   3  99  99  komut  870/ 430  yon     -3  (ROTADAN KOPUK)
    +136 ms T        D/C/E/F  99   7  99  99  komut  870/ 430  yon     -1  (ROTADAN KOPUK)
    +146 ms T        D/C/E/F  99  82  99  99  komut  870/ 430  yon     +1  (ROTADAN KOPUK)
    +173 ms T        D/C/E/F  99  99  99  99  komut  870/ 430  yon     +3  (ROTADAN KOPUK)
    +185 ms T        D/C/E/F  98  99  74  99  komut  870/ 430  yon     +6  (ROTADAN KOPUK)
    +197 ms T        D/C/E/F  98  99   2  99  komut  870/ 430  yon     +8  (ROTADAN KOPUK)
    +210 ms T        D/C/E/F  98  99   3  99  komut  870/ 430  yon     +9  (ROTADAN KOPUK)
    +220 ms T        D/C/E/F  98  98   1  99  komut  865/ 434  yon     +9  (ROTADAN KOPUK)
    +230 ms T        D/C/E/F  98  98   2  99  komut  828/ 471  yon    +10  (ROTADAN KOPUK)
    +243 ms SOL_BAS  D/C/E/F  11   0   3  99  komut  119/ 747  yon    +10  (ROTADAN KOPUK)
    +256 ms SOL      D/C/E/F   0   0  88  99  komut  119/ 747  yon    +10  (ROTADAN KOPUK)
    +267 ms SOL      D/C/E/F   1  34  99  99  komut  119/ 747  yon     +9  (ROTADAN KOPUK)
    +278 ms SOL      D/C/E/F  99  99  99  99  komut  119/ 747  yon     +9  (ROTADAN KOPUK)
    +290 ms SOL      D/C/E/F  98  99  99  99  komut  119/ 747  yon     +8  (ROTADAN KOPUK)
    +300 ms SOL      D/C/E/F  98  99  99  99  komut  119/ 747  yon     +8  (ROTADAN KOPUK)
    +311 ms SOL      D/C/E/F  98  99  98  99  komut  119/ 747  yon     +7  (ROTADAN KOPUK)
    +325 ms SOL      D/C/E/F  98  99  98  99  komut  119/ 747  yon     +7  (ROTADAN KOPUK)
    +337 ms SOL      D/C/E/F  98  99  99  99  komut  119/ 747  yon     +7  (ROTADAN KOPUK)
    +347 ms SOL      D/C/E/F  98  99  98  99  komut  119/ 747  yon     +7  (ROTADAN KOPUK)
    +359 ms SOL      D/C/E/F  98  98  98  99  komut  119/ 747  yon     +8  (ROTADAN KOPUK)
    +371 ms SOL      D/C/E/F  98  98  98  99  komut  119/ 747  yon     +9  (ROTADAN KOPUK)
    +381 ms SOL      D/C/E/F  98  99  98  99  komut  119/ 747  yon    +11  (ROTADAN KOPUK)
    +391 ms SOL      D/C/E/F  98  99  99  99  komut  119/ 747  yon    +12  (ROTADAN KOPUK)
    +401 ms SOL      D/C/E/F  98  99  99  99  komut  119/ 747  yon    +15  (ROTADAN KOPUK)
    +412 ms SOL      D/C/E/F  98  99  99  99  komut  119/ 747  yon    +17  (ROTADAN KOPUK)
    +424 ms SOL      D/C/E/F  98  98  99  99  komut  119/ 747  yon    +21  (ROTADAN KOPUK)
    +435 ms SOL      D/C/E/F  98  99  99  99  komut  119/ 747  yon    +24  (ROTADAN KOPUK)
    +446 ms SOL      D/C/E/F  98  99  99  99  komut  119/ 747  yon    +27  (ROTADAN KOPUK)
    +459 ms SOL      D/C/E/F  98  99  99  99  komut  119/ 747  yon    +31  (ROTADAN KOPUK)
    +469 ms SOL      D/C/E/F  98  99  98  99  komut  119/ 747  yon    +34  (ROTADAN KOPUK)
    +480 ms SOL      D/C/E/F  98  98  98  99  komut  119/ 747  yon    +38  (ROTADAN KOPUK)
    +491 ms SOL      D/C/E/F  98  98  98  99  komut  119/ 747  yon    +41  (ROTADAN KOPUK)
    +503 ms SOL      D/C/E/F  99  99  98  99  komut  119/ 747  yon    +45  (ROTADAN KOPUK)
    +516 ms SOL      D/C/E/F  98  98  98  99  komut  119/ 747  yon    +48  (ROTADAN KOPUK)
    +528 ms SOL      D/C/E/F  92  98  97  98  komut  119/ 747  yon    +52  (ROTADAN KOPUK)
    +539 ms SOL      D/C/E/F   1  98  97  98  komut  119/ 747  yon    +56  (ROTADAN KOPUK)
    +549 ms SOL      D/C/E/F   0  98  98  98  komut  119/ 747  yon    +58  (ROTADAN KOPUK)
    +560 ms SOL      D/C/E/F  99  98  98  98  komut  119/ 747  yon    +61  (ROTADAN KOPUK)
    +572 ms SOL      D/C/E/F  98  98  97  98  komut  119/ 747  yon    +64  (ROTADAN KOPUK)
    +582 ms SOL      D/C/E/F  98  97  97  98  komut  119/ 747  yon    +67  (ROTADAN KOPUK)
    +587 ms SOL      D/C/E/F  98   9  97  98  komut  119/ 747  yon    +68  (ROTADAN KOPUK)
    +598 ms SOL_BIT  D/C/E/F  98   0  97  98  komut  920/-500  yon    +71  (ROTADAN KOPUK)
    +609 ms T        D/C/E/F  98   2  97  98  komut  920/-500  yon    +73  (ROTADAN KOPUK)
    +621 ms T        D/C/E/F  98  81  98  98  komut  920/-500  yon    +76  (ROTADAN KOPUK)
    +632 ms T        D/C/E/F  98  98  98  98  komut  920/-500  yon    +78  (ROTADAN KOPUK)
    +645 ms T        D/C/E/F  98  98  80  98  komut  920/-500  yon    +80  (ROTADAN KOPUK)
    +656 ms T        D/C/E/F  98  98  34  98  komut  920/   0  yon    +81  (ROTADAN KOPUK)
    +667 ms T        D/C/E/F  98  98  17  98  komut  637/ 506  yon    +82  (ROTADAN KOPUK)
    +680 ms T        D/C/E/F  98  98  33  98  komut  381/ 822  yon    +82  (ROTADAN KOPUK)
    +692 ms T        D/C/E/F  98  98  83  98  komut  411/ 852  yon    +80  (ROTADAN KOPUK)
    +705 ms T        D/C/E/F  98  98  98  98  komut  430/ 870  yon    +78  (ROTADAN KOPUK)
    +715 ms T        D/C/E/F  98  90  98  98  komut  430/ 870  yon    +76  (ROTADAN KOPUK)
    +728 ms T        D/C/E/F  98   0  98  98  komut  430/ 870  yon    +73  (ROTADAN KOPUK)
    +741 ms T        D/C/E/F  98  67  98  98  komut  430/ 870  yon    +71  (ROTADAN KOPUK)
    +753 ms T        D/C/E/F  98  98  97  98  komut  430/ 870  yon    +68  (ROTADAN KOPUK)
    +766 ms T        D/C/E/F  98  98  97  98  komut  430/ 870  yon    +67  (ROTADAN KOPUK)
    +776 ms T        D/C/E/F  49  98  97  98  komut  278/1000  yon    +65  (ROTADAN KOPUK)
    +781 ms SOL_BAS  D/C/E/F   0  98  97  98  komut  209/ 747  yon    +65  (ROTADAN KOPUK)
    +791 ms SOL      D/C/E/F   0  98  97  98  komut  209/ 747  yon    +64  (ROTADAN KOPUK)
    +803 ms SOL      D/C/E/F   3  98  97  98  komut  209/ 747  yon    +63  (ROTADAN KOPUK)
    +813 ms SOL      D/C/E/F  52  98  97  98  komut  209/ 747  yon    +62  (ROTADAN KOPUK)
    +825 ms SOL      D/C/E/F  98  98  97  98  komut  209/ 747  yon    +62  (ROTADAN KOPUK)
    +837 ms SOL      D/C/E/F  98  98  97  98  komut  209/ 747  yon    +62  (ROTADAN KOPUK)
    +848 ms SOL      D/C/E/F  98  98  97  98  komut  209/ 747  yon    +62  (ROTADAN KOPUK)
    +860 ms SOL      D/C/E/F  98  98  97  97  komut  209/ 747  yon    +63  (ROTADAN KOPUK)
    +872 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +64  (ROTADAN KOPUK)
    +882 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +65  (ROTADAN KOPUK)
    +892 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +66  (ROTADAN KOPUK)
    +904 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +68  (ROTADAN KOPUK)
    +916 ms SOL      D/C/E/F  91  98  98  98  komut  209/ 747  yon    +70  (ROTADAN KOPUK)
    +927 ms SOL      D/C/E/F  29  98  98  98  komut  209/ 747  yon    +73  (ROTADAN KOPUK)
    +938 ms SOL      D/C/E/F   0  98  98  98  komut  209/ 747  yon    +75  (ROTADAN KOPUK)
    +949 ms SOL      D/C/E/F  44  98  98  98  komut  209/ 747  yon    +77  (ROTADAN KOPUK)
    +961 ms SOL      D/C/E/F  99  98  98  98  komut  209/ 747  yon    +80  (ROTADAN KOPUK)
    +972 ms SOL      D/C/E/F  98  98  98  98  komut  209/ 747  yon    +83  (ROTADAN KOPUK)
    +982 ms SOL      D/C/E/F  98  87  98  98  komut  209/ 747  yon    +85  (ROTADAN KOPUK)
    +988 ms SOL      D/C/E/F  98   1  98  98  komut  209/ 747  yon    +86  (ROTADAN KOPUK)
   +1000 ms SOL_BIT  D/C/E/F  98   0  98  98  komut  920/-500  yon    +90  (ROTADAN KOPUK)
   +1011 ms T        D/C/E/F  98  97  98  98  komut  920/-500  yon    +92  (ROTADAN KOPUK)
   +1022 ms T        D/C/E/F  98  98  98  98  komut  920/-500  yon    +95  (ROTADAN KOPUK)
   +1032 ms T        D/C/E/F  98  98  87  98  komut  920/-500  yon    +97  (ROTADAN KOPUK)
   +1044 ms T        D/C/E/F  98  98   0  98  komut  920/-300  yon   +100  (ROTADAN KOPUK)
   +1055 ms T        D/C/E/F  98  98   0  98  komut  792/ 351  yon   +101  (ROTADAN KOPUK)
   +1068 ms T        D/C/E/F  97  98  99  98  komut  730/ 473  yon   +103  (ROTADAN KOPUK)
   +1081 ms T        D/C/E/F  97  98  98  98  komut  468/ 795  yon   +103  (ROTADAN KOPUK)
   +1091 ms T        D/C/E/F  98  98  98  98  komut  430/ 870  yon   +102  (ROTADAN KOPUK)
   +1101 ms T        D/C/E/F  98  98  93  98  komut  430/ 870  yon   +101  (ROTADAN KOPUK)
   +1113 ms T        D/C/E/F  98  98  19  98  komut  430/ 870  yon    +99  (ROTADAN KOPUK)
   +1125 ms T        D/C/E/F  98  98   0  98  komut  430/ 870  yon    +97  (ROTADAN KOPUK)
   +1138 ms T        D/C/E/F  98  98  12  98  komut  430/ 870  yon    +95  (ROTADAN KOPUK)
   +1151 ms T        D/C/E/F  98  98  86  98  komut  430/ 870  yon    +93  (ROTADAN KOPUK)
   +1173 ms T        D/C/E/F  98  98  99  98  komut  430/ 870  yon    +92  (ROTADAN KOPUK)
   +1183 ms T        D/C/E/F  98  98  98  98  komut  430/ 870  yon    +90  (ROTADAN KOPUK)
   +1196 ms T        D/C/E/F  98  98  98  98  komut  558/ 741  yon    +89  (ROTADAN KOPUK)
   +1208 ms T        D/C/E/F  98  98  98  98  komut  597/ 702  yon    +88  (ROTADAN KOPUK)
   +1221 ms T        D/C/E/F  98  81  98  98  komut  619/ 680  yon    +88  (ROTADAN KOPUK)
   +1233 ms T        D/C/E/F  98  51  98  98  komut  640/ 659  yon    +88  (ROTADAN KOPUK)
   +1243 ms T        D/C/E/F  98  48  98  98  komut  662/ 637  yon    +88  (ROTADAN KOPUK)
   +1255 ms T        D/C/E/F  98  57  97  98  komut  732/ 567  yon    +89  (ROTADAN KOPUK)
   +1268 ms T        D/C/E/F  98  75  98  98  komut  776/ 523  yon    +89  (ROTADAN KOPUK)
   +1281 ms T        D/C/E/F  98  98  97  98  komut  814/ 485  yon    +90  (ROTADAN KOPUK)
   +1293 ms T        D/C/E/F  98  98  97  98  komut  800/ 499  yon    +91  (ROTADAN KOPUK)
   +1305 ms T        D/C/E/F  98  98  97  98  komut  742/ 557  yon    +92  (ROTADAN KOPUK)
   +1315 ms T        D/C/E/F  98  98  97  98  komut  704/ 595  yon    +92  (ROTADAN KOPUK)
   +1327 ms T        D/C/E/F  98  98  98  98  komut  648/ 651  yon    +92  (ROTADAN KOPUK)
   +1340 ms T        D/C/E/F  98  98  98  98  komut  607/ 692  yon    +92  (ROTADAN KOPUK)
   +1352 ms T        D/C/E/F  98  98  98  97  komut  560/ 739  yon    +92  (ROTADAN KOPUK)
   +1365 ms T        D/C/E/F  98  98  98  97  komut  543/ 756  yon    +91  (ROTADAN KOPUK)
   +1378 ms T        D/C/E/F  98  98  98  98  komut  520/ 779  yon    +91  (ROTADAN KOPUK)
   +1390 ms T        D/C/E/F  98  98  98  98  komut  535/ 764  yon    +90  (ROTADAN KOPUK)
   +1403 ms T        D/C/E/F  98  98  98  98  komut  551/ 748  yon    +89  (ROTADAN KOPUK)
   +1416 ms T        D/C/E/F  98  76  98  98  komut  557/ 742  yon    +89  (ROTADAN KOPUK)
   +1430 ms T        D/C/E/F  98  35  98  98  komut  543/ 756  yon    +89  (ROTADAN KOPUK)
   +1442 ms T        D/C/E/F  98  24  98  98  komut  575/ 724  yon    +89  (ROTADAN KOPUK)
   +1454 ms T        D/C/E/F  98  19  98  98  komut  611/ 688  yon    +89  (ROTADAN KOPUK)
   +1466 ms T        D/C/E/F  97  16  97  98  komut  630/ 669  yon    +89  (ROTADAN KOPUK)
   +1478 ms T        D/C/E/F  97  34  97  98  komut  688/ 611  yon    +89  (ROTADAN KOPUK)
   +1488 ms T        D/C/E/F  97  49  97  98  komut  726/ 573  yon    +90  (ROTADAN KOPUK)
   +1500 ms T        D/C/E/F  97  67  97  98  komut  752/ 547  yon    +90  (ROTADAN KOPUK)
   +1510 ms T        D/C/E/F  97  90  97  98  komut  781/ 518  yon    +91  (ROTADAN KOPUK)
   +1523 ms T        D/C/E/F  98  98  97  98  komut  783/ 516  yon    +92  (ROTADAN KOPUK)
   +1537 ms T        D/C/E/F  98  98  98  98  komut  787/ 512  yon    +92  (ROTADAN KOPUK)
   +1549 ms T        D/C/E/F  98  98  98  98  komut  769/ 530  yon    +93  (ROTADAN KOPUK)
   +1562 ms T        D/C/E/F  98  98  97  98  komut  739/ 560  yon    +93  (ROTADAN KOPUK)
   +1575 ms T        D/C/E/F  98  98  98  98  komut  696/ 603  yon    +94  (ROTADAN KOPUK)
   +1587 ms T        D/C/E/F  98  98  98  98  komut  668/ 631  yon    +94  (ROTADAN KOPUK)
   +1600 ms T        D/C/E/F  98  98  98  98  komut  611/ 688  yon    +94  (ROTADAN KOPUK)
   +1612 ms T        D/C/E/F  98  98  98  98  komut  601/ 698  yon    +94  (ROTADAN KOPUK)
   +1622 ms T        D/C/E/F  98  98  98  98  komut  578/ 721  yon    +93  (ROTADAN KOPUK)
   +1635 ms T        D/C/E/F  98  98  98  98  komut  560/ 739  yon    +93  (ROTADAN KOPUK)
   +1645 ms T        D/C/E/F  98  98  98  98  komut  567/ 732  yon    +93  (ROTADAN KOPUK)
   +1657 ms T        D/C/E/F  98  98  98  98  komut  560/ 739  yon    +92  (ROTADAN KOPUK)
   +1669 ms T        D/C/E/F  98  98  98  98  komut  566/ 733  yon    +92  (ROTADAN KOPUK)
   +1682 ms T        D/C/E/F  98  98  98  98  komut  568/ 731  yon    +92  (ROTADAN KOPUK)
   +1695 ms T        D/C/E/F  98  98  98  98  komut  580/ 719  yon    +91  (ROTADAN KOPUK)
   +1707 ms T        D/C/E/F  98  98  98  98  komut  592/ 707  yon    +91  (ROTADAN KOPUK)
   +1719 ms T        D/C/E/F  97  98  98  98  komut  608/ 691  yon    +91  (ROTADAN KOPUK)
   +1732 ms T        D/C/E/F  97  98  97  98  komut  636/ 663  yon    +91  (ROTADAN KOPUK)
   +1745 ms T        D/C/E/F  98  85  97  98  komut  648/ 651  yon    +91  (ROTADAN KOPUK)
   +1758 ms T        D/C/E/F  98  88  98  98  komut  687/ 612  yon    +91  (ROTADAN KOPUK)
   +1771 ms T        D/C/E/F  98  95  97  98  komut  718/ 581  yon    +91  (ROTADAN KOPUK)
   +1782 ms T        D/C/E/F  98  99  97  98  komut  735/ 564  yon    +91  (ROTADAN KOPUK)
   +1796 ms T        D/C/E/F  98  98  97  98  komut  739/ 560  yon    +92  (ROTADAN KOPUK)
   +1809 ms T        D/C/E/F  98  98  98  98  komut  755/ 544  yon    +92  (ROTADAN KOPUK)
   +1822 ms T        D/C/E/F  98  98  97  98  komut  741/ 558  yon    +93  (ROTADAN KOPUK)
   +1831 ms SOL_BAS  D/C/E/F  18  18  97  97  komut  119/ 747  yon    +93  (ROTADAN KOPUK)
   +1842 ms SOL      D/C/E/F   3   3  97  97  komut  119/ 747  yon    +93  (ROTADAN KOPUK)
   +1853 ms SOL      D/C/E/F   8  25  97  97  komut  119/ 747  yon    +93  (ROTADAN KOPUK)
   +1863 ms SOL      D/C/E/F  99  98  97  98  komut  119/ 747  yon    +94  (ROTADAN KOPUK)
   +1875 ms SOL      D/C/E/F  97  97  97  98  komut  119/ 747  yon    +94  (ROTADAN KOPUK)
   +1885 ms SOL      D/C/E/F  97  97  97  98  komut  119/ 747  yon    +94  (ROTADAN KOPUK)
   +1897 ms SOL      D/C/E/F  97  97  97  98  komut  119/ 747  yon    +94  (ROTADAN KOPUK)
   +1909 ms SOL      D/C/E/F  97  97  97  98  komut  119/ 747  yon    +95  (ROTADAN KOPUK)
   +1921 ms SOL      D/C/E/F  97  97  97  98  komut  119/ 747  yon    +95  (ROTADAN KOPUK)
   +1934 ms SOL      D/C/E/F  97  97  97  98  komut  119/ 747  yon    +96  (ROTADAN KOPUK)
   +1945 ms SOL      D/C/E/F  97  97  97  97  komut  119/ 747  yon    +97  (ROTADAN KOPUK)
   +1956 ms SOL      D/C/E/F  97  97  96  97  komut  119/ 747  yon    +99  (ROTADAN KOPUK)
   +1970 ms SOL      D/C/E/F  97  97  97  97  komut  119/ 747  yon   +101  (ROTADAN KOPUK)
   +1982 ms SOL      D/C/E/F  97  97  96  97  komut  119/ 747  yon   +104  (ROTADAN KOPUK)
   +1996 ms SOL      D/C/E/F  97  97  96  97  komut  119/ 747  yon   +107  (ROTADAN KOPUK)
   +2007 ms SOL      D/C/E/F  97  97  96  97  komut  119/ 747  yon   +111  (ROTADAN KOPUK)
   +2019 ms SOL      D/C/E/F  97  97  96  97  komut  119/ 747  yon   +114  (ROTADAN KOPUK)
   +2029 ms SOL      D/C/E/F  98  97  96  97  komut  119/ 747  yon   +117  (ROTADAN KOPUK)
   +2039 ms SOL      D/C/E/F  98  97  96  97  komut  119/ 747  yon   +121  (ROTADAN KOPUK)
   +2051 ms SOL      D/C/E/F  98  98  97  97  komut  119/ 747  yon   +125  (ROTADAN KOPUK)
   +2062 ms SOL      D/C/E/F  98  98  97  97  komut  119/ 747  yon   +128  (ROTADAN KOPUK)
   +2075 ms SOL      D/C/E/F  98  98  97  97  komut  119/ 747  yon   +132  (ROTADAN KOPUK)
   +2085 ms SOL      D/C/E/F  98  98  97  97  komut  119/ 747  yon   +136  (ROTADAN KOPUK)
   +2095 ms SOL      D/C/E/F  98  98  98  97  komut  119/ 747  yon   +139  (ROTADAN KOPUK)
   +2124 ms SOL      D/C/E/F  98  98  98  97  komut  119/ 747  yon   +142  (ROTADAN KOPUK)
   +2134 ms SOL      D/C/E/F  98  98  98  97  komut  119/ 747  yon   +150  (ROTADAN KOPUK)
   +2144 ms SOL      D/C/E/F  98  98  98  97  komut  119/ 747  yon   +153  (ROTADAN KOPUK)
   +2156 ms SOL      D/C/E/F  98  98  98  97  komut  119/ 747  yon   +156  (ROTADAN KOPUK)
   +2167 ms SOL      D/C/E/F  99  98  98  97  komut  119/ 747  yon   +159  (ROTADAN KOPUK)
   +2179 ms SOL      D/C/E/F  99  98  98  97  komut  119/ 747  yon   +162  (ROTADAN KOPUK)
   +2190 ms SOL      D/C/E/F  99  98  98  97  komut  119/ 747  yon   +164  (ROTADAN KOPUK)
   +2200 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +167  (ROTADAN KOPUK)
   +2211 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +169  (ROTADAN KOPUK)
   +2222 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +171  (ROTADAN KOPUK)
   +2233 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +174  (ROTADAN KOPUK)
   +2243 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +176  (ROTADAN KOPUK)
   +2254 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +179  (ROTADAN KOPUK)
   +2264 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +181  (ROTADAN KOPUK)
   +2275 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +184  (ROTADAN KOPUK)
   +2285 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +186  (ROTADAN KOPUK)
   +2295 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +189  (ROTADAN KOPUK)
   +2305 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +191  (ROTADAN KOPUK)
   +2317 ms SOL      D/C/E/F  99  99  99  97  komut  119/ 747  yon   +194  (ROTADAN KOPUK)
   +2328 ms SOL      D/C/E/F  99  99  99  97  komut  119/ 747  yon   +197  (ROTADAN KOPUK)
   +2340 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +200  (ROTADAN KOPUK)
   +2350 ms SOL      D/C/E/F  99  99  98  97  komut  119/ 747  yon   +203  (ROTADAN KOPUK)
   +2360 ms SOL      D/C/E/F  97  99  98  97  komut  119/ 747  yon   +205  (ROTADAN KOPUK)
   +2373 ms SOL      D/C/E/F   3  99  98  97  komut  119/ 747  yon   +208  (ROTADAN KOPUK)
   +2383 ms SOL      D/C/E/F  63  99  99  97  komut  119/ 747  yon   +212  (ROTADAN KOPUK)
   +2396 ms SOL      D/C/E/F  99  99  99  97  komut  119/ 747  yon   +215  (ROTADAN KOPUK)
   +2407 ms SOL      D/C/E/F  99  99  99  97  komut  119/ 747  yon   +218  (ROTADAN KOPUK)
   +2413 ms SOL      D/C/E/F  99  49  99  98  komut  119/ 747  yon   +220  (ROTADAN KOPUK)
   +2424 ms SOL_BIT  D/C/E/F  99   0  99  98  komut  920/-500  yon   +223  (ROTADAN KOPUK)
   +2435 ms T        D/C/E/F  99  39  98  98  komut  920/-500  yon   +226  (ROTADAN KOPUK)
   +2448 ms T        D/C/E/F  99  99  98  98  komut  920/-500  yon   +230  (ROTADAN KOPUK)
   +2460 ms T        D/C/E/F  99  99   1  98  komut  920/-500  yon   +233  (ROTADAN KOPUK)
   +2470 ms T        D/C/E/F  99  99   2  98  komut  920/-500  yon   +235  (ROTADAN KOPUK)
   +2481 ms T        D/C/E/F  99  99  84  98  komut  920/-300  yon   +237  (ROTADAN KOPUK)
   +2492 ms T        D/C/E/F  99  99  99  98  komut  920/   0  yon   +239  (ROTADAN KOPUK)
   +2504 ms T        D/C/E/F  99  99  98  98  komut  470/ 673  yon   +239  (ROTADAN KOPUK)
   +2517 ms T        D/C/E/F  99  99  98  98  komut  381/ 822  yon   +238  (ROTADAN KOPUK)
   +2529 ms T        D/C/E/F  99  99  96  98  komut  411/ 852  yon   +237  (ROTADAN KOPUK)
   +2542 ms T        D/C/E/F  99  99   1  98  komut  430/ 870  yon   +234  (ROTADAN KOPUK)
   +2554 ms T        D/C/E/F  98  99  23  97  komut  430/ 870  yon   +232  (ROTADAN KOPUK)
   +2564 ms T        D/C/E/F  98  98  99  97  komut  430/ 870  yon   +230  (ROTADAN KOPUK)
   +2577 ms T        D/C/E/F  98  99  99  97  komut  430/ 870  yon   +228  (ROTADAN KOPUK)
   +2587 ms T        D/C/E/F  99  98  99  98  komut  430/ 870  yon   +226  (ROTADAN KOPUK)
   +2600 ms T        D/C/E/F  99  20  99  98  komut  430/ 870  yon   +224  (ROTADAN KOPUK)
   +2613 ms T        D/C/E/F  98   1  99  97  komut  430/ 870  yon   +223  (ROTADAN KOPUK)
   +2625 ms T        D/C/E/F  98   0  98  97  komut  430/ 870  yon   +222  (ROTADAN KOPUK)
   +2638 ms T        D/C/E/F  99  15  99  97  komut  455/ 844  yon   +221  (ROTADAN KOPUK)
   +2648 ms T        D/C/E/F  99  50  99  97  komut  533/ 766  yon   +221  (ROTADAN KOPUK)
   +2658 ms T        D/C/E/F  99  83  98  97  komut  638/ 661  yon   +221  (ROTADAN KOPUK)
   +2670 ms T        D/C/E/F  99  99  98  97  komut  713/ 586  yon   +221  (ROTADAN KOPUK)
   +2683 ms T        D/C/E/F  99  99  98  97  komut  777/ 522  yon   +221  (ROTADAN KOPUK)
   +2695 ms T        D/C/E/F  99  99  98  97  komut  827/ 472  yon   +222  (ROTADAN KOPUK)
   +2709 ms T        D/C/E/F  99  99  98  97  komut  852/ 447  yon   +223  (ROTADAN KOPUK)
   +2722 ms T        D/C/E/F  99  91  98  97  komut  822/ 477  yon   +224  (ROTADAN KOPUK)
   +2734 ms T        D/C/E/F  99  60  98  97  komut  739/ 560  yon   +224  (ROTADAN KOPUK)
   +2747 ms T        D/C/E/F  99  59  98  97  komut  672/ 627  yon   +225  (ROTADAN KOPUK)
   +2760 ms T        D/C/E/F  99  70  98  97  komut  621/ 678  yon   +225  (ROTADAN KOPUK)
   +2773 ms T        D/C/E/F  99  99  98  97  komut  597/ 702  yon   +225  (ROTADAN KOPUK)
   +2785 ms T        D/C/E/F  99  99  98  97  komut  560/ 739  yon   +225  (ROTADAN KOPUK)
   +2798 ms T        D/C/E/F  99  99  98  97  komut  530/ 769  yon   +224  (ROTADAN KOPUK)
   +2808 ms T        D/C/E/F  99  99  98  97  komut  524/ 775  yon   +224  (ROTADAN KOPUK)
   +2821 ms T        D/C/E/F  99  99  99  97  komut  516/ 783  yon   +223  (ROTADAN KOPUK)
   +2834 ms T        D/C/E/F  99  99  99  97  komut  524/ 775  yon   +223  (ROTADAN KOPUK)
   +2847 ms T        D/C/E/F  55  99  99  97  komut  616/ 683  yon   +222  (ROTADAN KOPUK)
   +2856 ms SOL_BAS  D/C/E/F  13  99  99  97  komut  209/ 747  yon   +222  (ROTADAN KOPUK)
   +2867 ms SOL      D/C/E/F   3  99  99  97  komut  209/ 747  yon   +222  (ROTADAN KOPUK)
   +2877 ms SOL      D/C/E/F   2  99  99  97  komut  209/ 747  yon   +221  (ROTADAN KOPUK)
   +2887 ms SOL      D/C/E/F   3  99  99  97  komut  209/ 747  yon   +221  (ROTADAN KOPUK)
   +2899 ms SOL      D/C/E/F   3  99  99  97  komut  209/ 747  yon   +222  (ROTADAN KOPUK)
   +2909 ms SOL      D/C/E/F   4  99  99  97  komut  209/ 747  yon   +222  (ROTADAN KOPUK)
   +2921 ms SOL      D/C/E/F   4  99  98  97  komut  209/ 747  yon   +222  (ROTADAN KOPUK)
   +2932 ms SOL      D/C/E/F   5  99  98  97  komut  209/ 747  yon   +223  (ROTADAN KOPUK)
   +2942 ms SOL      D/C/E/F   2  99  98  97  komut  209/ 747  yon   +224  (ROTADAN KOPUK)
   +2952 ms SOL      D/C/E/F   3  99  98  97  komut  209/ 747  yon   +226  (ROTADAN KOPUK)
   +2964 ms SOL      D/C/E/F   9  99  98  98  komut  209/ 747  yon   +228  (ROTADAN KOPUK)
   +2975 ms SOL      D/C/E/F  99  99  98  98  komut  209/ 747  yon   +230  (ROTADAN KOPUK)
   +2985 ms SOL      D/C/E/F  99  99  98  98  komut  209/ 747  yon   +232  (ROTADAN KOPUK)
   +2995 ms SOL      D/C/E/F  99  99  98  98  komut  209/ 747  yon   +234  (ROTADAN KOPUK)
   +3001 ms SOL      D/C/E/F  99  29  72  98  komut  209/ 747  yon   +235  (ROTADAN KOPUK)
   +3012 ms SOL_BIT  D/C/E/F  99   4   8   0  komut  920/-500  yon   +238  (ROTADAN KOPUK)
   +3024 ms T        D/C/E/F  99  30   4   5  komut  920/-300  yon   +241  (ROTADAN KOPUK)
   +3034 ms T        D/C/E/F  99  99   4  91  komut  920/-300  yon   +244  (ROTADAN KOPUK)
   +3045 ms T        D/C/E/F  99  99  17  98  komut  920/-300  yon   +247  (ROTADAN KOPUK)
   +3055 ms T        D/C/E/F  99  99  74  98  komut  920/   0  yon   +249  (ROTADAN KOPUK)
   +3066 ms T        D/C/E/F  99  99  99  98  komut  920/   0  yon   +251  (ROTADAN KOPUK)
   +3078 ms T        D/C/E/F  99  99  99  98  komut  792/ 351  yon   +253  (ROTADAN KOPUK)
   +3097 ms T        D/C/E/F  99  99  99  98  komut  501/ 702  yon   +254  (ROTADAN KOPUK)
   +3110 ms T        D/C/E/F  99  99  99  98  komut  411/ 852  yon   +253  (ROTADAN KOPUK)
   +3120 ms T        D/C/E/F  99  99  99  98  komut  430/ 870  yon   +252  (ROTADAN KOPUK)
   +3133 ms T        D/C/E/F  99  99  99  98  komut  430/ 870  yon   +250  (ROTADAN KOPUK)
   +3144 ms T        D/C/E/F  99  99  99  98  komut  430/ 870  yon   +248  (ROTADAN KOPUK)
   +3156 ms T        D/C/E/F  99  99  99  98  komut  430/ 870  yon   +246  (ROTADAN KOPUK)
   +3169 ms T        D/C/E/F  99  99  99  98  komut  430/ 870  yon   +244  (ROTADAN KOPUK)
   +3181 ms T        D/C/E/F  99  99  98  98  komut  430/ 870  yon   +242  (ROTADAN KOPUK)
   +3193 ms T        D/C/E/F  99  98  98  97  komut  430/ 870  yon   +241  (ROTADAN KOPUK)
   +3205 ms T        D/C/E/F  98  98  98  97  komut  430/ 870  yon   +240  (ROTADAN KOPUK)
   +3215 ms T        D/C/E/F  98  98  98  97  komut  496/ 803  yon   +239  (ROTADAN KOPUK)
   +3227 ms T        D/C/E/F  98  98  98  97  komut  540/ 759  yon   +238  (ROTADAN KOPUK)
   +3237 ms T        D/C/E/F  98  98  98  97  komut  613/ 686  yon   +238  (ROTADAN KOPUK)
   +3249 ms T        D/C/E/F  98  98  98  97  komut  652/ 647  yon   +238  (ROTADAN KOPUK)
   +3261 ms T        D/C/E/F  98  98  98  97  komut  697/ 602  yon   +238  (ROTADAN KOPUK)
   +3273 ms T        D/C/E/F  98  98  98  97  komut  762/ 537  yon   +238  (ROTADAN KOPUK)
   +3283 ms T        D/C/E/F  99  99  99  97  komut  775/ 524  yon   +239  (ROTADAN KOPUK)
   +3295 ms T        D/C/E/F  99  99  99  98  komut  820/ 479  yon   +239  (ROTADAN KOPUK)
   +3305 ms T        D/C/E/F  99  99  99  98  komut  809/ 490  yon   +240  (ROTADAN KOPUK)
   +3318 ms T        D/C/E/F  99  99  99  98  komut  822/ 477  yon   +241  (ROTADAN KOPUK)
   +3330 ms T        D/C/E/F  99  99  99  98  komut  779/ 520  yon   +241  (ROTADAN KOPUK)
   +3340 ms T        D/C/E/F  99  99  99  98  komut  740/ 559  yon   +242  (ROTADAN KOPUK)
   +3353 ms T        D/C/E/F  99  99  99  98  komut  694/ 605  yon   +242  (ROTADAN KOPUK)
   +3365 ms T        D/C/E/F  99  99  99  98  komut  604/ 695  yon   +242  (ROTADAN KOPUK)
   +3375 ms T        D/C/E/F  99  99  99  98  komut  594/ 705  yon   +242  (ROTADAN KOPUK)
   +3385 ms T        D/C/E/F  99  98  98  98  komut  541/ 758  yon   +242  (ROTADAN KOPUK)
   +3398 ms T        D/C/E/F  99  98  98  98  komut  526/ 773  yon   +241  (ROTADAN KOPUK)
   +3410 ms T        D/C/E/F  99  98  98  98  komut  511/ 788  yon   +241  (ROTADAN KOPUK)
   +3422 ms T        D/C/E/F  99  98  98  98  komut  508/ 791  yon   +240  (ROTADAN KOPUK)
   +3432 ms T        D/C/E/F  99  99  98  98  komut  522/ 777  yon   +239  (ROTADAN KOPUK)
   +3442 ms T        D/C/E/F  99  99  98  98  komut  528/ 771  yon   +239  (ROTADAN KOPUK)
   +3455 ms T        D/C/E/F  99  99  98  98  komut  569/ 730  yon   +238  (ROTADAN KOPUK)
   +3467 ms T        D/C/E/F  99  98  98  97  komut  607/ 692  yon   +238  (ROTADAN KOPUK)
   +3481 ms T        D/C/E/F  99  99  98  97  komut  630/ 669  yon   +238  (ROTADAN KOPUK)
   +3494 ms T        D/C/E/F  99  99  98  98  komut  687/ 612  yon   +238  (ROTADAN KOPUK)
   +3506 ms T        D/C/E/F  99  99  99  98  komut  706/ 593  yon   +238  (ROTADAN KOPUK)
   +3519 ms T        D/C/E/F  99  99  99  98  komut  732/ 567  yon   +238  (ROTADAN KOPUK)
   +3529 ms T        D/C/E/F  99  99  99  98  komut  731/ 568  yon   +239  (ROTADAN KOPUK)
   +3539 ms T        D/C/E/F  99  99  99  98  komut  747/ 552  yon   +239  (ROTADAN KOPUK)
   +3549 ms T        D/C/E/F  99  99  99  98  komut  732/ 567  yon   +239  (ROTADAN KOPUK)
   +3561 ms T        D/C/E/F  99  99  99  98  komut  752/ 547  yon   +240  (ROTADAN KOPUK)
   +3571 ms T        D/C/E/F  99  99  99  98  komut  747/ 552  yon   +240  (ROTADAN KOPUK)
   +3581 ms T        D/C/E/F  99  99  99  98  komut  754/ 545  yon   +240  (ROTADAN KOPUK)
   +3593 ms T        D/C/E/F  99  99  99  98  komut  743/ 556  yon   +241  (ROTADAN KOPUK)
   +3607 ms T        D/C/E/F  99  99  98  98  komut  732/ 567  yon   +241  (ROTADAN KOPUK)
   +3619 ms T        D/C/E/F  99  99  99  98  komut  708/ 591  yon   +242  (ROTADAN KOPUK)
   +3629 ms T        D/C/E/F  99  99  99  98  komut  692/ 607  yon   +242  (ROTADAN KOPUK)
   +3642 ms T        D/C/E/F  99  99  98  98  komut  651/ 648  yon   +242  (ROTADAN KOPUK)
   +3652 ms T        D/C/E/F  99  98  98  98  komut  622/ 677  yon   +242  (ROTADAN KOPUK)
   +3664 ms T        D/C/E/F  99  98  98  98  komut  600/ 699  yon   +242  (ROTADAN KOPUK)
   +3677 ms T        D/C/E/F  99  99  98  98  komut  570/ 729  yon   +242  (ROTADAN KOPUK)
   +3690 ms T        D/C/E/F  99  99  98  98  komut  557/ 742  yon   +241  (ROTADAN KOPUK)
   +3703 ms T        D/C/E/F  99  99  98  98  komut  564/ 735  yon   +241  (ROTADAN KOPUK)
   +3716 ms T        D/C/E/F  99  99  98  98  komut  552/ 747  yon   +240  (ROTADAN KOPUK)
   +3726 ms T        D/C/E/F  99  99  98  98  komut  551/ 748  yon   +240  (ROTADAN KOPUK)
   +3739 ms T        D/C/E/F  99  99  98  98  komut  555/ 744  yon   +240  (ROTADAN KOPUK)
   +3752 ms T        D/C/E/F  99  99  98  98  komut  556/ 743  yon   +239  (ROTADAN KOPUK)
   +3764 ms T        D/C/E/F  99  99  98  98  komut  557/ 742  yon   +239  (ROTADAN KOPUK)
   +3776 ms T        D/C/E/F  99  99  98  98  komut  587/ 712  yon   +238  (ROTADAN KOPUK)
   +3786 ms T        D/C/E/F  99  99  98  98  komut  604/ 695  yon   +238  (ROTADAN KOPUK)
   +3798 ms T        D/C/E/F  99  99  98  98  komut  627/ 672  yon   +238  (ROTADAN KOPUK)
   +3808 ms T        D/C/E/F  99  99  98  98  komut  661/ 638  yon   +238  (ROTADAN KOPUK)
   +3821 ms T        D/C/E/F  99  99  98  98  komut  691/ 608  yon   +238  (ROTADAN KOPUK)
   +3831 ms T        D/C/E/F  99  99  98  98  komut  719/ 580  yon   +238  (ROTADAN KOPUK)
   +3844 ms T        D/C/E/F  99  99  98  98  komut  722/ 577  yon   +239  (ROTADAN KOPUK)
   +3857 ms T        D/C/E/F  99  99  98  98  komut  745/ 554  yon   +239  (ROTADAN KOPUK)
   +3870 ms T        D/C/E/F  99  99  98  98  komut  746/ 553  yon   +239  (ROTADAN KOPUK)
   +3883 ms T        D/C/E/F  99  99  98  98  komut  742/ 557  yon   +240  (ROTADAN KOPUK)
   +3896 ms T        D/C/E/F  99  99  98  98  komut  751/ 548  yon   +240  (ROTADAN KOPUK)
   +3909 ms T        D/C/E/F  99  99  98  98  komut  740/ 559  yon   +241  (ROTADAN KOPUK)
   +3922 ms T        D/C/E/F  99  99  98  98  komut  733/ 566  yon   +241  (ROTADAN KOPUK)
   +3934 ms T        D/C/E/F  99  99  98  98  komut  714/ 585  yon   +241  (ROTADAN KOPUK)
   +3945 ms T        D/C/E/F  99  99  98  98  komut  688/ 611  yon   +242  (ROTADAN KOPUK)
   +3955 ms T        D/C/E/F  99  99  98  98  komut  664/ 635  yon   +242  (ROTADAN KOPUK)
   +3968 ms T        D/C/E/F  99  99  98  98  komut  626/ 673  yon   +242  (ROTADAN KOPUK)
   +3982 ms T        D/C/E/F  99  99  98  98  komut  604/ 695  yon   +242  (ROTADAN KOPUK)
   +3994 ms T        D/C/E/F  99  99  99  98  komut  586/ 713  yon   +241  (ROTADAN KOPUK)
   +4017 ms T        D/C/E/F  99  99  99  98  komut  585/ 714  yon   +241  (ROTADAN KOPUK)
   +4028 ms T        D/C/E/F  99  99  98  98  komut  564/ 735  yon   +241  (ROTADAN KOPUK)
   +4040 ms T        D/C/E/F  99  99  99  98  komut  562/ 737  yon   +240  (ROTADAN KOPUK)
   +4053 ms T        D/C/E/F  99  99  99  98  komut  563/ 736  yon   +240  (ROTADAN KOPUK)
   +4066 ms T        D/C/E/F  99  99  98  98  komut  566/ 733  yon   +239  (ROTADAN KOPUK)
   +4079 ms T        D/C/E/F  99  99  99  98  komut  587/ 712  yon   +239  (ROTADAN KOPUK)
   +4092 ms T        D/C/E/F  99  99  99  98  komut  606/ 693  yon   +239  (ROTADAN KOPUK)
   +4105 ms T        D/C/E/F  99  99  99  98  komut  632/ 667  yon   +239  (ROTADAN KOPUK)
   +4119 ms T        D/C/E/F  99  99  98  98  komut  655/ 644  yon   +239  (ROTADAN KOPUK)
   +4131 ms T        D/C/E/F  99  99  98  98  komut  683/ 616  yon   +239  (ROTADAN KOPUK)
   +4141 ms T        D/C/E/F  99  99  98  98  komut  690/ 609  yon   +239  (ROTADAN KOPUK)
   +4153 ms T        D/C/E/F  99  99  98  98  komut  726/ 573  yon   +239  (ROTADAN KOPUK)
   +4163 ms T        D/C/E/F  99  99  98  98  komut  728/ 571  yon   +239  (ROTADAN KOPUK)
   +4176 ms T        D/C/E/F  99  99  98  98  komut  741/ 558  yon   +240  (ROTADAN KOPUK)
   +4189 ms T        D/C/E/F  99  99  98  98  komut  734/ 565  yon   +240  (ROTADAN KOPUK)
   +4202 ms T        D/C/E/F  99  99  99  98  komut  743/ 556  yon   +241  (ROTADAN KOPUK)
   +4214 ms T        D/C/E/F  99  99  99  98  komut  714/ 585  yon   +241  (ROTADAN KOPUK)
   +4224 ms T        D/C/E/F  99  99  98  98  komut  699/ 600  yon   +241  (ROTADAN KOPUK)
   +4234 ms T        D/C/E/F  99  99  98  98  komut  681/ 618  yon   +241  (ROTADAN KOPUK)
   +4246 ms T        D/C/E/F  99  99  98  98  komut  648/ 651  yon   +241  (ROTADAN KOPUK)
   +4259 ms T        D/C/E/F  99  99  99  98  komut  629/ 670  yon   +241  (ROTADAN KOPUK)
   +4272 ms T        D/C/E/F  99  99  99  98  komut  600/ 699  yon   +241  (ROTADAN KOPUK)
   +4282 ms T        D/C/E/F  99  99  99  98  komut  575/ 724  yon   +241  (ROTADAN KOPUK)
   +4294 ms T        D/C/E/F  99  99  99  98  komut  575/ 724  yon   +241  (ROTADAN KOPUK)
   +4307 ms T        D/C/E/F  99  99  99  98  komut  559/ 740  yon   +240  (ROTADAN KOPUK)
   +4319 ms T        D/C/E/F  99  99  99  98  komut  559/ 740  yon   +240  (ROTADAN KOPUK)
   +4331 ms T        D/C/E/F  99  99  99  98  komut  568/ 731  yon   +239  (ROTADAN KOPUK)
   +4344 ms T        D/C/E/F  99  99  99  98  komut  572/ 727  yon   +239  (ROTADAN KOPUK)
   +4357 ms SOL_BAS  D/C/E/F  37   2   1  98  komut  119/ 747  yon   +239  (ROTADAN KOPUK)
   +4370 ms SOL      D/C/E/F   1  26   0  98  komut  119/ 747  yon   +239  (ROTADAN KOPUK)
   +4375 ms SOL_BIT  D/C/E/F   1 100   0  40  komut  584/ 584  yon   +239  (ROTADAN KOPUK)
   +4386 ms T        D/C/E/F 100  99  99   0  komut  657/ 642  yon   +239  (ROTADAN KOPUK)
   +4396 ms T        D/C/E/F  99  99  99   0  komut  664/ 635  yon   +239  (ROTADAN KOPUK)
   +4409 ms T        D/C/E/F  99  99  99  50  komut  680/ 619  yon   +239  (ROTADAN KOPUK)
   +4422 ms T        D/C/E/F  99  99  99  98  komut  761/ 538  yon   +239  (ROTADAN KOPUK)
   +4435 ms T        D/C/E/F  99  99  99  98  komut  770/ 529  yon   +240  (ROTADAN KOPUK)
   +4448 ms T        D/C/E/F  99  99  99  98  komut  796/ 503  yon   +240  (ROTADAN KOPUK)
   +4458 ms T        D/C/E/F  99  99  99  98  komut  778/ 521  yon   +241  (ROTADAN KOPUK)
   +4471 ms T        D/C/E/F  99  99  99  98  komut  783/ 516  yon   +242  (ROTADAN KOPUK)
   +4485 ms T        D/C/E/F  99  99  99  98  komut  797/ 502  yon   +242  (ROTADAN KOPUK)
   +4498 ms T        D/C/E/F  99  99  99  98  komut  774/ 525  yon   +243  (ROTADAN KOPUK)
   +4511 ms T        D/C/E/F  99  99  99  98  komut  748/ 551  yon   +243  (ROTADAN KOPUK)
   +4523 ms T        D/C/E/F  99  99  99  98  komut  728/ 571  yon   +244  (ROTADAN KOPUK)
   +4533 ms T        D/C/E/F  99  99  99  98  komut  668/ 631  yon   +244  (ROTADAN KOPUK)
   +4545 ms T        D/C/E/F  99  99  99  99  komut  643/ 656  yon   +244  (ROTADAN KOPUK)
   +4558 ms T        D/C/E/F  99  99  99  99  komut  585/ 714  yon   +244  (ROTADAN KOPUK)
   +4571 ms T        D/C/E/F  99  99  99  98  komut  531/ 768  yon   +244  (ROTADAN KOPUK)
   +4583 ms T        D/C/E/F  99  99  99  98  komut  544/ 755  yon   +243  (ROTADAN KOPUK)
   +4596 ms T        D/C/E/F  99  99  99  98  komut  526/ 773  yon   +243  (ROTADAN KOPUK)
   +4606 ms T        D/C/E/F  99  99  99  98  komut  526/ 773  yon   +242  (ROTADAN KOPUK)
   +4619 ms T        D/C/E/F  99  99  99  98  komut  521/ 778  yon   +242  (ROTADAN KOPUK)
   +4631 ms T        D/C/E/F  99  99  99  98  komut  513/ 786  yon   +241  (ROTADAN KOPUK)
   +4641 ms T        D/C/E/F  99  99  99  98  komut  534/ 765  yon   +240  (ROTADAN KOPUK)
   +4654 ms T        D/C/E/F  99  99  99  98  komut  552/ 747  yon   +240  (ROTADAN KOPUK)
   +4667 ms T        D/C/E/F  99  99  99  98  komut  587/ 712  yon   +240  (ROTADAN KOPUK)
   +4680 ms T        D/C/E/F  99  99  98  98  komut  606/ 693  yon   +239  (ROTADAN KOPUK)
   +4693 ms T        D/C/E/F  99  99  98  98  komut  671/ 628  yon   +239  (ROTADAN KOPUK)
   +4703 ms T        D/C/E/F  99  99  99  98  komut  727/ 572  yon   +239  (ROTADAN KOPUK)
   +4716 ms T        D/C/E/F  99  99  99  98  komut  745/ 554  yon   +240  (ROTADAN KOPUK)
   +4728 ms T        D/C/E/F  99  99  99  98  komut  770/ 529  yon   +240  (ROTADAN KOPUK)
   +4741 ms T        D/C/E/F  99  99  99  98  komut  769/ 530  yon   +241  (ROTADAN KOPUK)
   +4754 ms T        D/C/E/F  99  99  99  98  komut  777/ 522  yon   +241  (ROTADAN KOPUK)
   +4767 ms T        D/C/E/F  99  99  99  99  komut  772/ 527  yon   +242  (ROTADAN KOPUK)
   +4779 ms T        D/C/E/F  99  99  99  99  komut  773/ 526  yon   +243  (ROTADAN KOPUK)
   +4792 ms T        D/C/E/F  99  99  99  99  komut  758/ 541  yon   +243  (ROTADAN KOPUK)
   +4804 ms T        D/C/E/F  99  99  99  99  komut  722/ 577  yon   +244  (ROTADAN KOPUK)
   +4814 ms T        D/C/E/F  99  99  99  99  komut  710/ 589  yon   +244  (ROTADAN KOPUK)
   +4827 ms T        D/C/E/F  99  99  99  99  komut  646/ 653  yon   +244  (ROTADAN KOPUK)
   +4839 ms T        D/C/E/F  99  99  99  99  komut  615/ 684  yon   +244  (ROTADAN KOPUK)
   +4849 ms T        D/C/E/F  99  99  99  98  komut  601/ 698  yon   +244  (ROTADAN KOPUK)
   +4862 ms T        D/C/E/F  99  99  99  98  komut  565/ 734  yon   +243  (ROTADAN KOPUK)
   +4873 ms T        D/C/E/F  99  99  99  98  komut  554/ 745  yon   +243  (ROTADAN KOPUK)
   +4886 ms T        D/C/E/F  99  99  99  98  komut  546/ 753  yon   +243  (ROTADAN KOPUK)
   +4899 ms T        D/C/E/F  99  99  99  98  komut  545/ 754  yon   +242  (ROTADAN KOPUK)
   +4909 ms T        D/C/E/F  99  99  99  98  komut  544/ 755  yon   +242  (ROTADAN KOPUK)
   +4922 ms T        D/C/E/F  99  99  99  98  komut  541/ 758  yon   +241  (ROTADAN KOPUK)
   +4943 ms T        D/C/E/F  99  99  99  98  komut  551/ 748  yon   +241  (ROTADAN KOPUK)
   +4953 ms T        D/C/E/F  99  99  99  98  komut  560/ 739  yon   +240  (ROTADAN KOPUK)
   +4966 ms T        D/C/E/F  99  99  99  98  komut  580/ 719  yon   +240  (ROTADAN KOPUK)
   +4978 ms T        D/C/E/F  99  99  99  98  komut  627/ 672  yon   +240  (ROTADAN KOPUK)
   +4991 ms T        D/C/E/F  99  99  99  98  komut  669/ 630  yon   +239  (ROTADAN KOPUK)
   +5004 ms T        D/C/E/F  99  99  99  98  komut  697/ 602  yon   +240  (ROTADAN KOPUK)
   +5017 ms T        D/C/E/F  99  99  99  99  komut  741/ 558  yon   +240  (ROTADAN KOPUK)
   +5028 ms T        D/C/E/F  99  99  99  99  komut  748/ 551  yon   +240  (ROTADAN KOPUK)
   +5042 ms T        D/C/E/F  99  99  99  98  komut  756/ 543  yon   +241  (ROTADAN KOPUK)
   +5054 ms T        D/C/E/F  99  99  99  98  komut  765/ 534  yon   +241  (ROTADAN KOPUK)
   +5068 ms T        D/C/E/F  99  99  99  99  komut  759/ 540  yon   +242  (ROTADAN KOPUK)
   +5081 ms T        D/C/E/F  99  99  99  99  komut  758/ 541  yon   +242  (ROTADAN KOPUK)
   +5093 ms T        D/C/E/F  99  99  99  98  komut  752/ 547  yon   +243  (ROTADAN KOPUK)
   +5106 ms T        D/C/E/F  99  99  99  98  komut  727/ 572  yon   +243  (ROTADAN KOPUK)
   +5119 ms T        D/C/E/F  99  99  99  98  komut  685/ 614  yon   +243  (ROTADAN KOPUK)
   +5131 ms T        D/C/E/F  99  99  99  98  komut  664/ 635  yon   +244  (ROTADAN KOPUK)
   +5143 ms T        D/C/E/F  99  99  99  98  komut  620/ 679  yon   +244  (ROTADAN KOPUK)
   +5153 ms T        D/C/E/F  99  99  99  98  komut  610/ 689  yon   +244  (ROTADAN KOPUK)
   +5166 ms T        D/C/E/F  99  99  99  98  komut  565/ 734  yon   +243  (ROTADAN KOPUK)
   +5179 ms T        D/C/E/F  99  99  99  98  komut  554/ 745  yon   +243  (ROTADAN KOPUK)
   +5191 ms T        D/C/E/F  99  99  99  98  komut  540/ 759  yon   +242  (ROTADAN KOPUK)
   +5201 ms T        D/C/E/F  99  99  99  98  komut  545/ 754  yon   +242  (ROTADAN KOPUK)
   +5214 ms T        D/C/E/F  99  99  99  98  komut  540/ 759  yon   +242  (ROTADAN KOPUK)
   +5227 ms T        D/C/E/F  99  99  99  99  komut  544/ 755  yon   +241  (ROTADAN KOPUK)
   +5240 ms T        D/C/E/F  99  99  99  99  komut  574/ 725  yon   +241  (ROTADAN KOPUK)
   +5253 ms T        D/C/E/F  99  99  99  99  komut  609/ 690  yon   +240  (ROTADAN KOPUK)
   +5263 ms T        D/C/E/F  99  99  99  99  komut  617/ 682  yon   +240  (ROTADAN KOPUK)
   +5275 ms T        D/C/E/F  99  99  99  99  komut  665/ 634  yon   +240  (ROTADAN KOPUK)
   +5288 ms T        D/C/E/F  99  99  99  99  komut  686/ 613  yon   +240  (ROTADAN KOPUK)
   +5300 ms T        D/C/E/F  99  99  99  99  komut  711/ 588  yon   +240  (ROTADAN KOPUK)
   +5310 ms T        D/C/E/F  99  99  99  99  komut  728/ 571  yon   +241  (ROTADAN KOPUK)
   +5323 ms T        D/C/E/F  99  99  99  99  komut  740/ 559  yon   +241  (ROTADAN KOPUK)
   +5333 ms T        D/C/E/F  99  99  99  99  komut  744/ 555  yon   +241  (ROTADAN KOPUK)
   +5345 ms T        D/C/E/F  99  99  99  99  komut  739/ 560  yon   +242  (ROTADAN KOPUK)
   +5355 ms T        D/C/E/F  99  99  99  62  komut  686/ 613  yon   +242  (ROTADAN KOPUK)
   +5360 ms SAG_BAS  D/C/E/F  99  99  99  13  komut  747/ 209  yon   +242  (ROTADAN KOPUK)
   +5371 ms SAG      D/C/E/F  99  99  99   1  komut  747/ 209  yon   +243  (ROTADAN KOPUK)
   +5384 ms SAG      D/C/E/F  99  99  99   0  komut  747/ 209  yon   +243  (ROTADAN KOPUK)
   +5396 ms SAG      D/C/E/F  99  99  99   6  komut  747/ 209  yon   +243  (ROTADAN KOPUK)
   +5406 ms SAG      D/C/E/F  99  99  99  47  komut  747/ 209  yon   +243  (ROTADAN KOPUK)
   +5419 ms SAG      D/C/E/F  99  99  99  98  komut  747/ 209  yon   +243  (ROTADAN KOPUK)
   +5430 ms SAG      D/C/E/F  99  99  99  99  komut  747/ 209  yon   +243  (ROTADAN KOPUK)
   +5441 ms SAG      D/C/E/F  99  99  99  99  komut  747/ 209  yon   +242  (ROTADAN KOPUK)
   +5451 ms SAG      D/C/E/F  99  99  21  99  komut  747/ 209  yon   +241  (ROTADAN KOPUK)
   +5462 ms SAG      D/C/E/F  99  99   0  99  komut  747/ 209  yon   +240  (ROTADAN KOPUK)
   +5474 ms SAG      D/C/E/F  99  99  11  99  komut  747/ 209  yon   +238  (ROTADAN KOPUK)
   +5486 ms SAG      D/C/E/F  99  99 100  99  komut  747/ 209  yon   +236  (ROTADAN KOPUK)
   +5497 ms SAG      D/C/E/F  99  16  99  98  komut  747/ 209  yon   +234  (ROTADAN KOPUK)
   +5508 ms SAG      D/C/E/F  99   2  99  98  komut  747/ 209  yon   +231  (ROTADAN KOPUK)
   +5520 ms SAG      D/C/E/F  99 100  99  99  komut  747/ 209  yon   +228  (ROTADAN KOPUK)
   +5531 ms SAG      D/C/E/F   2  99  98  99  komut  747/ 209  yon   +225  (ROTADAN KOPUK)
   +5542 ms SAG      D/C/E/F 100  99  98  99  komut  747/ 209  yon   +222  (ROTADAN KOPUK)
   +5553 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +220  (ROTADAN KOPUK)
   +5565 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +216  (ROTADAN KOPUK)
   +5578 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +213  (ROTADAN KOPUK)
   +5589 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +210  (ROTADAN KOPUK)
   +5600 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +207  (ROTADAN KOPUK)
   +5612 ms SAG      D/C/E/F  99  98  98  98  komut  747/ 209  yon   +203  (ROTADAN KOPUK)
   +5624 ms SAG      D/C/E/F  99  98  98  98  komut  747/ 209  yon   +200  (ROTADAN KOPUK)
   +5634 ms SAG      D/C/E/F  99  98  98  98  komut  747/ 209  yon   +197  (ROTADAN KOPUK)
   +5644 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +195  (ROTADAN KOPUK)
   +5654 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +192  (ROTADAN KOPUK)
   +5664 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +190  (ROTADAN KOPUK)
   +5675 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +187  (ROTADAN KOPUK)
   +5686 ms SAG      D/C/E/F  99  99  99  98  komut  747/ 209  yon   +185  (ROTADAN KOPUK)
   +5698 ms SAG      D/C/E/F  99  99  99  98  komut  747/ 209  yon   +182  (ROTADAN KOPUK)
   +5709 ms SAG      D/C/E/F  99  99  99  98  komut  747/ 209  yon   +180  (ROTADAN KOPUK)
   +5721 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +177  (ROTADAN KOPUK)
   +5732 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +174  (ROTADAN KOPUK)
   +5744 ms SAG      D/C/E/F  99  99  99  98  komut  747/ 209  yon   +171  (ROTADAN KOPUK)
   +5755 ms SAG      D/C/E/F  99  99  99  98  komut  747/ 209  yon   +169  (ROTADAN KOPUK)
   +5765 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +166  (ROTADAN KOPUK)
   +5775 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +164  (ROTADAN KOPUK)
   +5785 ms SAG      D/C/E/F  99  99  99  98  komut  747/ 209  yon   +161  (ROTADAN KOPUK)
   +5797 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +159  (ROTADAN KOPUK)
   +5809 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +155  (ROTADAN KOPUK)
   +5820 ms SAG      D/C/E/F  99  98  98  98  komut  747/ 209  yon   +152  (ROTADAN KOPUK)
   +5833 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +149  (ROTADAN KOPUK)
   +5844 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +146  (ROTADAN KOPUK)
   +5855 ms SAG      D/C/E/F  98  99  98  98  komut  747/ 209  yon   +143 rota    +88 hata  +55  rota  3816 mm
   +5868 ms SAG      D/C/E/F  98  98  98  98  komut  747/ 209  yon   +140 rota    +88 hata  +52  rota  3821 mm
   +5879 ms SAG      D/C/E/F  98  98  98  98  komut  747/ 209  yon   +138 rota    +89 hata  +49  rota  3827 mm
   +5890 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +135 rota    +88 hata  +47  rota  3830 mm
   +5901 ms SAG      D/C/E/F  99  99  98  98  komut  747/ 209  yon   +132 rota    +88 hata  +44  rota  3834 mm
```

### 4. TERS_DONUS + ROTADAN_KOPMA  (19.06 - 20.10 sn)
Yer: rota 4425 mm: onceki eleman 22 R90C (49 mm geride), sonraki 21 L90C (127 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -87 derece farkli
- robot SAG dondu (-54 derece, 443 ms); burada beklenen eleman 21 L90C (+87 derece)
- donusu tetikleyen okuma D/C/E/F = 98/99/89/2
- olaydan once cizgi: -50 ms robotun SAGINDA 16 mm, -39 ms robotun SAGINDA 16 mm, -29 ms robotun SAGINDA 16 mm, -19 ms robotun SAGINDA 16 mm, -9 ms robotun SAGINDA 24 mm
```
    -106 ms SAG      D/C/E/F  98  99  31  99  komut  747/ 209  yon    -14 rota     -2 hata  -12  rota  4393 mm
     -95 ms SAG_BIT  D/C/E/F  98  99   3  99  komut -500/ 920  yon    -17 rota     -2 hata  -14  rota  4397 mm
     -83 ms T        D/C/E/F  98  99   1  99  komut -500/ 920  yon    -20 rota     -3 hata  -17  rota  4401 mm
     -73 ms T        D/C/E/F  98  99   0  99  komut -500/ 920  yon    -22 rota     -3 hata  -19  rota  4404 mm
     -60 ms T        D/C/E/F  98  99   0  99  komut -500/ 920  yon    -25 rota     -2 hata  -23  rota  4410 mm
     -50 ms T        D/C/E/F  98  99   0  99  komut -300/ 920  yon    -27 rota     -3 hata  -24  rota  4412 mm
     -39 ms T        D/C/E/F  98  99   1  99  komut    0/ 920  yon    -29 rota     -3 hata  -26  rota  4414 mm
     -29 ms T        D/C/E/F  98  99   1  99  komut  529/ 614  yon    -30 rota     -3 hata  -27  rota  4417 mm
     -19 ms T        D/C/E/F  98  99   2  99  komut  802/ 401  yon    -30 rota     -3 hata  -26  rota  4419 mm
      -9 ms T        D/C/E/F  98  99   5  68  komut 1000/ 201  yon    -29 rota     -3 hata  -26  rota  4422 mm
      +0 ms SAG_BAS  D/C/E/F  98  99  89   2  komut  747/ 209  yon    -28 rota     -3 hata  -25  rota  4425 mm
     +11 ms SAG      D/C/E/F  98  99  99   1  komut  747/ 209  yon    -26 rota     -3 hata  -23  rota  4429 mm
     +24 ms SAG      D/C/E/F  98  99  99  26  komut  747/ 209  yon    -23 rota     -3 hata  -21  rota  4434 mm
     +36 ms SAG      D/C/E/F  98  99  99 100  komut  747/ 209  yon    -21 rota     -1 hata  -20  rota  4436 mm
     +47 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -19 rota     -3 hata  -16  rota  4443 mm
     +58 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -17 rota     -2 hata  -15  rota  4447 mm
     +69 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -15 rota     -2 hata  -13  rota  4451 mm
     +79 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -14 rota     -2 hata  -12  rota  4455 mm
     +90 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -13 rota     -2 hata  -11  rota  4458 mm
    +100 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -13 rota     -2 hata  -11  rota  4461 mm
    +112 ms SAG      D/C/E/F  98  99  98  99  komut  747/ 209  yon    -13 rota     -2 hata  -11  rota  4465 mm
    +124 ms SAG      D/C/E/F  98  99  98  99  komut  747/ 209  yon    -14 rota     -2 hata  -12  rota  4468 mm
    +134 ms SAG      D/C/E/F  98  99  98  99  komut  747/ 209  yon    -15 rota     -2 hata  -13  rota  4472 mm
    +146 ms SAG      D/C/E/F  98  99  98  99  komut  747/ 209  yon    -17 rota     -2 hata  -15  rota  4475 mm
    +156 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -19 rota     -2 hata  -17  rota  4478 mm
    +166 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -20 rota     -2 hata  -18  rota  4481 mm
    +177 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -23 rota     -2 hata  -21  rota  4485 mm
    +189 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -25 rota     -2 hata  -23  rota  4488 mm
    +199 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -27 rota     -2 hata  -25  rota  4492 mm
    +210 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -29 rota     -2 hata  -27  rota  4495 mm
    +221 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -32 rota     -3 hata  -29  rota  4499 mm
    +232 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -34 rota     -2 hata  -32  rota  4504 mm
    +242 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -36 rota     -4 hata  -32  rota  4504 mm
    +254 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -39 rota     -7 hata  -32  rota  4504 mm
    +276 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -41  (ROTADAN KOPUK)
    +289 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -47  (ROTADAN KOPUK)
    +299 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -50  (ROTADAN KOPUK)
    +312 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -52  (ROTADAN KOPUK)
    +324 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -55  (ROTADAN KOPUK)
    +335 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -58  (ROTADAN KOPUK)
    +346 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -60  (ROTADAN KOPUK)
    +359 ms SAG      D/C/E/F  98  98  99  19  komut  747/ 209  yon    -62  (ROTADAN KOPUK)
    +369 ms SAG      D/C/E/F  98  98  99   1  komut  747/ 209  yon    -65  (ROTADAN KOPUK)
    +381 ms SAG      D/C/E/F  98  98  99   2  komut  747/ 209  yon    -68  (ROTADAN KOPUK)
    +392 ms SAG      D/C/E/F  98  98  99  21  komut  747/ 209  yon    -70  (ROTADAN KOPUK)
    +403 ms SAG      D/C/E/F  98  98  99  99  komut  747/ 209  yon    -73  (ROTADAN KOPUK)
    +414 ms SAG      D/C/E/F  98  99  99  99  komut  747/ 209  yon    -75  (ROTADAN KOPUK)
    +425 ms SAG      D/C/E/F  98  99  90  99  komut  747/ 209  yon    -77  (ROTADAN KOPUK)
    +431 ms SAG      D/C/E/F  98  99   3  99  komut  747/ 209  yon    -79  (ROTADAN KOPUK)
    +443 ms SAG_BIT  D/C/E/F  98  99   0  99  komut -500/ 920  yon    -82  (ROTADAN KOPUK)
    +453 ms T        D/C/E/F  98  99  20  99  komut -500/ 920  yon    -84  (ROTADAN KOPUK)
    +463 ms T        D/C/E/F  99  99 100  99  komut -500/ 920  yon    -86  (ROTADAN KOPUK)
    +473 ms T        D/C/E/F  99  99  99  99  komut -500/ 920  yon    -88  (ROTADAN KOPUK)
    +483 ms T        D/C/E/F  99  99  99  99  komut -500/ 920  yon    -90  (ROTADAN KOPUK)
    +494 ms T        D/C/E/F  99  27  99  99  komut    0/ 920  yon    -91  (ROTADAN KOPUK)
    +505 ms T        D/C/E/F  99   1  99  99  komut  397/ 746  yon    -92  (ROTADAN KOPUK)
    +515 ms T        D/C/E/F  99   1  99  99  komut  661/ 542  yon    -92  (ROTADAN KOPUK)
    +525 ms T        D/C/E/F  99   0  99  99  komut  852/ 411  yon    -92  (ROTADAN KOPUK)
    +537 ms T        D/C/E/F  99  33  99  99  komut  870/ 430  yon    -90  (ROTADAN KOPUK)
    +550 ms T        D/C/E/F  99 100  99  99  komut  870/ 430  yon    -88  (ROTADAN KOPUK)
    +562 ms T        D/C/E/F  99  99  99  99  komut  870/ 430  yon    -86  (ROTADAN KOPUK)
    +572 ms T        D/C/E/F  99  99  99  99  komut  870/ 430  yon    -83  (ROTADAN KOPUK)
    +584 ms T        D/C/E/F  99  99   0  99  komut  870/ 430  yon    -81  (ROTADAN KOPUK)
    +594 ms T        D/C/E/F  99  99   0  99  komut  730/ 569  yon    -80  (ROTADAN KOPUK)
    +608 ms T        D/C/E/F  99  99   0  99  komut  479/ 820  yon    -80  (ROTADAN KOPUK)
    +621 ms T        D/C/E/F  99  99   0  99  komut  430/ 870  yon    -82  (ROTADAN KOPUK)
    +633 ms T        D/C/E/F  99  99  29  99  komut  430/ 870  yon    -83  (ROTADAN KOPUK)
    +647 ms T        D/C/E/F  99  99  99  98  komut  430/ 870  yon    -85  (ROTADAN KOPUK)
    +660 ms T        D/C/E/F  99  99  98  98  komut  430/ 870  yon    -87  (ROTADAN KOPUK)
    +672 ms T        D/C/E/F  99  99  99  99  komut  430/ 870  yon    -88  (ROTADAN KOPUK)
    +685 ms T        D/C/E/F  99  89  99  99  komut  430/ 870  yon    -90  (ROTADAN KOPUK)
    +697 ms T        D/C/E/F  99  38  99  99  komut  430/ 870  yon    -91  (ROTADAN KOPUK)
    +707 ms T        D/C/E/F  99   5  99  99  komut  430/ 870  yon    -91  (ROTADAN KOPUK)
    +720 ms T        D/C/E/F  99   0  99  99  komut  430/ 870  yon    -92  (ROTADAN KOPUK)
    +732 ms T        D/C/E/F 100   1  99  99  komut  430/ 870  yon    -93  (ROTADAN KOPUK)
    +745 ms T        D/C/E/F 100  13  99  99  komut  430/ 870  yon    -94  (ROTADAN KOPUK)
    +758 ms T        D/C/E/F  99  70  99  99  komut  430/ 870  yon    -95  (ROTADAN KOPUK)
    +769 ms T        D/C/E/F  99  99  99  99  komut  430/ 870  yon    -96  (ROTADAN KOPUK)
    +782 ms T        D/C/E/F  99  99  99  99  komut  447/ 852  yon    -97  (ROTADAN KOPUK)
    +795 ms T        D/C/E/F  99  99  99  99  komut  540/ 759  yon    -98  (ROTADAN KOPUK)
    +807 ms T        D/C/E/F  99  99  99  99  komut  603/ 696  yon    -98  (ROTADAN KOPUK)
    +820 ms T        D/C/E/F  59  99  99  99  komut  653/ 646  yon    -99  (ROTADAN KOPUK)
    +830 ms T        D/C/E/F  51  99  99  99  komut  655/ 644  yon    -98  (ROTADAN KOPUK)
    +843 ms T        D/C/E/F  46  99  99  99  komut  657/ 642  yon    -98  (ROTADAN KOPUK)
    +853 ms T        D/C/E/F  41  99  99  99  komut  644/ 655  yon    -98  (ROTADAN KOPUK)
    +858 ms SOL_BAS  D/C/E/F  30  99  99  99  komut  209/ 747  yon    -98  (ROTADAN KOPUK)
    +870 ms SOL      D/C/E/F  13  98  98  99  komut  209/ 747  yon    -99  (ROTADAN KOPUK)
    +882 ms SOL      D/C/E/F   0  92  97  98  komut  209/ 747  yon   -100  (ROTADAN KOPUK)
    +894 ms SOL      D/C/E/F   0  76  87  95  komut  209/ 747  yon   -100  (ROTADAN KOPUK)
    +905 ms SOL      D/C/E/F   0  60  72  82  komut  209/ 747  yon   -100  (ROTADAN KOPUK)
    +915 ms SOL      D/C/E/F   0  45  58  67  komut  209/ 747  yon   -100  (ROTADAN KOPUK)
    +928 ms SOL      D/C/E/F   0  32  30  50  komut  209/ 747  yon   -100  (ROTADAN KOPUK)
    +939 ms SOL      D/C/E/F   4  14  21  26  komut  209/ 747  yon    -99  (ROTADAN KOPUK)
    +951 ms SOL      D/C/E/F   5   8  15  20  komut  209/ 747  yon   -100  (ROTADAN KOPUK)
    +962 ms SOL      D/C/E/F   7   3  11  15  komut  209/ 747  yon   -100  (ROTADAN KOPUK)
    +974 ms SOL      D/C/E/F   7   0   7  12  komut  209/ 747  yon   -100  (ROTADAN KOPUK)
    +985 ms SOL      D/C/E/F   6   0   0   6  komut  209/ 747  yon   -101  (ROTADAN KOPUK)
    +997 ms SOL      D/C/E/F   0   0   0   3  komut  209/ 747  yon   -101  (ROTADAN KOPUK)
   +1008 ms SOL      D/C/E/F   0   0   0   0  komut  209/ 747  yon   -102  (ROTADAN KOPUK)
   +1019 ms SOL      D/C/E/F   0   0   0   0  komut  209/ 747  yon   -103  (ROTADAN KOPUK)
   +1029 ms SOL      D/C/E/F   0   0   0   0  komut  209/ 747  yon   -104  (ROTADAN KOPUK)
   +1040 ms SOL      D/C/E/F   0   0   0   0  komut  209/ 747  yon   -105  (ROTADAN KOPUK)
   +1045 ms SOL_BIT  D/C/E/F   0   0   0   0  komut    0/   0  yon   -105 rota    -73 hata  -32  rota  4504 mm
```

## Kavsaklar
- eleman 27 X, 1.3 sn: K algisi yok, donus [('SOL', 70), ('SOL', 23), ('SAG', -83), ('SAG', -23), ('SAG', -72), ('SAG', -19), ('SOL', 73), ('SOL', 22)], yon degisimi +3 -> ZIKZAKLA gecti (8 donus)
- eleman 23 X, 2.6 sn: K algisi yok, donus [('SAG', -83), ('SAG', -23), ('SAG', -72), ('SAG', -19), ('SOL', 73), ('SOL', 22), ('SOL', 68), ('SOL', 23), ('SOL', 43), ('SOL', 21), ('SAG', -48), ('SAG', -18), ('SAG', -67), ('SAG', -26), ('SOL', 61), ('SOL', 25), ('SOL', 130), ('SOL', 16), ('SOL', 0), ('SAG', -172)], yon degisimi +47 -> ZIKZAKLA gecti (20 donus)
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.82 | SOL |  +70 |  377 | 28 L90S (+202) | kose | 7/99/99/99
  2.38 | SOL |  +23 |  239 | - | kopukken | 5/98/98/98
  3.48 | SAG |  -83 |  409 | 22 R90C (-44) | kose | 98/98/98/0
  4.09 | SAG |  -23 |  207 | 22 R90C (+136) | kose | 98/98/98/29
  4.43 | SAG |  -72 |  494 | 21 L90C (-136) | TERS | 98/98/98/5
  5.12 | SAG |  -19 |  171 | - | kopukken | 98/99/99/10
  6.12 | SOL |  +73 |  390 | 23 X (-72) | kavsakta | 4/99/99/99
  6.71 | SOL |  +22 |  206 | - | kopukken | 3/99/98/99
  7.69 | SOL |  +68 |  336 | 28 L90S (+170) | kose | 34/99/99/99
  8.20 | SOL |  +23 |  233 | 34 L90S (+29) | kose | 3/98/98/98
  8.56 | SOL |  +43 |  365 | 33 L45S (-80) | kose | 9/98/98/98
  9.10 | SOL |  +21 |  227 | 33 L45S (+123) | kose | 10/99/98/98
  9.79 | SAG |  -48 |  305 | 32 R90S (-20) | kose | 99/99/99/3
 10.31 | SAG |  -18 |  179 | 32 R90S (+36) | kose | 98/98/98/12
 10.72 | SAG |  -67 |  313 | 32 R90S (+44) | kose | 98/98/0/0
 11.22 | SAG |  -26 |  245 | 32 R90S (+162) | kose | 98/98/99/2
 11.69 | SOL |  +61 |  355 | - | kopukken | 11/0/3/99
 12.23 | SOL |  +25 |  219 | - | kopukken | 0/98/97/98
 13.28 | SOL | +130 |  593 | - | kopukken | 18/18/97/97
 14.31 | SOL |  +16 |  156 | - | kopukken | 13/99/99/97
 15.81 | SOL |   -0 |   18 | - | kopukken | 37/2/1/98
 16.81 | SAG | -172 |  806 | - | kopukken | 99/99/99/13
 18.15 | SAG |  -67 |  374 | 22 R90C (-2) | kose | 98/98/51/1
 18.72 | SAG |  -33 |  240 | 22 R90C (+144) | kose | 98/98/98/21
 19.06 | SAG |  -54 |  443 | 21 L90C (-127) | TERS | 98/99/89/2
 19.92 | SOL |   -7 |  187 | - | kopukken | 30/99/99/99

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 26 tetik, 4 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.82 | Sol | 7 | 99 | Yay | sol kenar köşesi |
| 2 | 2.38 | Sol | 5 | 98 | Yay | Konum belirsiz |
| 3 | 3.48 | Sağ | 0 | 98 | Yay | yuvarlak kare girişi |
| 4 | 4.09 | Sağ | 29 | 98 | Yay | yuvarlak kare girişi |
| 5 | 4.43 | Sağ | 5 | 98 | Yay | sol alt yuvarlak köşe 2 |
| 6 | 5.12 | Sağ | 10 | 99 | Yay | Konum belirsiz |
| 7 | 6.12 | Sol | 4 | 99 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 8 | 6.71 | Sol | 3 | 99 | Yay | Konum belirsiz |
| 9 | 7.69 | Sol | 34 | 99 | Yay | sol kenar köşesi |
| 10 | 8.20 | Sol | 3 | 98 | Yay | sol üst köşe (bitişten önce) |
| 11 | 8.56 | Sol | 9 | 98 | Yay | zikzak çıkışı |
| 12 | 9.10 | Sol | 10 | 99 | Yay | zikzak çıkışı |
| 13 | 9.79 | Sağ | 3 | 99 | Yay | zikzak 3. köşe |
| 14 | 10.31 | Sağ | 12 | 98 | Yay | zikzak 3. köşe |
| 15 | 10.72 | Sağ | 0 | 0 | Keskin | zikzak 3. köşe |
| 16 | 11.22 | Sağ | 2 | 99 | Yay | zikzak 3. köşe |
| 17 | 11.69 | Sol | 11 | 0 | Keskin | Konum belirsiz |
| 18 | 12.23 | Sol | 0 | 98 | Yay | Konum belirsiz |
| 19 | 13.28 | Sol | 18 | 18 | Keskin | Konum belirsiz |
| 20 | 14.31 | Sol | 13 | 99 | Yay | Konum belirsiz |
| 21 | 15.81 | Sol | 37 | 2 | Keskin | Konum belirsiz |
| 22 | 16.81 | Sağ | 13 | 99 | Yay | Konum belirsiz |
| 23 | 18.15 | Sağ | 1 | 51 | Yay | yuvarlak kare girişi |
| 24 | 18.72 | Sağ | 21 | 98 | Yay | yuvarlak kare girişi |
| 25 | 19.06 | Sağ | 2 | 89 | Yay | sol alt yuvarlak köşe 2 |
| 26 | 19.92 | Sol | 30 | 99 | Yay | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 2.12 | 2.12 | Sol | 44 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 2.41 | 2.41 | Sol | 72 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 2.54 | 2.54 | Sol | 30 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.57 | 2.57 | Sol | 30 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.47 | 3.47 | Sağ | 43 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 3.50 | 3.50 | Sağ | 51 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 3.80 | 3.80 | Sağ | 69 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 3.84 | 3.84 | Sağ | 42 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 4.09 | 4.09 | Sağ | 29 | altı | yuvarlak kare girişi | 4.09 sn dönüş başladı (okuma 29), 23° / 207 ms |
| 4.13 | 4.13 | Sağ | 41 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 4.19 | 4.20 | Sağ | 26 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 4.25 | 4.25 | Sağ | 57 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 4.45 | 4.45 | Sağ | 39 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 4.84 | 4.84 | Sağ | 53 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.12 | 5.12 | Sağ | 10 | altı | Konum belirsiz | 5.12 sn dönüş başladı (okuma 10), 19° / 171 ms |
| 5.17 | 5.19 | Sağ | 22 | altı | Konum belirsiz | Yeni dönüş yok |
| 5.25 | 5.25 | Sağ | 69 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 6.14 | 6.14 | Sol | 63 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 6.43 | 6.43 | Sol | 13 | altı | Konum belirsiz | Yeni dönüş yok |
| 6.46 | 6.46 | Sol | 23 | altı | Konum belirsiz | Yeni dönüş yok |
| 6.73 | 6.73 | Sol | 38 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 6.83 | 6.83 | Sol | 38 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 7.69 | 7.69 | Sol | 34 | altı | sol kenar köşesi | 7.69 sn dönüş başladı (okuma 34), 68° / 336 ms, keskin köşe |
| 7.72 | 7.72 | Sol | 22 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 7.95 | 7.95 | Sol | 73 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 7.99 | 7.99 | Sol | 23 | altı | Konum belirsiz | Yeni dönüş yok |
| 8.22 | 8.22 | Sol | 51 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 8.39 | 8.39 | Sol | 8 | altı | zikzak çıkışı | Yeni dönüş yok |
| 8.56 | 8.56 | Sol | 9 | altı | zikzak çıkışı | 8.56 sn dönüş başladı (okuma 9), 43° / 365 ms, keskin köşe |
| 8.85 | 8.85 | Sol | 65 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 8.87 | 8.87 | Sol | 13 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.10 | 9.10 | Sol | 10 | altı | zikzak çıkışı | 9.10 sn dönüş başladı (okuma 10), 21° / 227 ms, keskin köşe |
| 9.25 | 9.25 | Sol | 22 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 9.28 | 9.28 | Sol | 31 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 9.78 | 9.78 | Sağ | 53 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.82 | 9.82 | Sağ | 20 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 10.04 | 10.04 | Sağ | 25 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.30 | 10.31 | Sağ | 12 | altı | zikzak 3. köşe | 10.31 sn dönüş başladı (okuma 12), 18° / 179 ms, keskin köşe |
| 10.35 | 10.38 | Sağ | 11 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.43 | 10.43 | Sağ | 44 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.72 | 10.72 | Sağ | 53 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.75 | 10.75 | Sağ | 70 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.97 | 10.97 | Sağ | 10 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 10.99 | 10.99 | Sağ | 17 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 11.25 | 11.25 | Sağ | 70 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 11.38 | 11.38 | Sağ | 54 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 11.42 | 11.42 | Sağ | 61 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.69 | 11.69 | Sol | 11 | altı | Konum belirsiz | 11.69 sn dönüş başladı (okuma 11), 61° / 355 ms |
| 12.23 | 12.23 | Sol | 49 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.26 | 12.26 | Sol | 52 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.38 | 12.38 | Sol | 29 | altı | Konum belirsiz | Yeni dönüş yok |
| 12.40 | 12.40 | Sol | 44 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.28 | 13.28 | Sol | 18 | altı | Konum belirsiz | 13.28 sn dönüş başladı (okuma 18), 130° / 593 ms |
| 13.30 | 13.30 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 13.83 | 13.83 | Sol | 63 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.30 | 14.31 | Sol | 13 | altı | Konum belirsiz | 14.31 sn dönüş başladı (okuma 13), 16° / 156 ms |
| 14.41 | 14.41 | Sol | 9 | altı | Konum belirsiz | Yeni dönüş yok |
| 15.81 | 15.81 | Sol | 37 | üstü veya eşit | Konum belirsiz | 15.81 sn dönüş başladı (okuma 37), 0° / 18 ms |
| 15.82 | 15.82 | Sağ | 40 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.86 | 15.86 | Sağ | 50 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 16.80 | 16.81 | Sağ | 13 | altı | Konum belirsiz | 16.81 sn dönüş başladı (okuma 13), 172° / 806 ms |
| 16.86 | 16.86 | Sağ | 47 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 18.14 | 18.14 | Sağ | 68 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.17 | 18.17 | Sağ | 60 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.45 | 18.45 | Sağ | 55 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.48 | 18.48 | Sağ | 55 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.72 | 18.72 | Sağ | 21 | altı | yuvarlak kare girişi | 18.72 sn dönüş başladı (okuma 21), 33° / 240 ms |
| 18.76 | 18.77 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.85 | 18.85 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.91 | 18.92 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.05 | 19.05 | Sağ | 68 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.08 | 19.08 | Sağ | 26 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.42 | 19.42 | Sağ | 19 | altı | Konum belirsiz | Yeni dönüş yok |
| 19.45 | 19.45 | Sağ | 21 | altı | Konum belirsiz | Yeni dönüş yok |
| 19.88 | 19.93 | Sol | 13 | altı | Konum belirsiz | 19.92 sn dönüş başladı (okuma 30), 7° / 187 ms |
| 19.97 | 20.03 | Sağ | 12 | altı | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
34 L90S 0.0, 33 L45S 1.1, 32 R90S 1.1, 31 L90S 1.1, 30 R90S 1.1, 29 L45S 1.1, 28 L90S 1.1, 27 X 1.1, 26 L90C 2.6, 25 L90C 2.6, 24 L90C 2.6, 23 X 2.7, 22 R90C 3.6

Gorseller:
- docs/analiz/pyb2_yay_v2_065_ccw_kosu1/pyb2-v2-065-ccw-k1_kart.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu1/pyb2-v2-065-ccw-k1_donusler.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu1/pyb2-v2-065-ccw-k1_genel.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu1/pyb2-v2-065-ccw-k1_yon.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu1/pyb2-v2-065-ccw-k1_olay1.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu1/pyb2-v2-065-ccw-k1_olay2.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu1/pyb2-v2-065-ccw-k1_olay3.png
- docs/analiz/pyb2_yay_v2_065_ccw_kosu1/pyb2-v2-065-ccw-k1_olay4.png
