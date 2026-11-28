# Kosu analizi: 2026-11-27-pyb3-v50-kosu4

Kaynak: YOGUN bellek kaydi (723 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 2.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3568 / 14096 mm ilerledi).
Son durum: DUR. Donus 7 (kose 5, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 2.1 sn. Ani teker komut degisimi 16 (2.0/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (6.53 - 7.71 sn)
Yer: rota 2635 mm: onceki eleman 7 L90C (23 mm geride), sonraki 6 GAP (113 mm ileride)
- 300 mm robot yolunda rota 712 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -92 ms robotun SAGINDA 7 mm, -82 ms robotun SAGINDA 5 mm, -35 ms robotun SOLUNDA 13 mm, -24 ms robotun SOLUNDA 13 mm, -13 ms robotun SOLUNDA 12 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -115 ms T        D/C/E/F  97  95  59 100  komut  700/ 376  yon     -9 rota     -8 hata   -1  rota  2586 mm
    -103 ms T        D/C/E/F  97  95  55 100  komut  691/ 443  yon     -8 rota     -7 hata   -1  rota  2591 mm
     -92 ms T        D/C/E/F  96  95  66 100  komut  617/ 516  yon     -8 rota     -6 hata   -2  rota  2595 mm
     -82 ms T        D/C/E/F  96  95  78 100  komut  569/ 564  yon     -8 rota     -5 hata   -4  rota  2599 mm
     -70 ms T        D/C/E/F  96  95  95 100  komut  485/ 648  yon     -9 rota     -4 hata   -5  rota  2603 mm
     -58 ms T        D/C/E/F  96  96  99 100  komut  477/ 656  yon     -9 rota     -3 hata   -6  rota  2608 mm
     -45 ms T        D/C/E/F  96  94  99 100  komut  471/ 663  yon    -10 rota     -2 hata   -8  rota  2614 mm
     -35 ms T        D/C/E/F  96  64 100 100  komut  388/ 745  yon    -11 rota     -1 hata   -9  rota  2618 mm
     -24 ms T        D/C/E/F  96  26  99 100  komut  300/ 833  yon    -11 rota     -1 hata  -11  rota  2624 mm
     -13 ms T        D/C/E/F  96   4  99  99  komut  264/ 870  yon    -12 rota     -0 hata  -12  rota  2629 mm
      +0 ms T        D/C/E/F  97   2  99  99  komut  298/ 835  yon    -13 rota     -0 hata  -12  rota  2635 mm
     +11 ms T        D/C/E/F  97   6  99  99  komut  348/ 786  yon    -13 rota     +0 hata  -13  rota  2640 mm
     +24 ms T        D/C/E/F  97  98  99  99  komut  647/ 487  yon    -13 rota     +0 hata  -13  rota  2646 mm
     +36 ms T        D/C/E/F  97  97  99  99  komut  657/ 477  yon    -12 rota     +0 hata  -12  rota  2654 mm
     +48 ms T        D/C/E/F  98  97  98  99  komut  640/ 493  yon    -12 rota     +0 hata  -12  rota  2659 mm
     +59 ms T        D/C/E/F  98  96  97  99  komut  656/ 477  yon    -11 rota     +0 hata  -12  rota  2665 mm
     +71 ms T        D/C/E/F  99  97  97  99  komut  662/ 472  yon    -10 rota     +1 hata  -11  rota  2673 mm
     +81 ms T        D/C/E/F  99  97  97  99  komut  665/ 468  yon    -10 rota     +1 hata  -11  rota  2678 mm
     +94 ms T        D/C/E/F  99  97  96  99  komut  616/ 518  yon     -9 rota     +2 hata  -11  rota  2683 mm
    +106 ms T        D/C/E/F  99  97  96  99  komut  593/ 541  yon     -8 rota     +4 hata  -12  rota  2690 mm
    +118 ms T        D/C/E/F 100  98  96  99  komut  553/ 580  yon     -8 rota     +5 hata  -13  rota  2696 mm
    +129 ms T        D/C/E/F 100  98  97 100  komut  547/ 586  yon     -8 rota     +7 hata  -15  rota  2702 mm
    +141 ms T        D/C/E/F 100  55  97 100  komut  400/ 734  yon     -9 rota     +9 hata  -18  rota  2710 mm
    +153 ms T        D/C/E/F 100  47  98 100  komut  387/ 747  yon     -9 rota    +10 hata  -19  rota  2715 mm
    +163 ms T        D/C/E/F 100  80  98 100  komut  525/ 608  yon     -9 rota    +10 hata  -20  rota  2721 mm
    +175 ms T        D/C/E/F 100 100  98 100  komut  553/ 580  yon    -10 rota     +9 hata  -19  rota  2726 mm
    +187 ms T        D/C/E/F 100  99  98 100  komut  582/ 552  yon    -10 rota     +6 hata  -16  rota  2734 mm
    +200 ms T        D/C/E/F  90  99  98  99  komut  579/ 555  yon     -9 rota     +4 hata  -14  rota  2739 mm
    +212 ms T        D/C/E/F  74  99  98  99  komut  564/ 570  yon     -9 rota     +1 hata  -10  rota  2746 mm
    +224 ms T        D/C/E/F  71  98  98  99  komut  565/ 568  yon     -9 rota     -2 hata   -7  rota  2752 mm
    +236 ms T        D/C/E/F  74  98  98  99  komut  575/ 559  yon     -8 rota     -6 hata   -2  rota  2760 mm
    +249 ms T        D/C/E/F  47  98  97  99  komut  542/ 591  yon     -8 rota     -8 hata   -0  rota  2767 mm
    +261 ms T        D/C/E/F  40  96  96  99  komut  504/ 630  yon     -8 rota     -8 hata   +0  rota  2774 mm
    +273 ms T        D/C/E/F  36  96  96  99  komut  506/ 628  yon     -7 rota     -8 hata   +1  rota  2781 mm
    +278 ms SOL_BAS  D/C/E/F  23  96  96  99  komut   53/ 514  yon     -7 rota     -8 hata   +1  rota  2784 mm
    +289 ms SOL      D/C/E/F  11  96  95  99  komut   53/ 514  yon     -7 rota     -7 hata   +0  rota  2790 mm
    +299 ms SOL      D/C/E/F   9  96  95  98  komut   53/ 514  yon     -7 rota     -7 hata   -0  rota  2796 mm
    +311 ms SOL      D/C/E/F  73  96  95  99  komut   53/ 514  yon     -7 rota     -6 hata   -1  rota  2802 mm
    +321 ms SOL      D/C/E/F  98  95  95  98  komut   53/ 514  yon     -7 rota     -5 hata   -2  rota  2807 mm
    +331 ms SOL      D/C/E/F  97  95  95  98  komut   53/ 514  yon     -6 rota     -4 hata   -3  rota  2812 mm
    +341 ms SOL      D/C/E/F  97  96  95  98  komut   53/ 514  yon     -6 rota     -3 hata   -3  rota  2816 mm
    +351 ms SOL      D/C/E/F  97  97  96  98  komut   53/ 514  yon     -6 rota     -2 hata   -3  rota  2819 mm
    +361 ms SOL      D/C/E/F  97  98  96  98  komut   53/ 514  yon     -5 rota     -2 hata   -4  rota  2824 mm
    +371 ms SOL      D/C/E/F  97  98  97  98  komut   53/ 514  yon     -4 rota     -1 hata   -3  rota  2827 mm
    +381 ms SOL      D/C/E/F  97  98  97  98  komut   53/ 514  yon     -3 rota     -1 hata   -3  rota  2831 mm
    +391 ms SOL      D/C/E/F  98  98  97  98  komut   53/ 514  yon     -1 rota     +0 hata   -2  rota  2878 mm
    +402 ms SOL      D/C/E/F  98  99  97  98  komut   53/ 514  yon     +1 rota     +1 hata   -0  rota  2970 mm
    +412 ms SOL      D/C/E/F  98  99  97  98  komut   53/ 514  yon     +3 rota     +3 hata   +0  rota  3039 mm
    +423 ms SOL      D/C/E/F  98  99  97  98  komut   53/ 514  yon     +6 rota     +5 hata   +1  rota  3131 mm
    +433 ms SOL      D/C/E/F  99  99  97  98  komut   53/ 514  yon     +9 rota     +7 hata   +2  rota  3200 mm
    +443 ms SOL      D/C/E/F  99  99  97  98  komut   53/ 514  yon    +11 rota     +9 hata   +2  rota  3206 mm
    +453 ms SOL      D/C/E/F  99  99  97  98  komut   53/ 514  yon    +14 rota    +12 hata   +2  rota  3212 mm
    +463 ms SOL      D/C/E/F  99  98  97  97  komut   53/ 514  yon    +17 rota    +14 hata   +2  rota  3218 mm
    +474 ms SOL      D/C/E/F 100  98  96  98  komut   53/ 514  yon    +20 rota    +18 hata   +2  rota  3224 mm
    +484 ms SOL      D/C/E/F 100  98  96  98  komut   53/ 514  yon    +22 rota    +20 hata   +2  rota  3230 mm
    +496 ms SOL      D/C/E/F 100  98  97  98  komut   53/ 514  yon    +25 rota    +24 hata   +2  rota  3238 mm
    +506 ms SOL      D/C/E/F 100  98  96  64  komut   53/ 514  yon    +28 rota    +26 hata   +2  rota  3240 mm
    +516 ms SOL      D/C/E/F 100  98  96   3  komut   53/ 514  yon    +31 rota    +29 hata   +2  rota  3244 mm
    +526 ms SOL      D/C/E/F 100  98  96   3  komut   53/ 514  yon    +34 rota    +31 hata   +2  rota  3250 mm
    +536 ms SOL      D/C/E/F 100  98  95  62  komut   53/ 514  yon    +36 rota    +34 hata   +2  rota  3254 mm
    +546 ms SOL      D/C/E/F 100  98  95  97  komut   53/ 514  yon    +39 rota    +36 hata   +2  rota  3256 mm
    +556 ms SOL      D/C/E/F 100  98  95  97  komut   53/ 514  yon    +41 rota    +39 hata   +3  rota  3262 mm
    +566 ms SOL      D/C/E/F 100  99  96  97  komut   53/ 514  yon    +44 rota    +41 hata   +3  rota  3266 mm
    +577 ms SOL      D/C/E/F 100  99  96  97  komut   53/ 514  yon    +47 rota    +44 hata   +3  rota  3270 mm
    +587 ms SOL      D/C/E/F 100  98  96  97  komut   53/ 514  yon    +49 rota    +47 hata   +3  rota  3276 mm
    +598 ms SOL      D/C/E/F  99  98  97  97  komut   53/ 514  yon    +52 rota    +49 hata   +3  rota  3280 mm
    +608 ms SOL      D/C/E/F  99  97  97  97  komut   53/ 514  yon    +54 rota    +52 hata   +2  rota  3284 mm
    +618 ms SOL      D/C/E/F  98  97  97  97  komut   53/ 514  yon    +56 rota    +55 hata   +1  rota  3290 mm
    +628 ms SOL      D/C/E/F  98  97  97  97  komut   53/ 514  yon    +58 rota    +57 hata   +1  rota  3294 mm
    +638 ms SOL      D/C/E/F  98  96  97  97  komut   53/ 514  yon    +60 rota    +59 hata   +1  rota  3297 mm
    +648 ms SOL      D/C/E/F  98  96  97  97  komut   53/ 514  yon    +62 rota    +60 hata   +2  rota  3300 mm
    +659 ms SOL      D/C/E/F  97  96  97  97  komut   53/ 514  yon    +64 rota    +62 hata   +2  rota  3302 mm
    +669 ms SOL      D/C/E/F  97  95  97  97  komut   53/ 514  yon    +66 rota    +63 hata   +3  rota  3304 mm
    +679 ms SOL      D/C/E/F  97  95  97  97  komut   53/ 514  yon    +68 rota    +66 hata   +1  rota  3310 mm
    +689 ms SOL      D/C/E/F  97  95  96  97  komut   53/ 514  yon    +70 rota    +69 hata   +1  rota  3314 mm
    +699 ms SOL      D/C/E/F  97  95  96  97  komut   53/ 514  yon    +72 rota    +72 hata   -1  rota  3320 mm
    +711 ms SOL      D/C/E/F  97  95  96  97  komut   53/ 514  yon    +74 rota    +74 hata   +0  rota  3323 mm
    +723 ms SOL      D/C/E/F  97  94  96  97  komut   53/ 514  yon    +76 rota    +75 hata   +1  rota  3326 mm
    +734 ms SOL      D/C/E/F  97  95  96  97  komut   53/ 514  yon    +79 rota    +77 hata   +2  rota  3328 mm
    +744 ms SOL      D/C/E/F  97  95  96  97  komut   53/ 514  yon    +81 rota    +79 hata   +1  rota  3334 mm
    +754 ms SOL      D/C/E/F  97  96  96  97  komut   53/ 514  yon    +83 rota    +82 hata   +1  rota  3340 mm
    +764 ms SOL      D/C/E/F  97  96  96  97  komut   53/ 514  yon    +85 rota    +84 hata   +1  rota  3344 mm
    +774 ms SOL      D/C/E/F  97  97  97  97  komut   53/ 514  yon    +87 rota    +86 hata   +1  rota  3389 mm
    +784 ms SOL      D/C/E/F  97  98  97  97  komut   53/ 514  yon    +89 rota    +88 hata   +1  rota  3419 mm
    +795 ms SOL      D/C/E/F  98  98  97  97  komut   53/ 514  yon    +91 rota    +90 hata   +1  rota  3464 mm
    +805 ms SOL      D/C/E/F  98  99  98  97  komut   53/ 514  yon    +94 rota    +92 hata   +1  rota  3492 mm
    +815 ms SOL      D/C/E/F  98  99  98  98  komut   53/ 514  yon    +96 rota    +94 hata   +2  rota  3534 mm
    +826 ms SOL      D/C/E/F  99  99  98  98  komut   53/ 514  yon    +98 rota    +96 hata   +2  rota  3577 mm
    +836 ms SOL_BIT  D/C/E/F  99  99  99  98  komut  425/ 425  yon   +101 rota    +98 hata   +3  rota  3579 mm
    +861 ms T        D/C/E/F  99  99  99  98  komut  425/ 425  yon   +103 rota   +100 hata   +3  rota  3582 mm
    +872 ms T        D/C/E/F 100  99  99  98  komut  425/ 425  yon   +109 rota   +108 hata   +1  rota  3591 mm
    +883 ms T        D/C/E/F 100  98  98  98  komut  425/ 425  yon   +111 rota   +111 hata   -0  rota  3594 mm
    +893 ms T        D/C/E/F  99  98  98  98  komut  425/ 425  yon   +113 rota   +115 hata   -2  rota  3597 mm
    +903 ms T        D/C/E/F  99  97  97  98  komut  425/ 425  yon   +114 rota   +118 hata   -4  rota  3600 mm
    +913 ms T        D/C/E/F  99  97  97  98  komut  425/ 425  yon   +116 rota   +118 hata   -3  rota  3600 mm
    +923 ms T        D/C/E/F  99  97  96  98  komut  425/ 425  yon   +117 rota   +119 hata   -2  rota  3600 mm
    +933 ms T        D/C/E/F  99  96  96  98  komut  425/ 425  yon   +118 rota   +118 hata   -1  rota  3600 mm
    +943 ms T        D/C/E/F  99  96  96  98  komut  425/ 425  yon   +119 rota   +118 hata   +0  rota  3600 mm
    +953 ms T        D/C/E/F  99  96  97  98  komut  425/ 425  yon   +119 rota   +118 hata   +1  rota  3600 mm
    +965 ms T        D/C/E/F  99  96  97  98  komut  425/ 425  yon   +120 rota   +118 hata   +2  rota  3600 mm
    +976 ms T        D/C/E/F  99  96  97  98  komut  425/ 425  yon   +121 rota   +118 hata   +2  rota  3600 mm
    +986 ms T        D/C/E/F  98  96  98  99  komut  425/ 425  yon   +122 rota   +119 hata   +3  rota  3600 mm
    +996 ms T        D/C/E/F  98  96  98  99  komut  425/ 425  yon   +122 rota   +118 hata   +4  rota  3600 mm
   +1006 ms T        D/C/E/F  98  96  98  99  komut  425/ 425  yon   +122 rota   +118 hata   +4  rota  3600 mm
   +1019 ms T        D/C/E/F  97  96  99  99  komut  425/ 425  yon   +123 rota   +118 hata   +5  rota  3600 mm
   +1029 ms T        D/C/E/F  97  96  99  99  komut  425/ 425  yon   +123 rota   +118 hata   +5  rota  3600 mm
   +1039 ms T        D/C/E/F  96  96  99  99  komut  425/ 425  yon   +123 rota   +118 hata   +5  rota  3600 mm
   +1049 ms T        D/C/E/F  96  96  99  99  komut  425/ 425  yon   +124 rota   +118 hata   +5  rota  3600 mm
   +1062 ms T        D/C/E/F  96  96  99  99  komut  425/ 425  yon   +124 rota   +118 hata   +5  rota  3600 mm
   +1072 ms T        D/C/E/F  96  95  99  99  komut  425/ 425  yon   +124 rota   +118 hata   +6  rota  3600 mm
   +1082 ms T        D/C/E/F  96  95  99  99  komut  425/ 425  yon   +124 rota   +118 hata   +6  rota  3600 mm
   +1092 ms T        D/C/E/F  96  94  99  99  komut  425/ 425  yon   +124 rota   +118 hata   +6  rota  3600 mm
   +1102 ms T        D/C/E/F  96  94  98  99  komut  425/ 425  yon   +125 rota   +118 hata   +6  rota  3600 mm
   +1112 ms T        D/C/E/F  96  93  98  99  komut  425/ 425  yon   +125 rota   +118 hata   +6  rota  3600 mm
   +1122 ms T        D/C/E/F  96  94  97  99  komut  425/ 425  yon   +125 rota   +118 hata   +6  rota  3600 mm
   +1132 ms T        D/C/E/F  96  94  97  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
   +1142 ms T        D/C/E/F  96  95  97  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
   +1152 ms T        D/C/E/F  97  95  97  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
   +1162 ms T        D/C/E/F  97  96  97  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
   +1173 ms T        D/C/E/F  97  97  97  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
   +1183 ms T        D/C/E/F  98  98  97  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
   +1193 ms T        D/C/E/F  98  98  97  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
   +1203 ms T        D/C/E/F  99  99  98  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
   +1216 ms T        D/C/E/F  99  99  99  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
   +1226 ms T        D/C/E/F  99  99  99  99  komut  425/ 425  yon   +125 rota   +118 hata   +7  rota  3600 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  548 |  7.6 /  2.1 |  9.9 | 3 |  98% | 0
 8 R90C  ->  7 L90C  |  428 |  564 | 19.0 /  5.5 |  8.0 | 3 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.71 | SOL |  +60 |  306 | 10 L90C (-24) | kose | 23/98/98/100
  2.36 | SOL |  +20 |  173 | 10 L90C (+136) | kose | 24/97/96/97
  2.63 | SAG |  -16 |  152 | 10 L90C (+192) | ters_kipirti | 98/97/98/16
  3.62 | SAG |  -65 |  300 | 9 R90C (-9) | kose | 100/97/98/14
  4.46 | SAG |  -63 |  300 | 8 R90C (+4) | kose | 99/96/97/24
  6.03 | SOL |  +57 |  300 | 7 L90C (+24) | kose | 31/80/96/97
  6.80 | SOL | +108 |  558 | 6 GAP (+36) | duzeltme | 23/96/96/99

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 7 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.71 | Sol | 23 | 98 | Yay | S viraj sonu |
| 2 | 2.36 | Sol | 24 | 97 | Yay | S viraj sonu |
| 3 | 2.63 | Sağ | 16 | 98 | Yay | S viraj sonu |
| 4 | 3.62 | Sağ | 14 | 98 | Yay | S viraj 2 |
| 5 | 4.46 | Sağ | 24 | 97 | Yay | S viraj 1 |
| 6 | 6.03 | Sol | 31 | 80 | Yay | kesikli bölümün alt köşesi |
| 7 | 6.80 | Sol | 23 | 96 | Yay | kesikli bölüm |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.68 | 1.68 | Sağ | 62 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.71 | 1.71 | Sol | 23 | altı | S viraj sonu | 1.71 sn dönüş başladı (okuma 23), 60° / 306 ms |
| 1.75 | 1.75 | Sol | 28 | altı | S viraj sonu | Yeni dönüş yok |
| 1.94 | 1.95 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.99 | 1.99 | Sol | 54 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.35 | 2.36 | Sol | 24 | altı | S viraj sonu | 2.36 sn dönüş başladı (okuma 24), 20° / 173 ms |
| 2.43 | 2.44 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.49 | 2.49 | Sol | 57 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.63 | 2.63 | Sağ | 16 | altı | S viraj sonu | 2.63 sn dönüş başladı (okuma 16), 16° / 152 ms |
| 2.73 | 2.74 | Sağ | 24 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.62 | 3.62 | Sağ | 14 | altı | S viraj 2 | 3.62 sn dönüş başladı (okuma 14), 65° / 300 ms |
| 3.66 | 3.66 | Sağ | 58 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.83 | 3.83 | Sağ | 42 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.89 | 3.89 | Sağ | 54 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 4.46 | 4.46 | Sağ | 24 | altı | S viraj 1 | 4.46 sn dönüş başladı (okuma 24), 63° / 300 ms |
| 4.50 | 4.50 | Sağ | 46 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.67 | 4.68 | Sağ | 13 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.72 | 4.72 | Sağ | 39 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 6.03 | 6.03 | Sol | 31 | altı | kesikli bölümün alt köşesi | 6.03 sn dönüş başladı (okuma 31), 57° / 300 ms |
| 6.07 | 6.08 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.26 | 6.26 | Sol | 52 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.30 | 6.30 | Sol | 23 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.74 | 6.84 | Sol | 9 | altı | kesikli bölüm | 6.80 sn dönüş başladı (okuma 23), 108° / 558 ms |
| 7.03 | 7.03 | Sağ | 64 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.06 | 7.06 | Sağ | 62 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.6, 8 R90C 4.4, 7 L90C 6.0, 6 GAP 6.8, 5 L90C 7.0, 4 L60S 7.4

Gorseller:
- docs/analiz/pyb3_v50_kosu4/2026-11-27-pyb3-v50-kosu4_kart.png
- docs/analiz/pyb3_v50_kosu4/2026-11-27-pyb3-v50-kosu4_donusler.png
- docs/analiz/pyb3_v50_kosu4/2026-11-27-pyb3-v50-kosu4_genel.png
- docs/analiz/pyb3_v50_kosu4/2026-11-27-pyb3-v50-kosu4_yon.png
- docs/analiz/pyb3_v50_kosu4/2026-11-27-pyb3-v50-kosu4_olay1.png
