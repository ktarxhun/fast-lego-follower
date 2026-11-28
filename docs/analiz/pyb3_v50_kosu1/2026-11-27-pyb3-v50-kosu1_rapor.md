# Kosu analizi: 2026-11-27-pyb3-v50-kosu1

Kaynak: YOGUN bellek kaydi (645 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 7.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 20.
Hizalama: robot ve rota yonu arasinda ortalama 3.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2497 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 7 (kose 6, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 2.1 sn. Ani teker komut degisimi 16 (2.2/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (3.90 - 5.14 sn)
Yer: rota 1688 mm: onceki eleman 10 L90C (560 mm geride), sonraki 8 R90C (140 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -50 ms robotun SAGINDA 35 mm, -40 ms robotun SAGINDA 34 mm, -30 ms robotun SAGINDA 34 mm, -20 ms robotun SAGINDA 34 mm, -10 ms robotun SAGINDA 34 mm
```
    -103 ms SAG      D/C/E/F  99  96  95   0  komut  511/  52  yon    +31 rota    +31 hata   +1  rota  1672 mm
     -93 ms SAG      D/C/E/F  99  96  95   0  komut  511/  52  yon    +31 rota    +31 hata   -0  rota  1672 mm
     -81 ms SAG      D/C/E/F  99  96  96   0  komut  511/  52  yon    +30 rota    +31 hata   -1  rota  1672 mm
     -70 ms SAG      D/C/E/F  98  97  97   0  komut  511/  52  yon    +30 rota    +30 hata   -0  rota  1674 mm
     -60 ms SAG      D/C/E/F  98  97  97   3  komut  511/  52  yon    +29 rota    +28 hata   +1  rota  1678 mm
     -50 ms SAG      D/C/E/F  98  96  97   5  komut  511/  52  yon    +28 rota    +26 hata   +2  rota  1681 mm
     -40 ms SAG      D/C/E/F  97  96  98   3  komut  511/  52  yon    +26 rota    +25 hata   +2  rota  1683 mm
     -30 ms SAG      D/C/E/F  97  96  98   0  komut  511/  52  yon    +25 rota    +23 hata   +2  rota  1687 mm
     -20 ms SAG      D/C/E/F  97  96  98   0  komut  511/  52  yon    +22 rota    +21 hata   +1  rota  1688 mm
     -10 ms SAG      D/C/E/F  96  96  99   0  komut  511/  52  yon    +20 rota    +22 hata   -2  rota  1688 mm
      +0 ms SAG      D/C/E/F  96  96  99  24  komut  511/  52  yon    +18 rota    +22 hata   -4  rota  1688 mm
     +10 ms SAG      D/C/E/F  96  96  99  99  komut  511/  52  yon    +15 rota    +22 hata   -7  rota  1688 mm
     +18 ms SAG      D/C/E/F  96  96  36  99  komut  511/  52  yon    +12 rota    +22 hata   -9  rota  1688 mm
     +31 ms SAG_BIT  D/C/E/F  96  96   0  99  komut  123/ 546  yon     +9 rota    +23 hata  -14  rota  1688 mm
     +41 ms T        D/C/E/F  97  96   0  98  komut  123/ 546  yon     +6 rota    +22 hata  -16  rota  1688 mm
     +54 ms T        D/C/E/F  97  96  60  98  komut  123/ 546  yon     +2 rota    +22 hata  -20  rota  1688 mm
     +66 ms T        D/C/E/F  97  97  96  97  komut  129/ 823  yon     -1 rota    +22 hata  -23  rota  1688 mm
     +79 ms T        D/C/E/F  97   0  96  97  komut  146/ 866  yon     -4 rota    +22 hata  -26  rota  1688 mm
     +92 ms T        D/C/E/F  98   0  96  96  komut  176/ 896  yon     -7 rota    +21 hata  -28  rota  1688 mm
    +102 ms T        D/C/E/F  99  37  94  96  komut  274/ 853  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +115 ms T        D/C/E/F  99  89  94  96  komut  508/ 620  yon    -10 rota    +22 hata  -31  rota  1688 mm
    +127 ms T        D/C/E/F  99  99  95  97  komut  530/ 598  yon    -10 rota    +22 hata  -32  rota  1688 mm
    +140 ms T        D/C/E/F 100  99  95  96  komut  568/ 560  yon    -11 rota    +22 hata  -32  rota  1688 mm
    +152 ms T        D/C/E/F  93  99  96  96  komut  568/ 560  yon    -11 rota    +22 hata  -32  rota  1688 mm
    +162 ms T        D/C/E/F  99  99  97  96  komut  593/ 535  yon    -10 rota    +22 hata  -32  rota  1688 mm
    +175 ms T        D/C/E/F 100  99  97  97  komut  602/ 526  yon    -10 rota    +22 hata  -32  rota  1688 mm
    +186 ms T        D/C/E/F 100  99  97  97  komut  608/ 520  yon    -10 rota    +22 hata  -31  rota  1688 mm
    +198 ms T        D/C/E/F 100  99  97  96  komut  629/ 499  yon     -9 rota    +22 hata  -31  rota  1688 mm
    +209 ms T        D/C/E/F 100  99  97  96  komut  582/ 546  yon     -9 rota    +22 hata  -31  rota  1688 mm
    +220 ms T        D/C/E/F  94  99  97  96  komut  602/ 526  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +231 ms T        D/C/E/F  90  98  97  96  komut  593/ 535  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +243 ms T        D/C/E/F  99  98  97  96  komut  557/ 570  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +253 ms T        D/C/E/F  97  98  97  97  komut  564/ 564  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +263 ms T        D/C/E/F  81  97  96  97  komut  540/ 588  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +276 ms T        D/C/E/F  63  96  95  97  komut  510/ 618  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +288 ms T        D/C/E/F  54  96  96  97  komut  500/ 628  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +300 ms T        D/C/E/F  42  96  95  97  komut  477/ 650  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +306 ms SOL_BAS  D/C/E/F  34  96  95  97  komut   52/ 511  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +317 ms SOL      D/C/E/F  40  96  95  97  komut   52/ 511  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +328 ms SOL      D/C/E/F  45  97  96  97  komut   52/ 511  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +338 ms SOL      D/C/E/F  45  97  96  97  komut   52/ 511  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +348 ms SOL      D/C/E/F  48  98  97  97  komut   52/ 511  yon     -8 rota    +22 hata  -30  rota  1688 mm
    +358 ms SOL      D/C/E/F  53  98  98  97  komut   52/ 511  yon     -8 rota    +22 hata  -29  rota  1688 mm
    +368 ms SOL      D/C/E/F  63  98  98  98  komut   52/ 511  yon     -7 rota    +22 hata  -29  rota  1688 mm
    +378 ms SOL      D/C/E/F  87  99  99  98  komut   52/ 511  yon     -7 rota    +22 hata  -29  rota  1688 mm
    +388 ms SOL      D/C/E/F  99  99  99  98  komut   52/ 511  yon     -6 rota    +21 hata  -28  rota  1688 mm
    +399 ms SOL      D/C/E/F  99  99  99  98  komut   52/ 511  yon     -5 rota    +22 hata  -27  rota  1688 mm
    +409 ms SOL      D/C/E/F  99  44  99  96  komut   52/ 511  yon     -4 rota    +22 hata  -26  rota  1688 mm
    +420 ms SOL      D/C/E/F  99   0  99  94  komut   52/ 511  yon     -2 rota    +22 hata  -24  rota  1688 mm
    +430 ms SOL      D/C/E/F  98   0  99  96  komut   52/ 511  yon     -0 rota    +22 hata  -23  rota  1688 mm
    +440 ms SOL      D/C/E/F  98  52  99  99  komut   52/ 511  yon     +2 rota    +22 hata  -20  rota  1688 mm
    +450 ms SOL      D/C/E/F  97  98 100  99  komut   52/ 511  yon     +4 rota    +22 hata  -18  rota  1688 mm
    +455 ms SOL      D/C/E/F  97  98  31  99  komut   52/ 511  yon     +5 rota    +21 hata  -16  rota  1688 mm
    +465 ms SOL_BIT  D/C/E/F  97  98   0  99  komut  546/ 123  yon     +8 rota    +22 hata  -14  rota  1688 mm
    +475 ms T        D/C/E/F  97  97   4 100  komut  836/ 116  yon    +10 rota    +21 hata  -11  rota  1688 mm
    +488 ms T        D/C/E/F  98  97  86  27  komut  866/ 146  yon    +13 rota    +22 hata   -9  rota  1688 mm
    +498 ms T        D/C/E/F  98  97  98   0  komut  896/ 176  yon    +15 rota    +23 hata   -7  rota  1688 mm
    +510 ms T        D/C/E/F  98  97  97   2  komut  924/ 204  yon    +18 rota    +22 hata   -4  rota  1688 mm
    +522 ms T        D/C/E/F  98  97  97  99  komut  781/ 347  yon    +20 rota    +22 hata   -1  rota  1688 mm
    +535 ms T        D/C/E/F  98  97  96  99  komut  763/ 364  yon    +22 rota    +22 hata   +1  rota  1688 mm
    +547 ms T        D/C/E/F  99  98  96  99  komut  675/ 452  yon    +24 rota    +22 hata   +2  rota  1688 mm
    +559 ms T        D/C/E/F 100  99  98 100  komut  653/ 475  yon    +25 rota    +22 hata   +3  rota  1688 mm
    +570 ms T        D/C/E/F 100  99  99 100  komut  624/ 504  yon    +25 rota    +22 hata   +4  rota  1688 mm
    +581 ms T        D/C/E/F  99  99  99  99  komut  597/ 531  yon    +26 rota    +22 hata   +4  rota  1688 mm
    +591 ms T        D/C/E/F  99  99  99  99  komut  566/ 562  yon    +26 rota    +22 hata   +4  rota  1688 mm
    +618 ms T        D/C/E/F  99  99  99  99  komut  536/ 592  yon    +26 rota    +22 hata   +4  rota  1688 mm
    +629 ms T        D/C/E/F  99  99  99  99  komut  500/ 628  yon    +25 rota    +22 hata   +3  rota  1688 mm
    +642 ms T        D/C/E/F  99  98  99  99  komut  510/ 618  yon    +24 rota    +22 hata   +3  rota  1688 mm
    +653 ms T        D/C/E/F  99  96  99  99  komut  515/ 612  yon    +24 rota    +22 hata   +2  rota  1688 mm
    +664 ms T        D/C/E/F  99  94  98  99  komut  526/ 602  yon    +24 rota    +22 hata   +2  rota  1688 mm
    +676 ms T        D/C/E/F  98  94  98  99  komut  549/ 578  yon    +23 rota    +22 hata   +2  rota  1688 mm
    +686 ms T        D/C/E/F  98  93  98  99  komut  567/ 561  yon    +23 rota    +22 hata   +2  rota  1688 mm
    +697 ms T        D/C/E/F  98  93  97  99  komut  568/ 559  yon    +23 rota    +22 hata   +1  rota  1688 mm
    +709 ms T        D/C/E/F  97  92  96  99  komut  560/ 568  yon    +23 rota    +22 hata   +2  rota  1688 mm
    +722 ms T        D/C/E/F  97  92  96  99  komut  575/ 553  yon    +23 rota    +22 hata   +2  rota  1688 mm
    +735 ms T        D/C/E/F  96  93  97  99  komut  566/ 562  yon    +23 rota    +22 hata   +2  rota  1688 mm
    +747 ms T        D/C/E/F  95  93  96  99  komut  571/ 557  yon    +23 rota    +22 hata   +2  rota  1688 mm
    +758 ms T        D/C/E/F  96  94  97  99  komut  562/ 566  yon    +24 rota    +22 hata   +2  rota  1688 mm
    +769 ms T        D/C/E/F  96  95  97  99  komut  544/ 583  yon    +23 rota    +22 hata   +2  rota  1688 mm
    +782 ms T        D/C/E/F  95  95  98  99  komut  538/ 590  yon    +23 rota    +22 hata   +2  rota  1688 mm
    +795 ms T        D/C/E/F  96  96  99 100  komut  540/ 588  yon    +23 rota    +22 hata   +1  rota  1688 mm
    +807 ms T        D/C/E/F  96  96  99  99  komut  526/ 602  yon    +23 rota    +22 hata   +1  rota  1688 mm
    +820 ms T        D/C/E/F  95  96  99  99  komut  553/ 575  yon    +23 rota    +22 hata   +1  rota  1688 mm
    +831 ms T        D/C/E/F  96  98  99 100  komut  564/ 564  yon    +22 rota    +22 hata   +1  rota  1688 mm
    +844 ms T        D/C/E/F  97  98  99 100  komut  565/ 563  yon    +22 rota    +22 hata   +1  rota  1688 mm
    +856 ms T        D/C/E/F  97  98  99  99  komut  563/ 565  yon    +22 rota    +22 hata   +1  rota  1688 mm
    +868 ms T        D/C/E/F  98  98  99 100  komut  573/ 555  yon    +22 rota    +22 hata   +1  rota  1688 mm
    +881 ms T        D/C/E/F  98  98  98  99  komut  567/ 560  yon    +23 rota    +22 hata   +1  rota  1688 mm
    +894 ms T        D/C/E/F  98  97  97  99  komut  561/ 567  yon    +23 rota    +22 hata   +1  rota  1688 mm
    +906 ms T        D/C/E/F  99  97  97  99  komut  545/ 583  yon    +23 rota    +22 hata   +1  rota  1688 mm
    +918 ms T        D/C/E/F  99  97  95  99  komut  554/ 574  yon    +22 rota    +22 hata   +1  rota  1688 mm
    +931 ms T        D/C/E/F  99  97  95  99  komut  544/ 584  yon    +22 rota    +22 hata   +1  rota  1688 mm
    +944 ms T        D/C/E/F  99  97  96  99  komut  540/ 588  yon    +22 rota    +22 hata   +1  rota  1688 mm
    +956 ms T        D/C/E/F  99  97  95  99  komut  548/ 580  yon    +22 rota    +22 hata   +0  rota  1688 mm
    +966 ms T        D/C/E/F  99  98  95  99  komut  561/ 567  yon    +22 rota    +22 hata   +0  rota  1688 mm
    +980 ms T        D/C/E/F  99  98  96  99  komut  554/ 574  yon    +22 rota    +22 hata   +0  rota  1688 mm
    +991 ms T        D/C/E/F  99  99  96  99  komut  558/ 570  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1001 ms T        D/C/E/F  99  99  97  99  komut  565/ 563  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1013 ms T        D/C/E/F 100  99  97  99  komut  562/ 566  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1025 ms T        D/C/E/F 100  98  97  99  komut  576/ 552  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1038 ms T        D/C/E/F  99  98  97  98  komut  572/ 555  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1049 ms T        D/C/E/F  99  97  97  98  komut  565/ 562  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1061 ms T        D/C/E/F  98  96  97  98  komut  559/ 569  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1072 ms T        D/C/E/F  98  96  97  98  komut  555/ 573  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1084 ms T        D/C/E/F  98  95  97  98  komut  552/ 576  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1095 ms T        D/C/E/F  97  94  96  98  komut  551/ 576  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1107 ms T        D/C/E/F  97  94  95  98  komut  554/ 574  yon    +22 rota    +22 hata   +0  rota  1688 mm
   +1117 ms T        D/C/E/F  96  94  95  98  komut  555/ 573  yon    +22 rota    +22 hata   -0  rota  1688 mm
   +1130 ms T        D/C/E/F  96  93  94  97  komut  557/ 571  yon    +22 rota    +22 hata   -0  rota  1688 mm
   +1142 ms T        D/C/E/F  96  93  94  97  komut  560/ 568  yon    +21 rota    +22 hata   -0  rota  1688 mm
   +1154 ms T        D/C/E/F  96  93  94  97  komut  562/ 566  yon    +21 rota    +22 hata   -0  rota  1688 mm
   +1164 ms T        D/C/E/F  96  94  94  97  komut  565/ 563  yon    +21 rota    +22 hata   -0  rota  1688 mm
   +1176 ms T        D/C/E/F  96  94  94  97  komut  563/ 564  yon    +21 rota    +22 hata   -0  rota  1688 mm
   +1189 ms T        D/C/E/F  96  96  94  97  komut  554/ 574  yon    +21 rota    +22 hata   -1  rota  1688 mm
   +1200 ms T        D/C/E/F  96  97  95  97  komut  554/ 574  yon    +21 rota    +22 hata   -1  rota  1688 mm
   +1212 ms T        D/C/E/F  96  98  96  97  komut  554/ 574  yon    +21 rota    +22 hata   -1  rota  1688 mm
   +1225 ms T        D/C/E/F  97  98  96  97  komut  562/ 566  yon    +21 rota    +22 hata   -1  rota  1688 mm
   +1238 ms T        D/C/E/F  97  98  97  97  komut  551/ 577  yon    +21 rota    +22 hata   -1  rota  1688 mm
   +1250 ms T        D/C/E/F  98  99  97  97  komut  554/ 574  yon    +21 rota    +22 hata   -1  rota  1688 mm
   +1262 ms T        D/C/E/F  98  99  97  97  komut  545/ 583  yon    +21 rota    +22 hata   -1  rota  1688 mm
   +1275 ms T        D/C/E/F  98  99  97  97  komut  541/ 587  yon    +21 rota    +22 hata   -1  rota  1688 mm
   +1287 ms T        D/C/E/F  99  98  97  97  komut  548/ 580  yon    +20 rota    +22 hata   -1  rota  1688 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  557 | 17.2 /  5.6 |  9.8 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  535 | 14.2 /  4.6 | 17.4 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.77 | SOL |  +61 |  315 | 10 L90C (-19) | kose | 9/100/99/98
  3.32 | SAG |  -42 |  205 | 9 R90C (-27) | kose | 99/97/97/0
  3.76 | SAG |  -25 |  177 | 9 R90C (+104) | kose | 99/96/96/30
  4.21 | SOL |  +16 |  159 | 9 R90C (+128) | ters_kipirti | 34/96/95/97
  5.21 | SAG | -105 |  524 | 9 R90C (+128) | kose | 99/98/98/10
  6.17 | SOL |  +44 |  245 | 7 L90C (-48) | kose | 0/99/97/99
  6.80 | SOL |   -0 |  485 | 7 L90C (+80) | kose | 32/98/97/98

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 7 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.77 | Sol | 9 | 100 | Yay | S viraj sonu |
| 2 | 3.32 | Sağ | 0 | 97 | Yay | S viraj 2 |
| 3 | 3.76 | Sağ | 30 | 96 | Yay | S viraj 2 |
| 4 | 4.21 | Sol | 34 | 96 | Yay | S viraj 2 |
| 5 | 5.21 | Sağ | 10 | 98 | Yay | S viraj 2 |
| 6 | 6.17 | Sol | 0 | 99 | Yay | kesikli bölümün alt köşesi |
| 7 | 6.80 | Sol | 32 | 98 | Yay | kesikli bölümün alt köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.77 | 1.77 | Sol | 9 | altı | S viraj sonu | 1.77 sn dönüş başladı (okuma 9), 61° / 315 ms |
| 1.80 | 1.80 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.00 | 2.01 | Sol | 19 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.05 | 2.05 | Sol | 26 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.31 | 3.31 | Sağ | 60 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.36 | 3.36 | Sağ | 39 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.42 | 3.44 | Sağ | 20 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.51 | 3.52 | Sağ | 29 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.73 | 3.77 | Sağ | 17 | altı | S viraj 2 | 3.76 sn dönüş başladı (okuma 30), 25° / 177 ms |
| 3.90 | 3.90 | Sağ | 24 | altı | S viraj 1 | Yeni dönüş yok |
| 4.18 | 4.27 | Sol | 34 | altı | S viraj 2 | 4.21 sn dönüş başladı (okuma 34), 16° / 159 ms |
| 4.39 | 4.39 | Sağ | 27 | altı | S viraj 1 | Yeni dönüş yok |
| 5.21 | 5.21 | Sağ | 10 | altı | S viraj 2 | 5.21 sn dönüş başladı (okuma 10), 105° / 524 ms |
| 5.24 | 5.24 | Sol | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 5.32 | 5.33 | Sol | 19 | altı | S viraj 1 | Yeni dönüş yok |
| 5.65 | 5.65 | Sağ | 14 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.69 | 5.69 | Sağ | 35 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.16 | 6.16 | Sol | 50 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.20 | 6.21 | Sol | 16 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.31 | 6.31 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.36 | 6.37 | Sol | 21 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.77 | 6.81 | Sol | 8 | altı | kesikli bölümün alt köşesi | 6.80 sn dönüş başladı (okuma 32), 0° / 485 ms |
| 6.88 | 6.89 | Sol | 14 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.93 | 6.98 | Sol | 23 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.06 | 7.10 | Sol | 15 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.17 | 7.21 | Sol | 17 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.20 | 7.23 | Sağ | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.4, 8 R90C 5.4, 7 L90C 6.3

Gorseller:
- docs/analiz/pyb3_v50_kosu1/2026-11-27-pyb3-v50-kosu1_kart.png
- docs/analiz/pyb3_v50_kosu1/2026-11-27-pyb3-v50-kosu1_donusler.png
- docs/analiz/pyb3_v50_kosu1/2026-11-27-pyb3-v50-kosu1_genel.png
- docs/analiz/pyb3_v50_kosu1/2026-11-27-pyb3-v50-kosu1_yon.png
- docs/analiz/pyb3_v50_kosu1/2026-11-27-pyb3-v50-kosu1_olay1.png
