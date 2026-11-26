# Kosu analizi: 2026-11-26-pyb3-v41-kosu1

Kaynak: YOGUN bellek kaydi (915 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 10.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 6.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3557 / 14096 mm ilerledi).
Son durum: DUR. Donus 17 (kose 10, duzlukte duzeltme 3, kavsakta 0, ters taraf kipirtisi 4, TERS 0), donuslerde toplam 3.1 sn. Ani teker komut degisimi 104 (10.0/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + FAZLA_YOL, ROTA_ATLAMA  (8.04 - 10.32 sn)
Yer: rota 2536 mm: onceki eleman 8 R90C (532 mm geride), sonraki 6 GAP (212 mm ileride)
- 300 mm robot yolunda rota 656 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -60 ms robotun SOLUNDA 5 mm, -49 ms robotun SOLUNDA 11 mm, -37 ms robotun SOLUNDA 23 mm, -24 ms robotun SOLUNDA 33 mm, -12 ms robotun SOLUNDA 32 mm
```
    -131 ms T        D/C/E/F  95  96   1  98  komut  686/ 403  yon    -29 rota    -34 hata   +5  rota  2536 mm
    -121 ms T        D/C/E/F  95  96   0  98  komut  645/ 445  yon    -30 rota    -34 hata   +4  rota  2536 mm
    -109 ms T        D/C/E/F  94  97   0  98  komut  645/ 445  yon    -31 rota    -34 hata   +3  rota  2536 mm
     -97 ms T        D/C/E/F  96  98   3  98  komut  645/ 445  yon    -32 rota    -34 hata   +2  rota  2536 mm
     -85 ms T        D/C/E/F  97  98  42  97  komut  600/ 530  yon    -34 rota    -34 hata   +0  rota  2536 mm
     -60 ms T        D/C/E/F  97  60  84  96  komut  280/ 850  yon    -35 rota    -34 hata   -1  rota  2536 mm
     -49 ms T        D/C/E/F  99   8  97  96  komut   95/ 995  yon    -39 rota    -35 hata   -5  rota  2536 mm
     -37 ms T        D/C/E/F  59  69  96  96  komut   78/1000  yon    -41 rota    -34 hata   -6  rota  2536 mm
     -24 ms T        D/C/E/F   5  97  95  96  komut    0/1000  yon    -42 rota    -34 hata   -8  rota  2536 mm
     -12 ms T        D/C/E/F   0  96  94  96  komut    0/1000  yon    -43 rota    -34 hata   -9  rota  2536 mm
      +0 ms T        D/C/E/F  48  96  94  96  komut    0/ 996  yon    -44 rota    -34 hata   -9  rota  2536 mm
      +9 ms SOL_BAS  D/C/E/F 100  96  94  96  komut  -19/ 676  yon    -44 rota    -34 hata  -10  rota  2536 mm
     +21 ms SOL      D/C/E/F 100  97  95  97  komut -499/ 580  yon    -44 rota    -32 hata  -11  rota  2540 mm
     +31 ms SOL      D/C/E/F 100  97  95  97  komut -600/ 580  yon    -43 rota    -30 hata  -13  rota  2543 mm
     +43 ms SOL      D/C/E/F  99  98  95  96  komut -280/ 580  yon    -42 rota    -29 hata  -13  rota  2546 mm
     +55 ms SOL      D/C/E/F 100  98  96  97  komut    0/ 580  yon    -39 rota    -28 hata  -12  rota  2549 mm
     +65 ms SOL      D/C/E/F 100  99  97  98  komut    0/ 580  yon    -37 rota    -26 hata  -11  rota  2551 mm
     +75 ms SOL      D/C/E/F  96  99  97  97  komut    0/ 580  yon    -34 rota    -24 hata  -10  rota  2553 mm
     +86 ms SOL      D/C/E/F  16  98  98  97  komut    0/ 580  yon    -31 rota    -22 hata   -9  rota  2556 mm
     +97 ms SOL      D/C/E/F   1  99  99  98  komut    0/ 580  yon    -27 rota    -21 hata   -7  rota  2559 mm
    +107 ms SOL      D/C/E/F   5  99  99  98  komut    0/ 580  yon    -24 rota    -19 hata   -5  rota  2562 mm
    +117 ms SOL      D/C/E/F  78  99  99  98  komut    0/ 580  yon    -21 rota    -18 hata   -3  rota  2564 mm
    +127 ms SOL      D/C/E/F 100  43  99  98  komut    0/ 580  yon    -18 rota    -16 hata   -1  rota  2567 mm
    +137 ms SOL      D/C/E/F  99   3  99  98  komut    0/ 580  yon    -15 rota    -15 hata   -0  rota  2574 mm
    +147 ms SOL_BIT  D/C/E/F  99   5  99  98  komut  430/ 630  yon    -12 rota    -13 hata   +1  rota  2580 mm
    +158 ms T        D/C/E/F  98  81  99  98  komut  605/ 485  yon     -8 rota    -10 hata   +1  rota  2586 mm
    +169 ms T        D/C/E/F  97  96  99  98  komut  970/ 270  yon     -5 rota     -7 hata   +2  rota  2592 mm
    +182 ms T        D/C/E/F  97  96  34  99  komut 1000/ 106  yon     -1 rota     -4 hata   +2  rota  2607 mm
    +195 ms T        D/C/E/F  96  95   3  99  komut  937/ 152  yon     +2 rota     -2 hata   +3  rota  2618 mm
    +207 ms T        D/C/E/F  96  92  54  99  komut 1000/ 109  yon     +4 rota     -1 hata   +5  rota  2622 mm
    +219 ms T        D/C/E/F  95  91  97  99  komut  932/ 290  yon     +7 rota     -1 hata   +7  rota  2627 mm
    +231 ms T        D/C/E/F  95  92  97  99  komut  823/ 416  yon     +8 rota     -1 hata   +9  rota  2632 mm
    +243 ms T        D/C/E/F  96  94  97  99  komut  776/ 463  yon     +9 rota     -0 hata   +9  rota  2636 mm
    +254 ms T        D/C/E/F  96  95  97  99  komut  716/ 523  yon    +10 rota     -0 hata  +10  rota  2642 mm
    +265 ms T        D/C/E/F  95  95  97  99  komut  700/ 539  yon    +10 rota     -0 hata  +11  rota  2646 mm
    +277 ms T        D/C/E/F  95  97  98  99  komut  616/ 623  yon    +11 rota     -0 hata  +11  rota  2651 mm
    +288 ms T        D/C/E/F  97  98  99  99  komut  589/ 650  yon    +11 rota     -0 hata  +11  rota  2657 mm
    +299 ms T        D/C/E/F  97  98  99  99  komut  588/ 651  yon    +10 rota     +0 hata  +10  rota  2661 mm
    +311 ms T        D/C/E/F  97  99  99  99  komut  513/ 726  yon    +10 rota     +0 hata  +10  rota  2666 mm
    +323 ms T        D/C/E/F  98  99  99  99  komut  527/ 712  yon    +10 rota     +0 hata   +9  rota  2671 mm
    +334 ms T        D/C/E/F  98  99  99 100  komut  511/ 728  yon     +9 rota     +1 hata   +8  rota  2677 mm
    +346 ms T        D/C/E/F  99  99  99  99  komut  513/ 726  yon     +8 rota     +2 hata   +6  rota  2684 mm
    +356 ms T        D/C/E/F  99  98  99  99  komut  556/ 683  yon     +8 rota     +3 hata   +5  rota  2688 mm
    +366 ms T        D/C/E/F  99  98  99 100  komut  585/ 654  yon     +8 rota     +4 hata   +4  rota  2692 mm
    +378 ms T        D/C/E/F  99  97  99 100  komut  589/ 650  yon     +8 rota     +5 hata   +3  rota  2697 mm
    +390 ms T        D/C/E/F  99  97  98  44  komut 1000/ 170  yon     +8 rota     +7 hata   +1  rota  2703 mm
    +402 ms T        D/C/E/F  99  96  97   0  komut 1000/   0  yon     +8 rota     +8 hata   -0  rota  2708 mm
    +414 ms T        D/C/E/F  99  96  97   0  komut 1000/   0  yon     +8 rota    +10 hata   -2  rota  2713 mm
    +427 ms T        D/C/E/F  99  96  96   0  komut 1000/   0  yon     +8 rota    +10 hata   -2  rota  2720 mm
    +440 ms T        D/C/E/F  99  95  96   1  komut 1000/   0  yon     +8 rota     +8 hata   -1  rota  2728 mm
    +453 ms T        D/C/E/F  99  95  96   2  komut  970/   0  yon     +7 rota     +7 hata   -0  rota  2732 mm
    +464 ms T        D/C/E/F  99  96  96   2  komut  867/  12  yon     +6 rota     +6 hata   -0  rota  2735 mm
    +477 ms T        D/C/E/F  99  96  97   2  komut  800/  80  yon     +4 rota     +4 hata   -0  rota  2741 mm
    +489 ms T        D/C/E/F  98  96  98   8  komut  800/  80  yon     +1 rota     +2 hata   -1  rota  2744 mm
    +496 ms SAG_BAS  D/C/E/F  98  96  98  84  komut  640/ -80  yon     -1 rota     +0 hata   -2  rota  2747 mm
    +507 ms SAG      D/C/E/F  98  96  75 100  komut  580/-560  yon     -5 rota     -2 hata   -3  rota  2751 mm
    +518 ms SAG      D/C/E/F  97  96   1 100  komut  580/-600  yon    -10 rota     -4 hata   -6  rota  2755 mm
    +528 ms SAG      D/C/E/F  97  96  17 100  komut  580/-440  yon    -13 rota     -5 hata   -8  rota  2758 mm
    +539 ms SAG      D/C/E/F  97  96 100 100  komut  580/   0  yon    -18 rota     -6 hata  -12  rota  2762 mm
    +543 ms SAG      D/C/E/F  97   1  99 100  komut  580/   0  yon    -20 rota     -8 hata  -12  rota  2762 mm
    +554 ms SAG_BIT  D/C/E/F  97  30  99 100  komut  163/ 480  yon    -24 rota     -8 hata  -16  rota  2765 mm
    +565 ms T        D/C/E/F  93  98  99 100  komut  209/ 909  yon    -30 rota     -8 hata  -22  rota  2770 mm
    +579 ms T        D/C/E/F  42  97  99 100  komut    0/1000  yon    -35 rota     -9 hata  -26  rota  2773 mm
    +587 ms SOL_BAS  D/C/E/F  97  95  99 100  komut -160/ 840  yon    -38 rota     -8 hata  -30  rota  2776 mm
    +598 ms SOL      D/C/E/F  97  94  98  99  komut -600/ 580  yon    -44 rota     -8 hata  -36  rota  2780 mm
    +608 ms SOL      D/C/E/F  96  94  97  99  komut -600/ 580  yon    -47 rota     -9 hata  -38  rota  2782 mm
    +619 ms SOL      D/C/E/F  96  93  96  99  komut -440/ 580  yon    -50 rota     -9 hata  -42  rota  2785 mm
    +630 ms SOL      D/C/E/F  97  94  96  99  komut    0/ 580  yon    -53 rota     -9 hata  -43  rota  2787 mm
    +641 ms SOL      D/C/E/F  98  96  97 100  komut    0/ 580  yon    -54 rota     -9 hata  -45  rota  2789 mm
    +651 ms SOL      D/C/E/F  98  96  97 100  komut    0/ 580  yon    -54 rota     -8 hata  -46  rota  2791 mm
    +661 ms SOL      D/C/E/F  98  96  96 100  komut    0/ 580  yon    -55 rota     -8 hata  -47  rota  2793 mm
    +671 ms SOL      D/C/E/F  98  97  96 100  komut    0/ 580  yon    -54 rota     -8 hata  -46  rota  2794 mm
    +681 ms SOL      D/C/E/F  98  98  96  99  komut    0/ 580  yon    -53 rota     -7 hata  -46  rota  2796 mm
    +701 ms SOL      D/C/E/F  98  98  96  99  komut    0/ 580  yon    -53 rota     -7 hata  -45  rota  2797 mm
    +711 ms SOL      D/C/E/F  99  99  97  99  komut    0/ 580  yon    -49 rota     -6 hata  -43  rota  2801 mm
    +723 ms SOL      D/C/E/F  99  99  97  99  komut    0/ 580  yon    -48 rota     -6 hata  -41  rota  2803 mm
    +734 ms SOL      D/C/E/F  99  99  97  99  komut    0/ 580  yon    -46 rota     -6 hata  -40  rota  2804 mm
    +744 ms SOL      D/C/E/F  99  99  97  99  komut    0/ 580  yon    -44 rota     -5 hata  -39  rota  2805 mm
    +755 ms SOL      D/C/E/F  99  99  97  98  komut    0/ 580  yon    -42 rota     -5 hata  -37  rota  2807 mm
    +765 ms SOL      D/C/E/F  99  99  97  98  komut    0/ 580  yon    -40 rota     -5 hata  -35  rota  2809 mm
    +775 ms SOL      D/C/E/F  99  99  97  98  komut    0/ 580  yon    -38 rota     -3 hata  -35  rota  2809 mm
    +785 ms SOL      D/C/E/F  99  98  97  98  komut    0/ 580  yon    -36 rota     -4 hata  -32  rota  2811 mm
    +795 ms SOL      D/C/E/F  99  98  97  98  komut    0/ 580  yon    -34 rota     -2 hata  -32  rota  2811 mm
    +805 ms SOL      D/C/E/F  99  97  96  98  komut    0/ 580  yon    -32 rota     -3 hata  -29  rota  2813 mm
    +815 ms SOL      D/C/E/F  99  96  95  98  komut    0/ 580  yon    -29 rota     -4 hata  -25  rota  2815 mm
    +825 ms SOL      D/C/E/F  66  96  94  98  komut    0/ 580  yon    -27 rota     -3 hata  -24  rota  2816 mm
    +836 ms SOL      D/C/E/F  57  95  93  98  komut    0/ 580  yon    -25 rota     -2 hata  -23  rota  2817 mm
    +848 ms SOL      D/C/E/F  99  95  93  98  komut    0/ 580  yon    -22 rota     -2 hata  -19  rota  2821 mm
    +858 ms SOL      D/C/E/F  99  95  93  98  komut    0/ 580  yon    -20 rota     -2 hata  -18  rota  2823 mm
    +868 ms SOL      D/C/E/F  99  95  93  97  komut    0/ 580  yon    -18 rota     -2 hata  -16  rota  2825 mm
    +880 ms SOL      D/C/E/F  98  95  93  97  komut    0/ 580  yon    -15 rota     -1 hata  -14  rota  2828 mm
    +890 ms SOL      D/C/E/F  98  95  93  97  komut    0/ 580  yon    -13 rota     -1 hata  -12  rota  2830 mm
    +900 ms SOL      D/C/E/F  97  95  94  97  komut    0/ 580  yon    -11 rota     -0 hata  -11  rota  2832 mm
    +910 ms SOL      D/C/E/F  97  95  94  97  komut    0/ 580  yon     -9 rota     -1 hata   -9  rota  2835 mm
    +921 ms SOL      D/C/E/F  96  96  95  97  komut    0/ 580  yon     -7 rota     -1 hata   -7  rota  2838 mm
    +931 ms SOL      D/C/E/F  96  96  95  97  komut    0/ 580  yon     -5 rota     -0 hata   -5  rota  2840 mm
    +941 ms SOL      D/C/E/F  96  95  96  96  komut    0/ 580  yon     -4 rota     +0 hata   -4  rota  2903 mm
    +951 ms SOL      D/C/E/F  96  96  96  96  komut    0/ 580  yon     -2 rota     +1 hata   -2  rota  2966 mm
    +961 ms SOL      D/C/E/F  96  96  96  96  komut    0/ 580  yon     +0 rota     +1 hata   -1  rota  3031 mm
    +972 ms SOL      D/C/E/F  96  96  96  96  komut    0/ 580  yon     +2 rota     +3 hata   -0  rota  3077 mm
    +983 ms SOL      D/C/E/F  96  96  96  96  komut    0/ 580  yon     +4 rota     +4 hata   +1  rota  3146 mm
    +994 ms SOL      D/C/E/F  96  96  96  96  komut    0/ 580  yon     +7 rota     +5 hata   +2  rota  3194 mm
   +1004 ms SOL      D/C/E/F  96  96  96  96  komut    0/ 580  yon     +9 rota     +7 hata   +2  rota  3198 mm
   +1014 ms SOL      D/C/E/F  96  95  95  96  komut    0/ 580  yon    +11 rota     +8 hata   +3  rota  3204 mm
   +1026 ms SOL      D/C/E/F  96  95  95  96  komut    0/ 580  yon    +13 rota    +10 hata   +3  rota  3210 mm
   +1038 ms SOL      D/C/E/F  97  95  94  97  komut    0/ 580  yon    +16 rota    +12 hata   +3  rota  3214 mm
   +1050 ms SOL      D/C/E/F  97  96  94  97  komut    0/ 580  yon    +18 rota    +15 hata   +4  rota  3220 mm
   +1060 ms SOL      D/C/E/F  98  96  93  97  komut    0/ 580  yon    +21 rota    +17 hata   +4  rota  3224 mm
   +1071 ms SOL      D/C/E/F  98  96  94  97  komut    0/ 580  yon    +23 rota    +20 hata   +3  rota  3230 mm
   +1081 ms SOL      D/C/E/F  98  97  94  97  komut    0/ 580  yon    +26 rota    +23 hata   +2  rota  3236 mm
   +1092 ms SOL      D/C/E/F  99  97  93  97  komut    0/ 580  yon    +28 rota    +27 hata   +1  rota  3242 mm
   +1102 ms SOL      D/C/E/F  99  98  94  96  komut    0/ 580  yon    +30 rota    +29 hata   +1  rota  3246 mm
   +1112 ms SOL      D/C/E/F  99  98  94  96  komut    0/ 580  yon    +33 rota    +32 hata   +0  rota  3252 mm
   +1122 ms SOL      D/C/E/F 100  99  95  96  komut    0/ 580  yon    +35 rota    +35 hata   -0  rota  3256 mm
   +1132 ms SOL      D/C/E/F 100  99  95  96  komut    0/ 580  yon    +37 rota    +37 hata   +1  rota  3258 mm
   +1142 ms SOL      D/C/E/F 100  99  96  96  komut    0/ 580  yon    +40 rota    +38 hata   +2  rota  3261 mm
   +1152 ms SOL      D/C/E/F 100  99  97  96  komut    0/ 580  yon    +42 rota    +39 hata   +2  rota  3263 mm
   +1162 ms SOL      D/C/E/F 100  99  97  96  komut    0/ 580  yon    +44 rota    +42 hata   +2  rota  3268 mm
   +1174 ms SOL      D/C/E/F 100  99  97  96  komut    0/ 580  yon    +47 rota    +45 hata   +2  rota  3272 mm
   +1185 ms SOL      D/C/E/F 100  99  97  96  komut    0/ 580  yon    +49 rota    +48 hata   +1  rota  3278 mm
   +1197 ms SOL      D/C/E/F 100  99  97  97  komut    0/ 580  yon    +52 rota    +51 hata   +1  rota  3286 mm
   +1207 ms SOL      D/C/E/F 100  98  97  97  komut    0/ 580  yon    +54 rota    +54 hata   +1  rota  3288 mm
   +1218 ms SOL      D/C/E/F 100  97  97  97  komut    0/ 580  yon    +57 rota    +57 hata   +0  rota  3292 mm
   +1228 ms SOL      D/C/E/F  99  96  97  97  komut    0/ 580  yon    +59 rota    +59 hata   +0  rota  3297 mm
   +1238 ms SOL      D/C/E/F  99  95  97  97  komut    0/ 580  yon    +61 rota    +60 hata   +1  rota  3299 mm
   +1249 ms SOL      D/C/E/F  99  94  96  97  komut    0/ 580  yon    +64 rota    +61 hata   +2  rota  3302 mm
   +1259 ms SOL      D/C/E/F  98  94  96  97  komut    0/ 580  yon    +66 rota    +63 hata   +3  rota  3304 mm
   +1271 ms SOL      D/C/E/F  98  94  95  97  komut    0/ 580  yon    +68 rota    +66 hata   +2  rota  3310 mm
   +1281 ms SOL      D/C/E/F  97  94  95  97  komut    0/ 580  yon    +71 rota    +70 hata   +0  rota  3316 mm
   +1291 ms SOL      D/C/E/F  97  93  96  97  komut    0/ 580  yon    +73 rota    +73 hata   -0  rota  3321 mm
   +1302 ms SOL      D/C/E/F  97  94  96  97  komut    0/ 580  yon    +75 rota    +74 hata   +1  rota  3323 mm
   +1312 ms SOL      D/C/E/F  96  94  96  97  komut    0/ 580  yon    +77 rota    +75 hata   +1  rota  3325 mm
   +1323 ms SOL      D/C/E/F  96  95  96  97  komut    0/ 580  yon    +79 rota    +77 hata   +2  rota  3328 mm
   +1334 ms SOL      D/C/E/F  96  96  97  97  komut    0/ 580  yon    +81 rota    +79 hata   +2  rota  3332 mm
   +1344 ms SOL      D/C/E/F  96  96  97  97  komut    0/ 580  yon    +83 rota    +81 hata   +2  rota  3338 mm
   +1354 ms SOL      D/C/E/F  96  96  98  98  komut    0/ 580  yon    +85 rota    +83 hata   +2  rota  3342 mm
   +1364 ms SOL      D/C/E/F  96  96  99  98  komut    0/ 580  yon    +87 rota    +84 hata   +3  rota  3345 mm
   +1377 ms SOL_BIT  D/C/E/F  96  96  99  98  komut  640/ 130  yon    +90 rota    +85 hata   +5  rota  3349 mm
   +1388 ms T        D/C/E/F  96  97  99  98  komut  860/ 160  yon    +92 rota    +86 hata   +6  rota  3351 mm
   +1399 ms T        D/C/E/F  96  97  99  98  komut  890/ 190  yon    +94 rota    +87 hata   +7  rota  3354 mm
   +1409 ms T        D/C/E/F  96  98  99  98  komut  920/ 220  yon    +96 rota    +88 hata   +8  rota  3358 mm
   +1420 ms T        D/C/E/F  97  97  99  98  komut  908/ 291  yon    +98 rota    +89 hata   +9  rota  3361 mm
   +1432 ms T        D/C/E/F  97  96  99  98  komut  835/ 404  yon    +99 rota    +89 hata  +10  rota  3366 mm
   +1443 ms T        D/C/E/F  97  96  98  98  komut  776/ 463  yon   +100 rota    +90 hata  +10  rota  3370 mm
   +1454 ms T        D/C/E/F  98  96  97  98  komut  702/ 537  yon   +101 rota    +90 hata  +11  rota  3376 mm
   +1467 ms T        D/C/E/F  98  96  97  99  komut  643/ 596  yon   +101 rota    +90 hata  +11  rota  3380 mm
   +1478 ms T        D/C/E/F  98  96  96  99  komut  590/ 649  yon   +101 rota    +90 hata  +11  rota  3385 mm
   +1489 ms T        D/C/E/F  99  96  96  99  komut  539/ 700  yon   +101 rota    +90 hata  +11  rota  3390 mm
   +1500 ms T        D/C/E/F  99  96  96  99  komut  538/ 701  yon   +100 rota    +90 hata  +11  rota  3394 mm
   +1510 ms T        D/C/E/F  99  96  96  99  komut  512/ 727  yon   +100 rota    +90 hata  +10  rota  3399 mm
   +1523 ms T        D/C/E/F  99  97  96  99  komut  506/ 733  yon    +99 rota    +90 hata  +10  rota  3404 mm
   +1535 ms T        D/C/E/F  99  98  97  99  komut  516/ 723  yon    +99 rota    +90 hata   +9  rota  3409 mm
   +1546 ms T        D/C/E/F  99  98  97  99  komut  531/ 708  yon    +98 rota    +90 hata   +8  rota  3414 mm
   +1556 ms T        D/C/E/F  99  99  98  99  komut  597/ 642  yon    +98 rota    +90 hata   +8  rota  3418 mm
   +1576 ms T        D/C/E/F  99  99  98  99  komut  607/ 632  yon    +98 rota    +90 hata   +8  rota  3420 mm
   +1587 ms T        D/C/E/F  99  98  99  99  komut  696/ 543  yon    +98 rota    +90 hata   +8  rota  3433 mm
   +1597 ms T        D/C/E/F  99  98  99  99  komut  702/ 537  yon    +99 rota    +90 hata   +8  rota  3438 mm
   +1607 ms T        D/C/E/F  99  98  99  99  komut  705/ 534  yon    +99 rota    +90 hata   +9  rota  3443 mm
   +1618 ms T        D/C/E/F  99  97  99  99  komut  679/ 560  yon    +99 rota    +90 hata   +9  rota  3447 mm
   +1629 ms T        D/C/E/F  98  96  99  99  komut  672/ 567  yon   +100 rota    +90 hata   +9  rota  3453 mm
   +1639 ms T        D/C/E/F  98  95  99  99  komut  631/ 608  yon   +100 rota    +90 hata  +10  rota  3458 mm
   +1651 ms T        D/C/E/F  97  93  98  99  komut  620/ 619  yon   +100 rota    +90 hata  +10  rota  3465 mm
   +1662 ms T        D/C/E/F  97  92  98  99  komut  592/ 647  yon   +100 rota    +90 hata  +10  rota  3471 mm
   +1673 ms T        D/C/E/F  96  92  97  99  komut  570/ 669  yon   +100 rota    +90 hata  +10  rota  3476 mm
   +1685 ms T        D/C/E/F  96  92  96  99  komut  554/ 685  yon    +99 rota    +90 hata  +10  rota  3483 mm
   +1695 ms T        D/C/E/F  95  92  96  99  komut  545/ 694  yon    +99 rota    +90 hata   +9  rota  3488 mm
   +1706 ms T        D/C/E/F  95  92  96  99  komut  564/ 675  yon    +99 rota    +90 hata   +9  rota  3494 mm
   +1718 ms T        D/C/E/F  96  92  96  99  komut  586/ 653  yon    +98 rota    +90 hata   +9  rota  3502 mm
   +1731 ms T        D/C/E/F  96  93  96  99  komut  611/ 628  yon    +98 rota    +89 hata   +9  rota  3509 mm
   +1743 ms T        D/C/E/F  95  94  97  99  komut  644/ 595  yon    +98 rota    +89 hata   +9  rota  3516 mm
   +1755 ms T        D/C/E/F  96  95  97  99  komut  683/ 556  yon    +99 rota    +89 hata   +9  rota  3524 mm
   +1766 ms T        D/C/E/F  96  96  98  99  komut  687/ 552  yon    +99 rota    +89 hata  +10  rota  3529 mm
   +1777 ms T        D/C/E/F  95  97  98  99  komut  688/ 551  yon    +99 rota    +89 hata  +10  rota  3535 mm
   +1789 ms T        D/C/E/F  96  97  99  99  komut  671/ 568  yon   +100 rota    +89 hata  +10  rota  3542 mm
   +1800 ms T        D/C/E/F  96  98  99  99  komut  644/ 595  yon   +100 rota    +90 hata  +10  rota  3549 mm
   +1811 ms T        D/C/E/F  97  98  99  99  komut  599/ 640  yon   +100 rota    +90 hata  +10  rota  3555 mm
   +1822 ms T        D/C/E/F  97  99  99  99  komut  583/ 656  yon   +100 rota    +91 hata   +9  rota  3561 mm
   +1832 ms T        D/C/E/F  98  99  99  99  komut  571/ 668  yon   +100 rota    +92 hata   +8  rota  3566 mm
   +1844 ms T        D/C/E/F  98  98  98  99  komut  545/ 694  yon    +99 rota    +94 hata   +5  rota  3573 mm
   +1854 ms T        D/C/E/F  98  98  98  99  komut  552/ 687  yon    +99 rota    +96 hata   +3  rota  3576 mm
   +1866 ms T        D/C/E/F  99  97  97  99  komut  564/ 675  yon    +99 rota    +96 hata   +3  rota  3576 mm
   +1877 ms T        D/C/E/F  99  97  97  99  komut  606/ 633  yon    +98 rota    +96 hata   +3  rota  3576 mm
   +1888 ms T        D/C/E/F  99  96  96  99  komut  615/ 624  yon    +98 rota    +96 hata   +3  rota  3576 mm
   +1899 ms T        D/C/E/F  99  96  95  99  komut  624/ 615  yon    +98 rota    +96 hata   +3  rota  3576 mm
   +1910 ms T        D/C/E/F  99  96  95  99  komut  649/ 590  yon    +98 rota    +96 hata   +3  rota  3576 mm
   +1921 ms T        D/C/E/F  99  96  95  99  komut  651/ 588  yon    +99 rota    +96 hata   +3  rota  3576 mm
   +1931 ms T        D/C/E/F  99  97  95  99  komut  660/ 579  yon    +99 rota    +96 hata   +3  rota  3576 mm
   +1942 ms T        D/C/E/F  99  97  95  99  komut  637/ 602  yon    +99 rota    +96 hata   +3  rota  3576 mm
   +1953 ms T        D/C/E/F  99  97  95  99  komut  634/ 605  yon    +99 rota    +96 hata   +3  rota  3576 mm
   +1963 ms T        D/C/E/F  99  98  95  99  komut  631/ 608  yon    +99 rota    +96 hata   +4  rota  3576 mm
   +1975 ms T        D/C/E/F  99  98  96  99  komut  632/ 607  yon    +99 rota    +96 hata   +4  rota  3576 mm
   +1986 ms T        D/C/E/F  99  98  96  99  komut  528/ 711  yon    +99 rota    +96 hata   +4  rota  3576 mm
   +1997 ms T        D/C/E/F  99  97  97  99  komut  620/ 619  yon    +99 rota    +96 hata   +3  rota  3576 mm
   +2007 ms T        D/C/E/F  98  97  97  98  komut  605/ 634  yon    +99 rota    +96 hata   +3  rota  3576 mm
   +2018 ms T        D/C/E/F  98  96  97  98  komut  501/ 738  yon    +99 rota    +96 hata   +3  rota  3576 mm
   +2028 ms T        D/C/E/F  98  96  97  98  komut  499/ 740  yon    +98 rota    +96 hata   +2  rota  3576 mm
   +2041 ms T        D/C/E/F  98  96  97  98  komut  372/ 867  yon    +97 rota    +96 hata   +2  rota  3576 mm
   +2051 ms T        D/C/E/F  97  95  97  98  komut  321/ 918  yon    +96 rota    +96 hata   +0  rota  3576 mm
   +2064 ms T        D/C/E/F  97  95  97  98  komut  328/ 911  yon    +94 rota    +96 hata   -1  rota  3576 mm
   +2077 ms T        D/C/E/F  97  95  96  98  komut  438/ 801  yon    +93 rota    +95 hata   -3  rota  3576 mm
   +2088 ms T        D/C/E/F  97  95  95  98  komut  673/ 566  yon    +92 rota    +95 hata   -3  rota  3576 mm
   +2098 ms T        D/C/E/F  97  95  95  98  komut  788/ 451  yon    +93 rota    +96 hata   -3  rota  3576 mm
   +2109 ms T        D/C/E/F  97  95  95  98  komut  743/ 496  yon    +94 rota    +96 hata   -2  rota  3576 mm
   +2119 ms T        D/C/E/F  97  95  95  98  komut  641/ 598  yon    +94 rota    +96 hata   -2  rota  3576 mm
   +2130 ms T        D/C/E/F  96  95  94  98  komut  497/ 742  yon    +94 rota    +96 hata   -2  rota  3576 mm
   +2142 ms T        D/C/E/F  95  93  92  97  komut  421/ 818  yon    +93 rota    +96 hata   -3  rota  3576 mm
   +2152 ms T        D/C/E/F  93  93  88  86  komut  362/ 877  yon    +92 rota    +96 hata   -4  rota  3576 mm
   +2164 ms T        D/C/E/F  93  92  86  79  komut  542/ 672  yon    +91 rota    +96 hata   -5  rota  3576 mm
   +2178 ms T        D/C/E/F  95  96  91  96  komut  498/ 741  yon    +90 rota    +96 hata   -6  rota  3576 mm
   +2191 ms T        D/C/E/F  99  99  97  97  komut  512/ 727  yon    +89 rota    +96 hata   -6  rota  3576 mm
   +2202 ms T        D/C/E/F 100 100  99 100  komut  614/ 625  yon    +89 rota    +96 hata   -6  rota  3576 mm
   +2215 ms T        D/C/E/F  86 100  80  90  komut  639/ 595  yon    +89 rota    +96 hata   -6  rota  3576 mm
   +2226 ms T        D/C/E/F 100 100 100 100  komut  643/ 596  yon    +89 rota    +96 hata   -6  rota  3576 mm
   +2238 ms T        D/C/E/F 100 100 100 100  komut  697/ 542  yon    +90 rota    +96 hata   -6  rota  3576 mm
   +2248 ms T        D/C/E/F 100 100  99  98  komut  717/ 522  yon    +90 rota    +96 hata   -6  rota  3576 mm
   +2260 ms T        D/C/E/F 100  99  98  93  komut  733/ 506  yon    +91 rota    +96 hata   -5  rota  3576 mm
   +2272 ms T        D/C/E/F 100  99  96  60  komut 1000/ 170  yon    +91 rota    +96 hata   -4  rota  3576 mm
   +2281 ms SAG_BAS  D/C/E/F  91  84  33  31  komut  840/-149  yon    +92 rota    +96 hata   -4  rota  3576 mm
   +2291 ms SAG      D/C/E/F  57  50  12  12  komut  580/-600  yon    +92 rota    +96 hata   -3  rota  3576 mm
   +2295 ms SAG_BIT  D/C/E/F  37  27  12   3  komut  620/-440  yon    +93 rota    +96 hata   -3  rota  3576 mm
   +2306 ms K        D/C/E/F  23  12   0   0  komut  620/  40  yon    +93 rota    +96 hata   -2  rota  3576 mm
   +2317 ms K        D/C/E/F  13   2   0   0  komut  620/ 520  yon    +94 rota    +96 hata   -2  rota  3576 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  338 | 59.8 / 18.8 |  9.7 | 3 |  57% | 2
 8 R90C  ->  7 L90C  |  428 |  471 | 19.1 /  5.7 | 11.1 | 4 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.86 | SOL |  +48 |  156 | 10 L90C (+17) | kose | 91/96/97/97
  2.37 | SOL |  +26 |   89 | 10 L90C (+131) | kose | 93/99/97/99
  2.52 | SAG |  -24 |  221 | 10 L90C (+152) | ters_kipirti | 97/94/97/99
  2.92 | SOL |  +22 |   82 | 10 L90C (+152) | kose | 99/96/95/96
  3.06 | SAG |  -22 |  175 | 10 L90C (+192) | ters_kipirti | 98/99/98/98
  3.62 | SOL |  +24 |   85 | 10 L90C (+360) | kose | 87/95/96/99
  3.75 | SAG |  -25 |  263 | - | duzeltme | 96/97/98/100
  4.52 | SAG |  -45 |  284 | 9 R90C (+32) | kose | 97/98/17/8
  5.41 | SAG |  -36 |  124 | 8 R90C (+18) | kose | 99/99/97/98
  5.79 | SAG |  -26 |  124 | 8 R90C (+100) | kose | 99/99/99/89
  6.13 | SOL |  +22 |   86 | 8 R90C (+156) | ters_kipirti | 100/96/97/99
  6.26 | SAG |  -26 |  213 | 8 R90C (+156) | kose | 98/98/98/100
  7.61 | SOL |  +42 |  158 | 7 L90C (+6) | kose | 99/96/93/98
  8.05 | SOL |  +32 |  138 | 7 L90C (+104) | kose | 100/96/94/96
  8.54 | SAG |  -23 |   58 | 6 GAP (-1) | duzeltme | 98/96/98/84
  8.63 | SOL | +128 |  790 | 6 GAP (+28) | duzeltme | 97/95/99/100
 10.32 | SAG |   +1 |   14 | 4 L60S (+8) | ters_kipirti | 91/84/33/31

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 17 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.86 | Sol | 91 | 96 | Yay | S viraj sonu |
| 2 | 2.37 | Sol | 93 | 99 | Yay | S viraj sonu |
| 3 | 2.52 | Sağ | 99 | 97 | Yay | S viraj sonu |
| 4 | 2.92 | Sol | 99 | 96 | Yay | S viraj sonu |
| 5 | 3.06 | Sağ | 98 | 98 | Yay | S viraj sonu |
| 6 | 3.62 | Sol | 87 | 95 | Yay | S viraj sonu |
| 7 | 3.75 | Sağ | 100 | 98 | Yay | S viraj sonu ile S viraj 2 arası |
| 8 | 4.52 | Sağ | 8 | 17 | Keskin | S viraj 2 |
| 9 | 5.41 | Sağ | 98 | 97 | Yay | S viraj 1 |
| 10 | 5.79 | Sağ | 89 | 99 | Yay | S viraj 1 |
| 11 | 6.13 | Sol | 100 | 96 | Yay | S viraj 1 |
| 12 | 6.26 | Sağ | 100 | 98 | Yay | S viraj 1 |
| 13 | 7.61 | Sol | 99 | 96 | Yay | kesikli bölümün alt köşesi |
| 14 | 8.05 | Sol | 100 | 96 | Yay | kesikli bölümün alt köşesi |
| 15 | 8.54 | Sağ | 84 | 98 | Yay | kesikli bölüm |
| 16 | 8.63 | Sol | 97 | 95 | Yay | kesikli bölüm |
| 17 | 10.32 | Sağ | 31 | 33 | Keskin | çapraz sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.76 | 1.76 | Sağ | 64 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.77 | 1.77 | Sol | 58 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.82 | 1.82 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.84 | 1.86 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.00 | 2.00 | Sol | 39 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.08 | 2.09 | Sol | 65 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.20 | 2.20 | Sol | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.31 | 2.37 | Sol | 15 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.51 | 2.51 | Sağ | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.66 | 2.66 | Sağ | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.69 | 2.69 | Sağ | 37 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.85 | 2.92 | Sol | 20 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.04 | 3.05 | Sağ | 13 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.18 | 3.18 | Sağ | 57 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.21 | 3.21 | Sağ | 16 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.37 | 3.40 | Sol | 66 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.54 | 3.61 | Sol | 33 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.94 | 3.94 | Sağ | 54 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.97 | 3.98 | Sağ | 15 | altı | S viraj 2 | Yeni dönüş yok |
| 4.04 | 4.05 | Sol | 58 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 4.52 | 4.52 | Sağ | 8 | altı | S viraj 2 | 4.52 sn dönüş başladı (okuma 8), 45° / 284 ms |
| 4.54 | 4.54 | Sağ | 9 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.72 | 4.73 | Sağ | 13 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.77 | 4.77 | Sağ | 30 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 5.39 | 5.39 | Sağ | 26 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.47 | 5.48 | Sağ | 8 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.52 | 5.52 | Sağ | 47 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.84 | 5.84 | Sağ | 52 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.87 | 5.87 | Sağ | 65 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.97 | 5.99 | Sol | 19 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.03 | 6.07 | Sol | 25 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.12 | 6.12 | Sol | 44 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.22 | 6.22 | Sağ | 66 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.25 | 6.25 | Sağ | 46 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.44 | 6.44 | Sağ | 42 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 7.54 | 7.55 | Sol | 24 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 7.59 | 7.60 | Sol | 23 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 7.71 | 7.71 | Sol | 62 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.74 | 7.74 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.01 | 8.01 | Sol | 59 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.04 | 8.04 | Sol | 48 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.13 | 8.13 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.43 | 8.43 | Sağ | 44 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 8.53 | 8.53 | Sağ | 8 | altı | kesikli bölüm | Yeni dönüş yok |
| 8.62 | 8.62 | Sol | 42 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 8.87 | 8.88 | Sol | 57 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 10.32 | 10.34 | Sağ | 12 | altı | çapraz sonu | 10.32 sn dönüş başladı (okuma 31), 1° / 14 ms, keskin köşe |
| 10.34 | 10.36 | Sol | 13 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 4.4, 8 R90C 5.4, 7 L90C 7.6, 6 GAP 8.6, 5 L90C 9.0, 4 L60S 9.9

Gorseller:
- docs/analiz/pyb3_v41_kosu1/2026-11-26-pyb3-v41-kosu1_kart.png
- docs/analiz/pyb3_v41_kosu1/2026-11-26-pyb3-v41-kosu1_donusler.png
- docs/analiz/pyb3_v41_kosu1/2026-11-26-pyb3-v41-kosu1_genel.png
- docs/analiz/pyb3_v41_kosu1/2026-11-26-pyb3-v41-kosu1_yon.png
- docs/analiz/pyb3_v41_kosu1/2026-11-26-pyb3-v41-kosu1_olay1.png
