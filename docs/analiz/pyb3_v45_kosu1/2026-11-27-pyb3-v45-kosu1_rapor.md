# Kosu analizi: 2026-11-27-pyb3-v45-kosu1

Kaynak: YOGUN bellek kaydi (740 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 21.
Hizalama: robot ve rota yonu arasinda ortalama 1.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3699 / 14096 mm ilerledi).
Son durum: DUR. Donus 5 (kose 5, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 1.6 sn. Ani teker komut degisimi 5 (0.6/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (6.81 - 8.05 sn)
Yer: rota 2651 mm: onceki eleman 7 L90C (39 mm geride), sonraki 6 GAP (97 mm ileride)
- 300 mm robot yolunda rota 952 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -78 ms robotun SOLUNDA 12 mm, -65 ms robotun SOLUNDA 12 mm, -54 ms robotun SOLUNDA 12 mm, -43 ms robotun SOLUNDA 12 mm, -32 ms robotun SOLUNDA 12 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -115 ms T        D/C/E/F  96  96  98  98  komut  584/ 587  yon    -15 rota     -5 hata  -10  rota  2602 mm
    -102 ms T        D/C/E/F  96  74  98  98  komut  545/ 609  yon    -15 rota     -4 hata  -11  rota  2606 mm
     -91 ms T        D/C/E/F  97  57  98  98  komut  501/ 616  yon    -15 rota     -3 hata  -12  rota  2611 mm
     -78 ms T        D/C/E/F  98  41  98  98  komut  442/ 641  yon    -15 rota     -2 hata  -13  rota  2616 mm
     -65 ms T        D/C/E/F  98  17  98  98  komut  395/ 658  yon    -15 rota     -2 hata  -13  rota  2622 mm
     -54 ms T        D/C/E/F  98   3  98  98  komut  418/ 635  yon    -15 rota     -1 hata  -14  rota  2626 mm
     -43 ms T        D/C/E/F  99   2  99  98  komut  428/ 625  yon    -15 rota     -1 hata  -14  rota  2632 mm
     -32 ms T        D/C/E/F  99  46  99  98  komut  512/ 567  yon    -15 rota     -1 hata  -14  rota  2637 mm
     -21 ms T        D/C/E/F 100 100  99  99  komut  594/ 540  yon    -14 rota     -1 hata  -14  rota  2642 mm
     -10 ms T        D/C/E/F 100 100  99  99  komut  626/ 545  yon    -14 rota     -1 hata  -13  rota  2646 mm
      +0 ms T        D/C/E/F 100 100 100  99  komut  628/ 543  yon    -13 rota     -1 hata  -13  rota  2651 mm
     +10 ms T        D/C/E/F 100 100 100  99  komut  627/ 543  yon    -13 rota     -1 hata  -12  rota  2656 mm
     +21 ms T        D/C/E/F 100 100 100  99  komut  629/ 542  yon    -12 rota     -0 hata  -12  rota  2661 mm
     +31 ms T        D/C/E/F 100 100 100  99  komut  623/ 548  yon    -12 rota     -0 hata  -12  rota  2666 mm
     +42 ms T        D/C/E/F 100  99 100  99  komut  619/ 552  yon    -11 rota     +0 hata  -11  rota  2671 mm
     +54 ms T        D/C/E/F 100  98 100 100  komut  609/ 562  yon    -11 rota     +1 hata  -12  rota  2680 mm
     +65 ms T        D/C/E/F 100  97  99 100  komut  599/ 572  yon    -11 rota     +2 hata  -12  rota  2684 mm
     +75 ms T        D/C/E/F 100  96  99 100  komut  591/ 580  yon    -11 rota     +3 hata  -13  rota  2689 mm
     +86 ms T        D/C/E/F 100  63  98 100  komut  544/ 586  yon    -11 rota     +4 hata  -15  rota  2695 mm
     +98 ms T        D/C/E/F  99  12  98 100  komut  366/ 692  yon    -11 rota     +6 hata  -16  rota  2700 mm
    +110 ms T        D/C/E/F  99  25  97 100  komut  394/ 659  yon    -11 rota     +7 hata  -18  rota  2706 mm
    +123 ms T        D/C/E/F  99  48  97 100  komut  488/ 610  yon    -11 rota     +9 hata  -20  rota  2712 mm
    +133 ms T        D/C/E/F  99  93  97 100  komut  581/ 585  yon    -11 rota    +10 hata  -21  rota  2718 mm
    +144 ms T        D/C/E/F  99  97  97 100  komut  588/ 583  yon    -11 rota     +9 hata  -20  rota  2724 mm
    +154 ms T        D/C/E/F  99  97  97 100  komut  593/ 578  yon    -11 rota     +8 hata  -19  rota  2729 mm
    +164 ms T        D/C/E/F  88  97  97 100  komut  599/ 572  yon    -11 rota     +5 hata  -16  rota  2735 mm
    +175 ms T        D/C/E/F  77  98  98 100  komut  560/ 579  yon    -11 rota     +3 hata  -14  rota  2739 mm
    +186 ms T        D/C/E/F  68  98  98 100  komut  453/ 628  yon    -11 rota     +1 hata  -12  rota  2744 mm
    +197 ms T        D/C/E/F  61  98  99 100  komut  383/ 653  yon    -11 rota     -1 hata   -9  rota  2749 mm
    +207 ms T        D/C/E/F  56  98 100 100  komut  316/ 688  yon    -10 rota     -4 hata   -7  rota  2754 mm
    +218 ms T        D/C/E/F  35  98 100 100  komut   93/ 853  yon    -10 rota     -7 hata   -3  rota  2761 mm
    +231 ms T        D/C/E/F  25  98  99 100  komut    0/1000  yon    -10 rota     -8 hata   -2  rota  2767 mm
    +242 ms T        D/C/E/F  19  99 100 100  komut    0/1000  yon    -10 rota     -9 hata   -1  rota  2773 mm
    +252 ms T        D/C/E/F  15  98 100 100  komut    0/ 986  yon     -9 rota     -9 hata   -0  rota  2778 mm
    +262 ms T        D/C/E/F  11  98 100 100  komut    0/ 976  yon     -9 rota     -9 hata   +0  rota  2783 mm
    +273 ms T        D/C/E/F  14  98  99 100  komut    0/ 930  yon     -8 rota     -8 hata   +0  rota  2790 mm
    +283 ms T        D/C/E/F  73  97  99 100  komut  240/ 690  yon     -6 rota     -6 hata   -0  rota  2824 mm
    +293 ms T        D/C/E/F  98  96  98  99  komut  480/ 450  yon     -4 rota     -3 hata   -1  rota  2920 mm
    +303 ms T        D/C/E/F  98  96  98  99  komut  664/ 464  yon     -2 rota     -0 hata   -2  rota  3016 mm
    +307 ms SOL_BAS  D/C/E/F  98  96  97  99  komut  584/ 505  yon     -1 rota     +0 hata   -1  rota  3040 mm
    +318 ms SOL      D/C/E/F  98  97  97  99  komut  344/ 505  yon     +2 rota     +2 hata   +0  rota  3160 mm
    +330 ms SOL      D/C/E/F  99  97  97 100  komut  104/ 505  yon     +6 rota     +5 hata   +2  rota  3192 mm
    +341 ms SOL      D/C/E/F  99  97  97 100  komut    0/ 505  yon    +10 rota     +7 hata   +2  rota  3204 mm
    +351 ms SOL      D/C/E/F 100  97  97 100  komut    0/ 505  yon    +13 rota    +10 hata   +3  rota  3210 mm
    +361 ms SOL      D/C/E/F 100  98  97 100  komut    0/ 505  yon    +16 rota    +13 hata   +3  rota  3218 mm
    +371 ms SOL      D/C/E/F 100  98  97 100  komut    0/ 505  yon    +20 rota    +16 hata   +3  rota  3224 mm
    +381 ms SOL      D/C/E/F 100  99  97 100  komut    0/ 505  yon    +22 rota    +19 hata   +4  rota  3230 mm
    +391 ms SOL      D/C/E/F 100  99  97 100  komut    0/ 505  yon    +26 rota    +22 hata   +3  rota  3234 mm
    +401 ms SOL      D/C/E/F 100 100  98 100  komut    0/ 505  yon    +28 rota    +25 hata   +3  rota  3240 mm
    +413 ms SOL      D/C/E/F 100 100  98 100  komut    0/ 505  yon    +32 rota    +29 hata   +2  rota  3246 mm
    +424 ms SOL      D/C/E/F 100 100  99 100  komut    0/ 505  yon    +34 rota    +33 hata   +1  rota  3254 mm
    +436 ms SOL      D/C/E/F 100  99  99 100  komut    0/ 505  yon    +37 rota    +37 hata   +0  rota  3260 mm
    +446 ms SOL      D/C/E/F 100  99  98 100  komut    0/ 505  yon    +39 rota    +40 hata   -1  rota  3265 mm
    +457 ms SOL      D/C/E/F 100  99  99 100  komut    0/ 505  yon    +41 rota    +41 hata   -0  rota  3268 mm
    +468 ms SOL      D/C/E/F 100  98  98  99  komut    0/ 505  yon    +43 rota    +43 hata   +0  rota  3270 mm
    +480 ms SOL      D/C/E/F  99  97  98  99  komut    0/ 505  yon    +45 rota    +44 hata   +1  rota  3273 mm
    +492 ms SOL      D/C/E/F  99  96  98  99  komut    0/ 505  yon    +47 rota    +46 hata   +1  rota  3276 mm
    +502 ms SOL      D/C/E/F  99  95  97  99  komut    0/ 505  yon    +48 rota    +47 hata   +1  rota  3278 mm
    +512 ms SOL      D/C/E/F  98  95  97  99  komut    0/ 505  yon    +50 rota    +48 hata   +1  rota  3280 mm
    +522 ms SOL      D/C/E/F  98  95  96  99  komut    0/ 505  yon    +51 rota    +50 hata   +1  rota  3282 mm
    +532 ms SOL      D/C/E/F  98  94  96  99  komut    0/ 505  yon    +52 rota    +51 hata   +1  rota  3285 mm
    +543 ms SOL      D/C/E/F  97  94  95  99  komut    0/ 505  yon    +54 rota    +52 hata   +1  rota  3287 mm
    +553 ms SOL      D/C/E/F  97  94  95  99  komut    0/ 505  yon    +55 rota    +54 hata   +1  rota  3289 mm
    +565 ms SOL      D/C/E/F  97  94  95  98  komut    0/ 505  yon    +57 rota    +55 hata   +1  rota  3292 mm
    +575 ms SOL      D/C/E/F  97  95  95  98  komut    0/ 505  yon    +58 rota    +57 hata   +2  rota  3295 mm
    +593 ms SOL      D/C/E/F  97  96  96  98  komut    0/ 505  yon    +59 rota    +57 hata   +2  rota  3295 mm
    +604 ms SOL      D/C/E/F  97  96  96  98  komut    0/ 505  yon    +63 rota    +63 hata   +0  rota  3304 mm
    +615 ms SOL      D/C/E/F  97  97  96  98  komut    0/ 505  yon    +65 rota    +65 hata   -1  rota  3308 mm
    +625 ms SOL      D/C/E/F  97  97  96  98  komut    0/ 505  yon    +66 rota    +67 hata   -1  rota  3313 mm
    +635 ms SOL      D/C/E/F  97  98  97  98  komut    0/ 505  yon    +68 rota    +69 hata   -1  rota  3314 mm
    +645 ms SOL      D/C/E/F  97  98  97  98  komut    0/ 505  yon    +70 rota    +70 hata   -0  rota  3316 mm
    +655 ms SOL      D/C/E/F  97  98  97  98  komut    0/ 505  yon    +72 rota    +71 hata   +1  rota  3319 mm
    +665 ms SOL      D/C/E/F  97  98  97  98  komut    0/ 505  yon    +74 rota    +73 hata   +1  rota  3322 mm
    +675 ms SOL      D/C/E/F  98  99  97  98  komut    0/ 505  yon    +76 rota    +75 hata   +1  rota  3326 mm
    +685 ms SOL      D/C/E/F  98  98  97  97  komut    0/ 505  yon    +77 rota    +77 hata   +0  rota  3330 mm
    +696 ms SOL      D/C/E/F  98  98  97  97  komut    0/ 505  yon    +79 rota    +79 hata   +0  rota  3334 mm
    +706 ms SOL      D/C/E/F  99  98  96  97  komut    0/ 505  yon    +81 rota    +81 hata   -0  rota  3351 mm
    +718 ms SOL      D/C/E/F  99  97  96  97  komut    0/ 505  yon    +83 rota    +84 hata   -1  rota  3381 mm
    +728 ms SOL      D/C/E/F  99  97  95  97  komut    0/ 505  yon    +85 rota    +86 hata   -1  rota  3411 mm
    +738 ms SOL      D/C/E/F 100  97  95  97  komut    0/ 505  yon    +87 rota    +89 hata   -2  rota  3441 mm
    +749 ms SOL      D/C/E/F  99  97  94  97  komut    0/ 505  yon    +89 rota    +90 hata   -1  rota  3470 mm
    +759 ms SOL      D/C/E/F  99  97  94  97  komut    0/ 505  yon    +91 rota    +91 hata   -0  rota  3498 mm
    +769 ms SOL      D/C/E/F 100  97  94  97  komut    0/ 505  yon    +92 rota    +91 hata   +2  rota  3540 mm
    +781 ms SOL      D/C/E/F 100  98  94  97  komut    0/ 505  yon    +94 rota    +92 hata   +3  rota  3568 mm
    +791 ms SOL      D/C/E/F 100  98  94  97  komut    0/ 505  yon    +96 rota    +94 hata   +3  rota  3572 mm
    +801 ms SOL      D/C/E/F 100  98  95  97  komut    0/ 505  yon    +98 rota    +96 hata   +3  rota  3576 mm
    +811 ms SOL      D/C/E/F 100  98  95  97  komut    0/ 505  yon   +100 rota    +98 hata   +3  rota  3580 mm
    +821 ms SOL      D/C/E/F 100  99  96  97  komut    0/ 505  yon   +102 rota   +100 hata   +3  rota  3582 mm
    +832 ms SOL      D/C/E/F 100  98  96  97  komut    0/ 505  yon   +104 rota   +102 hata   +3  rota  3586 mm
    +842 ms SOL      D/C/E/F 100  98  97  97  komut    0/ 505  yon   +106 rota   +104 hata   +3  rota  3588 mm
    +852 ms SOL      D/C/E/F  99  98  97  97  komut    0/ 505  yon   +108 rota   +105 hata   +3  rota  3590 mm
    +862 ms SOL      D/C/E/F  99  98  97  97  komut    0/ 505  yon   +110 rota   +108 hata   +3  rota  3591 mm
    +872 ms SOL      D/C/E/F  99  97  97  97  komut    0/ 505  yon   +112 rota   +110 hata   +2  rota  3594 mm
    +882 ms SOL      D/C/E/F  98  97  97  97  komut    0/ 505  yon   +114 rota   +113 hata   +1  rota  3596 mm
    +892 ms SOL      D/C/E/F  98  96  97  97  komut    0/ 505  yon   +116 rota   +116 hata   +1  rota  3598 mm
    +902 ms SOL      D/C/E/F  98  96  97  97  komut    0/ 505  yon   +118 rota   +119 hata   -0  rota  3601 mm
    +912 ms SOL      D/C/E/F  97  95  96  97  komut    0/ 505  yon   +120 rota   +121 hata   -1  rota  3602 mm
    +923 ms SOL      D/C/E/F  97  95  96  97  komut    0/ 505  yon   +122 rota   +123 hata   -1  rota  3604 mm
    +933 ms SOL      D/C/E/F  97  94  96  97  komut    0/ 505  yon   +124 rota   +125 hata   -2  rota  3606 mm
    +938 ms SOL      D/C/E/F  97  94  96  97  komut    0/ 505  yon   +125 rota   +126 hata   -2  rota  3607 mm
    +950 ms SOL_BIT  D/C/E/F  97  94  95  97  komut  320/ 384  yon   +127 rota   +127 hata   -0  rota  3608 mm
    +963 ms T        D/C/E/F  97  94  95  97  komut  624/ 424  yon   +129 rota   +128 hata   +1  rota  3608 mm
    +975 ms T        D/C/E/F  97  94  95  97  komut  664/ 464  yon   +131 rota   +127 hata   +4  rota  3608 mm
    +985 ms T        D/C/E/F  97  95  95  97  komut  685/ 485  yon   +133 rota   +131 hata   +2  rota  3611 mm
    +997 ms T        D/C/E/F  97  95  95  97  komut  685/ 485  yon   +134 rota   +134 hata   +1  rota  3614 mm
   +1007 ms T        D/C/E/F  97  96  95  97  komut  667/ 504  yon   +136 rota   +136 hata   -0  rota  3616 mm
   +1019 ms T        D/C/E/F  96  96  96  97  komut  643/ 528  yon   +137 rota   +136 hata   +1  rota  3616 mm
   +1029 ms T        D/C/E/F  97  97  96  96  komut  628/ 543  yon   +137 rota   +136 hata   +1  rota  3616 mm
   +1040 ms T        D/C/E/F  97  98  97  96  komut  620/ 551  yon   +138 rota   +136 hata   +2  rota  3616 mm
   +1051 ms T        D/C/E/F  97  98  97  96  komut  625/ 546  yon   +138 rota   +136 hata   +3  rota  3616 mm
   +1061 ms T        D/C/E/F  97  98  97  96  komut  638/ 533  yon   +139 rota   +137 hata   +2  rota  3617 mm
   +1071 ms T        D/C/E/F  98  99  97  96  komut  640/ 531  yon   +140 rota   +142 hata   -2  rota  3623 mm
   +1081 ms T        D/C/E/F  98  99  98  95  komut  647/ 524  yon   +140 rota   +142 hata   -2  rota  3624 mm
   +1092 ms T        D/C/E/F  98  99  97  92  komut  649/ 522  yon   +141 rota   +142 hata   -1  rota  3624 mm
   +1103 ms T        D/C/E/F  98  99  95  86  komut  639/ 532  yon   +142 rota   +142 hata   -1  rota  3624 mm
   +1114 ms T        D/C/E/F  71  82  83  72  komut  658/ 506  yon   +143 rota   +145 hata   -2  rota  3628 mm
   +1127 ms T        D/C/E/F  56  67  70  66  komut  486/ 638  yon   +143 rota   +148 hata   -5  rota  3636 mm
   +1137 ms T        D/C/E/F  47  56  61  63  komut  444/ 665  yon   +142 rota   +148 hata   -6  rota  3640 mm
   +1148 ms T        D/C/E/F  41  50  56  65  komut  417/ 675  yon   +142 rota   +148 hata   -7  rota  3646 mm
   +1161 ms T        D/C/E/F  37  44  44  56  komut  478/ 647  yon   +141 rota   +148 hata   -7  rota  3653 mm
   +1171 ms K        D/C/E/F  24  38  31  40  komut  565/ 565  yon   +141 rota   +148 hata   -7  rota  3660 mm
   +1181 ms K        D/C/E/F  17  26  17  23  komut  565/ 565  yon   +141 rota   +148 hata   -7  rota  3665 mm
   +1191 ms K        D/C/E/F  10  13   6  10  komut  565/ 565  yon   +141 rota   +148 hata   -7  rota  3670 mm
   +1201 ms K        D/C/E/F   5   2   0   1  komut  565/ 565  yon   +141 rota   +148 hata   -7  rota  3675 mm
   +1211 ms K        D/C/E/F   1   0   0   0  komut  565/ 565  yon   +141 rota   +148 hata   -7  rota  3680 mm
   +1221 ms K        D/C/E/F   0   0   0   0  komut  565/ 565  yon   +141 rota   +148 hata   -7  rota  3685 mm
   +1232 ms K        D/C/E/F   0   0   0   0  komut  565/ 565  yon   +141 rota   +148 hata   -7  rota  3690 mm
   +1242 ms K        D/C/E/F   0   0   0   0  komut  565/ 565  yon   +141 rota   +148 hata   -7  rota  3696 mm
   +1252 ms K        D/C/E/F   0   0   0   0  komut  565/ 565  yon   +140 rota   +148 hata   -8  rota  3700 mm
   +1262 ms K        D/C/E/F   0   0   0   0  komut  565/ 565  yon   +140 rota   +148 hata   -8  rota  3705 mm
   +1272 ms K        D/C/E/F   0   0   0   0  komut  565/ 565  yon   +139 rota   +148 hata   -9  rota  3712 mm
   +1282 ms K        D/C/E/F   0   0   0   0  komut  565/ 565  yon   +138 rota   +148 hata  -10  rota  3717 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  527 |  0.7 /  0.2 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  516 |  1.4 /  0.4 |  0.0 | 0 |  98% | 0
 4 L60S  ->  3 R60S  |  396 |  540 |  3.6 /  1.2 | 20.0 | 0 |   0% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  2.10 | SOL |  +61 |  272 | 10 L90C (+6) | kose | 96/95/97/99
  3.75 | SAG |  -60 |  243 | 9 R90C (+13) | kose | 98/97/94/97
  4.64 | SAG |  -55 |  216 | 8 R90C (+24) | kose | 99/97/97/100
  6.26 | SOL |  +54 |  252 | 7 L90C (+8) | kose | 97/94/94/97
  7.12 | SOL | +128 |  643 | 5 L90C (-144) | kose | 98/96/97/99

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 5 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 2.10 | Sol | 96 | 95 | Yay | S viraj sonu |
| 2 | 3.75 | Sağ | 97 | 94 | Yay | S viraj 2 |
| 3 | 4.64 | Sağ | 100 | 97 | Yay | S viraj 1 |
| 4 | 6.26 | Sol | 97 | 94 | Yay | kesikli bölümün alt köşesi |
| 5 | 7.12 | Sol | 98 | 96 | Yay | sağ üst yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.99 | 1.99 | Sağ | 49 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.99 | 1.99 | Sol | 58 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.04 | 2.04 | Sol | 18 | altı | S viraj sonu | Yeni dönüş yok |
| 2.06 | 2.07 | Sol | 13 | altı | S viraj sonu | Yeni dönüş yok |
| 2.30 | 2.30 | Sol | 16 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.33 | 2.34 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.69 | 3.69 | Sağ | 49 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.92 | 3.92 | Sağ | 9 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.96 | 3.96 | Sağ | 41 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.58 | 4.58 | Sağ | 49 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.61 | 4.61 | Sağ | 31 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.79 | 4.79 | Sağ | 45 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.83 | 4.84 | Sağ | 8 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 6.19 | 6.19 | Sol | 46 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.24 | 6.24 | Sol | 61 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.43 | 6.43 | Sol | 25 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.48 | 6.49 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.99 | 7.09 | Sol | 11 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 7.92 | 8.00 | Sağ | 10 | altı | çapraz sonu sonrası | Kavşak |
| 7.92 | 8.00 | Sol | 10 | altı | çapraz sonu sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 2.1, 9 R90C 3.7, 8 R90C 4.6, 7 L90C 6.3, 6 GAP 7.0, 5 L90C 7.1, 4 L60S 7.6

Gorseller:
- docs/analiz/pyb3_v45_kosu1/2026-11-27-pyb3-v45-kosu1_kart.png
- docs/analiz/pyb3_v45_kosu1/2026-11-27-pyb3-v45-kosu1_donusler.png
- docs/analiz/pyb3_v45_kosu1/2026-11-27-pyb3-v45-kosu1_genel.png
- docs/analiz/pyb3_v45_kosu1/2026-11-27-pyb3-v45-kosu1_yon.png
- docs/analiz/pyb3_v45_kosu1/2026-11-27-pyb3-v45-kosu1_olay1.png
