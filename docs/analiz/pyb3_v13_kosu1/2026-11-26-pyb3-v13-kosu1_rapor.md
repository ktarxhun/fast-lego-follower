# Kosu analizi: 2026-11-26-pyb3-v13-kosu1

Kaynak: YOGUN bellek kaydi (1314 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 14.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 20.
Hizalama: robot ve rota yonu arasinda ortalama 4.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 4563 / 14096 mm ilerledi).
Son durum: DUR. Donus 17 (kose 15, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 3.0 sn. Ani teker komut degisimi 57 (4.0/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (12.01 - 13.22 sn)
Yer: rota 4352 mm: onceki eleman 3 R60S (260 mm geride), sonraki 1 L90S (344 mm ileride)
- 300 mm robot yolunda rota 16 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -70 ms robotun SAGINDA 12 mm, -58 ms robotun SAGINDA 12 mm, -46 ms robotun SAGINDA 12 mm, -33 ms robotun SAGINDA 12 mm, -23 ms robotun SAGINDA 11 mm
```
    -113 ms T        D/C/E/F  99  98   0  98  komut    0/1000  yon    +35 rota    +29 hata   +6  rota  4351 mm
    -103 ms T        D/C/E/F  99  98   0  98  komut    0/1000  yon    +33 rota    +28 hata   +6  rota  4352 mm
     -91 ms T        D/C/E/F  99  98   0  98  komut  516/ 483  yon    +32 rota    +28 hata   +4  rota  4352 mm
     -80 ms T        D/C/E/F  99  98   0  98  komut  649/ 450  yon    +31 rota    +27 hata   +4  rota  4352 mm
     -70 ms T        D/C/E/F  99  98   0  98  komut  781/ 418  yon    +31 rota    +27 hata   +3  rota  4352 mm
     -58 ms T        D/C/E/F  99  97   0  98  komut  836/ 363  yon    +31 rota    +28 hata   +3  rota  4352 mm
     -46 ms T        D/C/E/F  99  96   0  98  komut  905/ 294  yon    +31 rota    +28 hata   +3  rota  4352 mm
     -33 ms T        D/C/E/F  99  96   3  99  komut  908/ 291  yon    +32 rota    +28 hata   +4  rota  4352 mm
     -23 ms T        D/C/E/F  98  96  40  99  komut  790/ 409  yon    +32 rota    +28 hata   +4  rota  4352 mm
     -11 ms T        D/C/E/F  98  96  85  97  komut  680/ 519  yon    +33 rota    +28 hata   +5  rota  4352 mm
      +0 ms T        D/C/E/F  97  96  98  62  komut  714/ 485  yon    +33 rota    +28 hata   +5  rota  4352 mm
      +4 ms SAG_BAS  D/C/E/F  97  96  98  19  komut  600/-1000  yon    +33 rota    +28 hata   +6  rota  4352 mm
     +15 ms SAG      D/C/E/F  96  95  98   0  komut  600/   0  yon    +33 rota    +28 hata   +6  rota  4352 mm
     +25 ms SAG      D/C/E/F  96  95  99   0  komut  600/   0  yon    +33 rota    +28 hata   +5  rota  4352 mm
     +36 ms SAG      D/C/E/F  95  95  99   0  komut  600/   0  yon    +33 rota    +28 hata   +5  rota  4352 mm
     +47 ms SAG      D/C/E/F  95  95  99   0  komut  600/   0  yon    +32 rota    +28 hata   +4  rota  4352 mm
     +57 ms SAG      D/C/E/F  95  95  99   0  komut  600/   0  yon    +31 rota    +28 hata   +3  rota  4352 mm
     +67 ms SAG      D/C/E/F  95  95  99   0  komut  600/   0  yon    +30 rota    +27 hata   +3  rota  4352 mm
     +78 ms SAG      D/C/E/F  95  94  99   0  komut  600/   0  yon    +29 rota    +29 hata   +0  rota  4352 mm
     +88 ms SAG      D/C/E/F  95  94  99   0  komut  600/   0  yon    +27 rota    +28 hata   -1  rota  4352 mm
     +98 ms SAG      D/C/E/F  95  94  99   0  komut  600/   0  yon    +25 rota    +28 hata   -3  rota  4352 mm
    +109 ms SAG      D/C/E/F  95  94  98   3  komut  600/   0  yon    +22 rota    +26 hata   -4  rota  4353 mm
    +119 ms SAG      D/C/E/F  96  95  98  61  komut  600/   0  yon    +20 rota    +23 hata   -3  rota  4356 mm
    +130 ms SAG      D/C/E/F  96  95  98 100  komut  600/   0  yon    +16 rota    +19 hata   -2  rota  4358 mm
    +141 ms SAG      D/C/E/F  96  96   0 100  komut  600/   0  yon    +13 rota    +15 hata   -1  rota  4361 mm
    +143 ms SAG      D/C/E/F  96  96   0 100  komut  600/   0  yon    +13 rota    +15 hata   -1  rota  4361 mm
    +161 ms SAG_BIT  D/C/E/F  96  97   0 100  komut    0/1000  yon    +11 rota    +13 hata   -1  rota  4363 mm
    +171 ms T        D/C/E/F  98  98  99 100  komut    0/1000  yon     +3 rota     +6 hata   -3  rota  4368 mm
    +184 ms T        D/C/E/F  98  45  99 100  komut    0/1000  yon     -1 rota     +6 hata   -6  rota  4368 mm
    +194 ms T        D/C/E/F  99   0  99 100  komut    0/1000  yon     -3 rota     +7 hata  -10  rota  4368 mm
    +204 ms T        D/C/E/F  99   7  99 100  komut    0/1000  yon     -6 rota     +7 hata  -13  rota  4368 mm
    +217 ms T        D/C/E/F  68 100  99 100  komut   67/1000  yon     -9 rota     +7 hata  -15  rota  4368 mm
    +227 ms T        D/C/E/F  11 100  99 100  komut   68/1000  yon    -11 rota     +7 hata  -17  rota  4368 mm
    +238 ms T        D/C/E/F   0 100 100 100  komut  187/1000  yon    -12 rota     +7 hata  -19  rota  4368 mm
    +248 ms T        D/C/E/F   0 100 100 100  komut  291/ 908  yon    -13 rota     +7 hata  -20  rota  4368 mm
    +258 ms T        D/C/E/F   0 100 100 100  komut  361/ 838  yon    -13 rota     +7 hata  -20  rota  4368 mm
    +270 ms T        D/C/E/F   0 100 100 100  komut  397/ 802  yon    -13 rota     +7 hata  -20  rota  4368 mm
    +280 ms T        D/C/E/F   0  99 100 100  komut  490/ 709  yon    -13 rota     +6 hata  -19  rota  4368 mm
    +292 ms T        D/C/E/F   0  99 100 100  komut  577/ 622  yon    -12 rota     +6 hata  -19  rota  4368 mm
    +303 ms T        D/C/E/F   0  98  99 100  komut  607/ 592  yon    -11 rota     +7 hata  -18  rota  4368 mm
    +314 ms T        D/C/E/F   1  96  99 100  komut  619/ 580  yon    -10 rota     +7 hata  -16  rota  4368 mm
    +326 ms SOL_BAS  D/C/E/F  25  96  98  99  komut -1000/ 600  yon     -8 rota     +7 hata  -15  rota  4368 mm
    +337 ms SOL      D/C/E/F  58  96  98  99  komut    0/ 600  yon     -7 rota     +7 hata  -13  rota  4368 mm
    +347 ms SOL      D/C/E/F  92  96  97  99  komut    0/ 600  yon     -5 rota     +7 hata  -12  rota  4368 mm
    +357 ms SOL      D/C/E/F  99  76  97  99  komut    0/ 600  yon     -4 rota     +7 hata  -10  rota  4368 mm
    +367 ms SOL      D/C/E/F  98  45  97  99  komut    0/ 600  yon     -3 rota     +7 hata   -9  rota  4368 mm
    +377 ms SOL      D/C/E/F  98  15  97 100  komut    0/ 600  yon     -2 rota     +7 hata   -8  rota  4368 mm
    +387 ms SOL      D/C/E/F  98   0  97 100  komut    0/ 600  yon     -0 rota     +7 hata   -7  rota  4368 mm
    +397 ms SOL      D/C/E/F  98   0  98 100  komut    0/ 600  yon     +1 rota     +7 hata   -6  rota  4368 mm
    +407 ms SOL      D/C/E/F  97   0  98 100  komut    0/ 600  yon     +2 rota     +7 hata   -4  rota  4368 mm
    +417 ms SOL      D/C/E/F  97   0  98 100  komut    0/ 600  yon     +4 rota     +7 hata   -3  rota  4368 mm
    +427 ms SOL      D/C/E/F  97   8  99 100  komut    0/ 600  yon     +5 rota     +7 hata   -2  rota  4368 mm
    +437 ms SOL      D/C/E/F  96  46  99 100  komut    0/ 600  yon     +6 rota     +7 hata   -0  rota  4368 mm
    +448 ms SOL      D/C/E/F  96  91  99 100  komut    0/ 600  yon     +8 rota     +6 hata   +1  rota  4368 mm
    +458 ms SOL      D/C/E/F  96  96  99 100  komut    0/ 600  yon     +9 rota     +6 hata   +3  rota  4368 mm
    +469 ms SOL      D/C/E/F  96  96  57 100  komut    0/ 600  yon    +11 rota     +6 hata   +5  rota  4368 mm
    +474 ms SOL      D/C/E/F  96  96  12 100  komut    0/ 600  yon    +12 rota     +7 hata   +5  rota  4368 mm
    +487 ms SOL_BIT  D/C/E/F  96  97   0 100  komut 1000/   0  yon    +14 rota     +6 hata   +8  rota  4368 mm
    +499 ms T        D/C/E/F  96  97   0  99  komut 1000/ -92  yon    +16 rota     +7 hata   +9  rota  4368 mm
    +509 ms T        D/C/E/F  96  97  59  99  komut  995/ 104  yon    +18 rota     +7 hata  +11  rota  4368 mm
    +521 ms T        D/C/E/F  96  96  99  89  komut  894/ 305  yon    +20 rota     +7 hata  +13  rota  4368 mm
    +533 ms T        D/C/E/F  96  96  98  32  komut  997/ 202  yon    +22 rota     +7 hata  +15  rota  4368 mm
    +546 ms T        D/C/E/F  97  96  97   0  komut 1000/ 159  yon    +24 rota     +7 hata  +17  rota  4368 mm
    +557 ms T        D/C/E/F  97  96  95   0  komut  984/ 215  yon    +25 rota     +7 hata  +18  rota  4368 mm
    +569 ms T        D/C/E/F  97  96  95  12  komut  845/ 354  yon    +26 rota     +7 hata  +19  rota  4368 mm
    +582 ms T        D/C/E/F  98  97  95  37  komut  689/ 510  yon    +26 rota     +7 hata  +19  rota  4368 mm
    +593 ms T        D/C/E/F  99  98  95  59  komut  557/ 642  yon    +26 rota     +7 hata  +19  rota  4368 mm
    +603 ms T        D/C/E/F  99  98  96  47  komut  545/ 654  yon    +25 rota     +7 hata  +18  rota  4368 mm
    +613 ms T        D/C/E/F  99  98  95  35  komut  536/ 663  yon    +24 rota     +7 hata  +17  rota  4368 mm
    +623 ms SAG_BAS  D/C/E/F  99  99  95  19  komut  600/-1000  yon    +23 rota     +7 hata  +16  rota  4368 mm
    +633 ms SAG      D/C/E/F  99  99  96   3  komut  600/   0  yon    +22 rota     +7 hata  +15  rota  4368 mm
    +644 ms SAG      D/C/E/F  99  99  97   0  komut  600/   0  yon    +20 rota     +7 hata  +13  rota  4368 mm
    +654 ms SAG      D/C/E/F  99  99  98   0  komut  600/   0  yon    +19 rota     +7 hata  +12  rota  4368 mm
    +664 ms SAG      D/C/E/F  99  99  98   0  komut  600/   0  yon    +17 rota     +7 hata  +10  rota  4368 mm
    +676 ms SAG      D/C/E/F  99  99  98   0  komut  600/   0  yon    +16 rota     +7 hata   +9  rota  4368 mm
    +686 ms SAG      D/C/E/F  99  99  98   8  komut  600/   0  yon    +14 rota     +7 hata   +7  rota  4368 mm
    +697 ms SAG      D/C/E/F  99  99  99  42  komut  600/   0  yon    +12 rota     +6 hata   +6  rota  4368 mm
    +707 ms SAG      D/C/E/F  99  98  99  80  komut  600/   0  yon    +10 rota     +6 hata   +4  rota  4368 mm
    +717 ms SAG      D/C/E/F  99  98  80  99  komut  600/   0  yon     +9 rota     +7 hata   +2  rota  4368 mm
    +727 ms SAG      D/C/E/F  99  97  33  99  komut  600/   0  yon     +7 rota     +6 hata   +0  rota  4368 mm
    +729 ms SAG      D/C/E/F  99  97  33  99  komut  600/   0  yon     +7 rota     +6 hata   +0  rota  4368 mm
    +741 ms SAG_BIT  D/C/E/F  98  96   2  99  komut    0/1000  yon     +4 rota     +7 hata   -3  rota  4368 mm
    +751 ms T        D/C/E/F  98  96   0  99  komut    0/1000  yon     +2 rota     +7 hata   -5  rota  4368 mm
    +761 ms T        D/C/E/F  97  96   0  98  komut    0/1000  yon     +0 rota     +6 hata   -6  rota  4368 mm
    +772 ms T        D/C/E/F  94  96  15  98  komut    0/1000  yon     -2 rota     +7 hata   -9  rota  4368 mm
    +784 ms T        D/C/E/F  97  96  97  98  komut    0/1000  yon     -4 rota     +7 hata  -11  rota  4368 mm
    +794 ms T        D/C/E/F  97  67  96  97  komut   78/ 921  yon     -6 rota     +6 hata  -12  rota  4368 mm
    +804 ms T        D/C/E/F  97  11  95  97  komut   64/1000  yon     -8 rota     +6 hata  -13  rota  4368 mm
    +814 ms T        D/C/E/F  98   0  95  96  komut  209/ 990  yon     -8 rota     +7 hata  -15  rota  4368 mm
    +824 ms T        D/C/E/F  66   0  95  96  komut  289/ 910  yon     -9 rota     +6 hata  -15  rota  4368 mm
    +835 ms T        D/C/E/F  24   0  96  96  komut  334/ 865  yon     -9 rota     +7 hata  -16  rota  4368 mm
    +846 ms T        D/C/E/F   1   1  96  97  komut  384/ 815  yon     -8 rota     +6 hata  -15  rota  4368 mm
    +858 ms T        D/C/E/F   0   0  96  97  komut  452/ 747  yon     -7 rota     +7 hata  -14  rota  4368 mm
    +870 ms T        D/C/E/F   0   1  96  97  komut  525/ 674  yon     -5 rota     +6 hata  -11  rota  4368 mm
    +881 ms T        D/C/E/F   0   0  96  97  komut  574/ 625  yon     -3 rota     +6 hata   -9  rota  4368 mm
    +891 ms T        D/C/E/F  12   2  97  97  komut  626/ 573  yon     -1 rota     +7 hata   -8  rota  4368 mm
    +903 ms T        D/C/E/F  35  25  83  97  komut  791/ 408  yon     +1 rota     +7 hata   -6  rota  4368 mm
    +915 ms T        D/C/E/F  63  68  75  97  komut  988/ 211  yon     +4 rota     +7 hata   -3  rota  4368 mm
    +925 ms T        D/C/E/F  84  99  97  97  komut 1000/ 196  yon     +6 rota     +7 hata   -1  rota  4368 mm
    +935 ms T        D/C/E/F  98  98  96  97  komut  927/ 272  yon     +8 rota     +6 hata   +1  rota  4368 mm
    +948 ms T        D/C/E/F  98  97  95  97  komut  914/ 285  yon    +10 rota     +7 hata   +3  rota  4368 mm
    +960 ms T        D/C/E/F  98  96  94  96  komut  891/ 308  yon    +12 rota     +7 hata   +5  rota  4368 mm
    +972 ms T        D/C/E/F  98  96  94  97  komut  782/ 417  yon    +13 rota     +7 hata   +6  rota  4368 mm
    +983 ms T        D/C/E/F  99  97  95  97  komut  737/ 462  yon    +14 rota     +7 hata   +7  rota  4368 mm
    +993 ms T        D/C/E/F  99  97  95  97  komut  715/ 484  yon    +15 rota     +7 hata   +8  rota  4368 mm
   +1004 ms T        D/C/E/F  99  97  94  97  komut  647/ 552  yon    +15 rota     +7 hata   +9  rota  4368 mm
   +1014 ms T        D/C/E/F  99  96  94  97  komut  606/ 593  yon    +15 rota     +7 hata   +9  rota  4368 mm
   +1037 ms T        D/C/E/F  99  98  95  97  komut  501/ 698  yon    +15 rota     +7 hata   +8  rota  4368 mm
   +1048 ms T        D/C/E/F  99  99  96  97  komut  456/ 743  yon    +14 rota     +7 hata   +7  rota  4368 mm
   +1058 ms T        D/C/E/F  99  99  97  97  komut  421/ 778  yon    +13 rota     +7 hata   +6  rota  4368 mm
   +1070 ms T        D/C/E/F  99  99  97  97  komut  437/ 762  yon    +12 rota     +7 hata   +5  rota  4368 mm
   +1082 ms T        D/C/E/F  99  98  98  97  komut  422/ 777  yon    +11 rota     +7 hata   +4  rota  4368 mm
   +1092 ms T        D/C/E/F  99  98  98  97  komut  441/ 758  yon    +10 rota     +7 hata   +4  rota  4368 mm
   +1105 ms T        D/C/E/F  99  98  98  97  komut  472/ 727  yon     +9 rota     +7 hata   +3  rota  4368 mm
   +1115 ms T        D/C/E/F  98  97  98  97  komut  522/ 677  yon     +9 rota     +7 hata   +2  rota  4368 mm
   +1126 ms T        D/C/E/F  98  96  98  97  komut  535/ 664  yon     +8 rota     +7 hata   +2  rota  4368 mm
   +1138 ms T        D/C/E/F  97  95  98  97  komut  576/ 623  yon     +8 rota     +7 hata   +1  rota  4368 mm
   +1148 ms T        D/C/E/F  97  94  98  97  komut  602/ 597  yon     +8 rota     +7 hata   +1  rota  4368 mm
   +1159 ms T        D/C/E/F  97  93  98  97  komut  632/ 567  yon     +8 rota     +7 hata   +1  rota  4368 mm
   +1170 ms T        D/C/E/F  96  93  97  98  komut  651/ 548  yon     +8 rota     +7 hata   +2  rota  4368 mm
   +1181 ms T        D/C/E/F  95  93  96  98  komut  666/ 533  yon     +9 rota     +7 hata   +2  rota  4368 mm
   +1192 ms T        D/C/E/F  95  93  96  98  komut  681/ 518  yon     +9 rota     +7 hata   +2  rota  4368 mm
   +1204 ms T        D/C/E/F  95  93  96  98  komut  675/ 524  yon     +9 rota     +5 hata   +5  rota  4372 mm
   +1215 ms T        D/C/E/F  96  93  96  98  komut  671/ 528  yon    +10 rota     +1 hata   +9  rota  4380 mm
   +1225 ms T        D/C/E/F  96  93  97  98  komut  647/ 552  yon    +10 rota     +0 hata  +10  rota  4385 mm
   +1236 ms T        D/C/E/F  95  94  96  98  komut  628/ 571  yon    +10 rota     -0 hata  +11  rota  4390 mm
   +1248 ms T        D/C/E/F  95  95  97  98  komut  598/ 601  yon    +11 rota     +0 hata  +10  rota  4395 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  526 | 17.2 /  4.8 |  6.5 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  522 | 20.8 /  5.5 | 10.0 | 4 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  495 | 15.6 /  5.2 |  3.7 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  152 |  5.3 /  1.3 |  0.0 | 0 |  99% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.79 | SOL |  +55 |  253 | 10 L90C (-13) | kose | 5/98/95/97
  2.27 | SOL |  +21 |  136 | 10 L90C (+120) | kose | 28/97/97/99
  3.66 | SAG |  -61 |  266 | 9 R90C (-10) | kose | 97/95/99/0
  4.13 | SAG |  -20 |  130 | 9 R90C (+128) | kose | 95/93/95/20
  4.70 | SAG |  -43 |  180 | 8 R90C (-12) | kose | 99/98/99/32
  5.08 | SAG |  -27 |  166 | 8 R90C (+92) | kose | 99/99/63/0
  6.60 | SOL |  +38 |  199 | 7 L90C (+0) | kose | 2/99/97/97
  7.00 | SOL |  +27 |  162 | 7 L90C (+96) | kose | 11/53/99/97
  8.41 | SOL |  +42 |  197 | 5 L90C (-6) | kose | 11/99/99/99
  8.81 | SOL |  +27 |  160 | 5 L90C (+104) | kose | 20/98/95/99
  9.13 | SAG |  -18 |  112 | 5 L90C (+205) | ters_kipirti | 97/97/98/2
  9.55 | SOL |  +43 |  203 | 4 L60S (-30) | kose | 31/4/99/98
 10.66 | SAG |  -35 |  179 | 3 R60S (-19) | kose | 98/97/21/31
 11.60 | SAG |  -50 |  267 | 2 R90S (-33) | kose | 98/3/30/13
 12.02 | SAG |  -22 |  157 | 2 R90S (+44) | kose | 97/96/98/19
 12.34 | SOL |  +22 |  161 | 2 R90S (+60) | ters_kipirti | 25/96/98/99
 12.63 | SAG |  -19 |  118 | 2 R90S (+60) | kose | 99/99/95/19

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 17 tetik, 3 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.79 | Sol | 5 | 98 | Yay | S viraj sonu |
| 2 | 2.27 | Sol | 28 | 97 | Yay | S viraj sonu |
| 3 | 3.66 | Sağ | 0 | 99 | Yay | S viraj 2 |
| 4 | 4.13 | Sağ | 20 | 95 | Yay | S viraj 2 |
| 5 | 4.70 | Sağ | 32 | 99 | Yay | S viraj 1 |
| 6 | 5.08 | Sağ | 0 | 63 | Yay | S viraj 1 |
| 7 | 6.60 | Sol | 2 | 99 | Yay | kesikli bölümün alt köşesi |
| 8 | 7.00 | Sol | 11 | 53 | Yay | kesikli bölümün alt köşesi |
| 9 | 8.41 | Sol | 11 | 99 | Yay | sağ üst yuvarlak köşe |
| 10 | 8.81 | Sol | 20 | 98 | Yay | sağ üst yuvarlak köşe |
| 11 | 9.13 | Sağ | 2 | 98 | Yay | sağ üst yuvarlak köşe |
| 12 | 9.55 | Sol | 31 | 4 | Keskin | çapraz sonu |
| 13 | 10.66 | Sağ | 31 | 21 | Keskin | çapraz başlangıcı |
| 14 | 11.60 | Sağ | 13 | 30 | Keskin | iç basamak |
| 15 | 12.02 | Sağ | 19 | 98 | Yay | iç basamak |
| 16 | 12.34 | Sol | 25 | 96 | Yay | iç basamak |
| 17 | 12.63 | Sağ | 19 | 95 | Yay | iç basamak |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.76 | 1.76 | Sol | 58 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.78 | 1.78 | Sol | 46 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.83 | 1.83 | Sol | 41 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.99 | 2.00 | Sol | 15 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.03 | 2.03 | Sol | 31 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.26 | 2.27 | Sol | 28 | altı | S viraj sonu | 2.27 sn dönüş başladı (okuma 28), 21° / 136 ms |
| 2.36 | 2.37 | Sol | 15 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.50 | 2.55 | Sağ | 32 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.65 | 3.65 | Sağ | 39 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.69 | 3.70 | Sağ | 17 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.86 | 3.86 | Sağ | 43 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.89 | 3.89 | Sağ | 24 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.12 | 4.13 | Sağ | 20 | altı | S viraj 2 | 4.13 sn dönüş başladı (okuma 20), 20° / 130 ms |
| 4.22 | 4.22 | Sağ | 25 | altı | S viraj 1 | Yeni dönüş yok |
| 4.34 | 4.37 | Sol | 8 | altı | S viraj 1 | Yeni dönüş yok |
| 4.39 | 4.41 | Sol | 8 | altı | S viraj 1 | Yeni dönüş yok |
| 4.69 | 4.70 | Sağ | 32 | altı | S viraj 1 | 4.70 sn dönüş başladı (okuma 32), 43° / 180 ms |
| 4.75 | 4.81 | Sağ | 20 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.86 | 4.86 | Sağ | 22 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.08 | 5.08 | Sağ | 35 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.12 | 5.17 | Sağ | 9 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.22 | 5.22 | Sağ | 44 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.33 | 5.38 | Sol | 34 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.59 | 6.59 | Sol | 65 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.62 | 6.62 | Sol | 41 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.73 | 6.73 | Sol | 53 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.78 | 6.78 | Sol | 44 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.00 | 7.00 | Sol | 11 | altı | kesikli bölümün alt köşesi | 7.00 sn dönüş başladı (okuma 11), 27° / 162 ms |
| 7.04 | 7.05 | Sol | 22 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.13 | 7.13 | Sol | 19 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.24 | 7.26 | Sağ | 14 | altı | kesikli bölüm | Yeni dönüş yok |
| 7.31 | 7.32 | Sağ | 18 | altı | kesikli bölüm | Yeni dönüş yok |
| 8.41 | 8.41 | Sol | 11 | altı | sağ üst yuvarlak köşe | 8.41 sn dönüş başladı (okuma 11), 42° / 197 ms |
| 8.43 | 8.43 | Sol | 58 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 8.56 | 8.56 | Sol | 22 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 8.60 | 8.60 | Sol | 52 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 8.80 | 8.81 | Sol | 20 | altı | sağ üst yuvarlak köşe | 8.81 sn dönüş başladı (okuma 20), 27° / 160 ms |
| 8.94 | 8.94 | Sol | 69 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 9.05 | 9.05 | Sağ | 32 | altı | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 9.14 | 9.15 | Sağ | 8 | altı | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.32 | 9.35 | Sol | 51 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 9.55 | 9.55 | Sol | 31 | altı | çapraz sonu | 9.55 sn dönüş başladı (okuma 31), 43° / 203 ms, keskin köşe |
| 9.60 | 9.60 | Sol | 64 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 9.71 | 9.71 | Sol | 58 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 9.74 | 9.74 | Sol | 48 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 9.84 | 9.85 | Sağ | 36 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 9.90 | 9.92 | Sağ | 17 | altı | çapraz sonu sonrası | Yeni dönüş yok |
| 10.66 | 10.68 | Sağ | 13 | altı | çapraz başlangıcı | 10.66 sn dönüş başladı (okuma 31), 35° / 179 ms, keskin köşe |
| 10.81 | 10.82 | Sağ | 12 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 11.60 | 11.60 | Sağ | 13 | altı | iç basamak | 11.60 sn dönüş başladı (okuma 13), 50° / 267 ms, keskin köşe |
| 11.62 | 11.62 | Sağ | 8 | altı | iç basamak | Yeni dönüş yok |
| 11.81 | 11.81 | Sağ | 56 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 12.01 | 12.02 | Sağ | 19 | altı | iç basamak | 12.02 sn dönüş başladı (okuma 19), 22° / 157 ms, keskin köşe |
| 12.13 | 12.13 | Sağ | 61 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 12.23 | 12.24 | Sol | 11 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 12.34 | 12.35 | Sol | 25 | altı | iç basamak | 12.34 sn dönüş başladı (okuma 25), 22° / 161 ms, keskin köşe |
| 12.54 | 12.54 | Sağ | 32 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 12.58 | 12.63 | Sağ | 12 | altı | iç basamak | 12.63 sn dönüş başladı (okuma 19), 19° / 118 ms, keskin köşe |
| 12.70 | 12.71 | Sağ | 8 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 12.84 | 12.85 | Sol | 24 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 12.90 | 12.93 | Sol | 12 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.7, 8 R90C 4.7, 7 L90C 6.6, 6 GAP 7.4, 5 L90C 8.4, 4 L60S 9.6, 3 R60S 10.7, 2 R90S 11.7

Gorseller:
- docs/analiz/pyb3_v13_kosu1/2026-11-26-pyb3-v13-kosu1_kart.png
- docs/analiz/pyb3_v13_kosu1/2026-11-26-pyb3-v13-kosu1_donusler.png
- docs/analiz/pyb3_v13_kosu1/2026-11-26-pyb3-v13-kosu1_genel.png
- docs/analiz/pyb3_v13_kosu1/2026-11-26-pyb3-v13-kosu1_yon.png
- docs/analiz/pyb3_v13_kosu1/2026-11-26-pyb3-v13-kosu1_olay1.png
