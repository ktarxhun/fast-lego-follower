# Kosu analizi: 2026-11-26-pb-v25-sarjli-kosu3

Kaynak: YOGUN bellek kaydi (2284 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 24.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 87, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +5 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 12424 / 14096 mm ilerledi).
Son durum: DUR. Donus 34 (kose 26, duzlukte duzeltme 1, kavsakta 1, ters taraf kipirtisi 4, TERS 2), donuslerde toplam 9.8 sn. Ani teker komut degisimi 126 (5.1/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (17.17 - 17.95 sn)
Yer: rota 9083 mm: onceki eleman 24 L90C (263 mm geride), sonraki 23 X (17 mm ileride)
- 300 mm robot yolunda rota 560 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -64 ms robotun SAGINDA 3 mm, -42 ms robotun SOLUNDA 4 mm, -32 ms robotun SAGINDA 5 mm, -22 ms robotun SOLUNDA 4 mm, -10 ms robotun SAGINDA 9 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -107 ms T        D/C/E/F  92  78  69  87  komut 1000/ 955  yon   +544 rota   +542 hata   +2  rota  9000 mm
     -97 ms T        D/C/E/F  90  80  69  87  komut 1000/ 947  yon   +543 rota   +542 hata   +2  rota  9009 mm
     -85 ms T        D/C/E/F  93  79  71  86  komut  985/ 974  yon   +543 rota   +542 hata   +2  rota  9017 mm
     -75 ms T        D/C/E/F  89  78  72  89  komut  983/ 976  yon   +543 rota   +542 hata   +1  rota  9025 mm
     -64 ms T        D/C/E/F  89  77  73  87  komut  948/1000  yon   +543 rota   +542 hata   +1  rota  9033 mm
     -54 ms T        D/C/E/F  91  76  76  89  komut  956/1000  yon   +543 rota   +542 hata   +1  rota  9041 mm
     -42 ms T        D/C/E/F  92  76  80  87  komut  964/ 995  yon   +543 rota   +542 hata   +1  rota  9050 mm
     -32 ms T        D/C/E/F  92  78  79  85  komut  969/ 990  yon   +543 rota   +542 hata   +1  rota  9060 mm
     -22 ms T        D/C/E/F  93  76  80  88  komut  979/ 980  yon   +543 rota   +542 hata   +1  rota  9068 mm
     -10 ms T        D/C/E/F  92  77  79  83  komut  975/ 984  yon   +543 rota   +542 hata   +1  rota  9075 mm
      +0 ms T        D/C/E/F  92  78  80  87  komut  977/ 982  yon   +543 rota   +542 hata   +1  rota  9083 mm
     +10 ms T        D/C/E/F  90  78  78  85  komut  983/ 976  yon   +543 rota   +542 hata   +1  rota  9091 mm
     +20 ms T        D/C/E/F  90  78  78  87  komut  983/ 976  yon   +543 rota   +542 hata   +1  rota  9099 mm
     +30 ms T        D/C/E/F  92  79  80  86  komut  978/ 981  yon   +543 rota   +542 hata   +1  rota  9107 mm
     +42 ms T        D/C/E/F  91  81  80  88  komut  977/ 982  yon   +543 rota   +542 hata   +1  rota  9118 mm
     +55 ms T        D/C/E/F  92  83  82  86  komut  980/ 979  yon   +543 rota   +542 hata   +1  rota  9128 mm
     +65 ms T        D/C/E/F  89  82  80  86  komut  975/ 984  yon   +543 rota   +542 hata   +1  rota  9136 mm
     +78 ms T        D/C/E/F  92  83  80  86  komut  978/ 981  yon   +543 rota   +542 hata   +1  rota  9147 mm
     +91 ms T        D/C/E/F  95  85  82  86  komut  990/ 969  yon   +543 rota   +542 hata   +1  rota  9157 mm
    +103 ms T        D/C/E/F  96  85  83  86  komut  978/ 981  yon   +543 rota   +542 hata   +1  rota  9168 mm
    +115 ms T        D/C/E/F  93  86  83  87  komut  969/ 990  yon   +543 rota   +542 hata   +1  rota  9176 mm
    +125 ms T        D/C/E/F  93  88  83  87  komut  973/ 986  yon   +543 rota   +542 hata   +1  rota  9184 mm
    +137 ms T        D/C/E/F  94  87  85  85  komut  975/ 984  yon   +542 rota   +542 hata   +1  rota  9192 mm
    +148 ms T        D/C/E/F  95  88  82  86  komut  996/ 963  yon   +542 rota   +542 hata   +1  rota  9201 mm
    +159 ms T        D/C/E/F  92  87  78  84  komut 1000/ 941  yon   +542 rota   +542 hata   +1  rota  9211 mm
    +170 ms T        D/C/E/F  95  86  73  83  komut 1000/ 922  yon   +542 rota   +542 hata   +1  rota  9218 mm
    +180 ms T        D/C/E/F  93  86  61  72  komut 1000/ 823  yon   +542 rota   +542 hata   +0  rota  9226 mm
    +191 ms T        D/C/E/F  94  87  43  57  komut 1000/ 699  yon   +542 rota   +542 hata   +0  rota  9234 mm
    +205 ms T        D/C/E/F  93  88  24  57  komut 1000/ 566  yon   +542 rota   +542 hata   +0  rota  9246 mm
    +215 ms T        D/C/E/F  93  88   0  69  komut 1000/ 535  yon   +542 rota   +542 hata   +0  rota  9333 mm
    +226 ms T        D/C/E/F  91  89   0  84  komut 1000/ 625  yon   +542 rota   +542 hata   -0  rota  9474 mm
    +236 ms T        D/C/E/F  91  88  19  86  komut 1000/ 736  yon   +541 rota   +542 hata   -0  rota  9533 mm
    +247 ms SAG_BAS  D/C/E/F  90  86  50  27  komut 1000/-1000  yon   +541 rota   +541 hata   -0  rota  9543 mm
    +258 ms SAG      D/C/E/F  89  84  78   0  komut 1000/-1000  yon   +540 rota   +540 hata   +0  rota  9552 mm
    +270 ms SAG      D/C/E/F  92  85  87   0  komut 1000/-1000  yon   +539 rota   +539 hata   +1  rota  9558 mm
    +280 ms SAG      D/C/E/F  89  84  91  34  komut 1000/-1000  yon   +538 rota   +537 hata   +1  rota  9563 mm
    +290 ms SAG      D/C/E/F  88  84  91  68  komut 1000/   0  yon   +537 rota   +536 hata   +1  rota  9568 mm
    +302 ms SAG      D/C/E/F  92  82  93  84  komut 1000/   0  yon   +536 rota   +535 hata   +1  rota  9571 mm
    +312 ms SAG      D/C/E/F  90  85  91  89  komut 1000/   0  yon   +534 rota   +533 hata   +1  rota  9575 mm
    +322 ms SAG      D/C/E/F  93  83  90  84  komut 1000/   0  yon   +532 rota   +532 hata   +1  rota  9579 mm
    +332 ms SAG      D/C/E/F  89  82  90  90  komut 1000/   0  yon   +530 rota   +529 hata   +1  rota  9584 mm
    +342 ms SAG      D/C/E/F  94  83  85  88  komut 1000/   0  yon   +528 rota   +527 hata   +1  rota  9588 mm
    +352 ms SAG      D/C/E/F  89  80  87  81  komut 1000/   0  yon   +526 rota   +525 hata   +1  rota  9593 mm
    +362 ms SAG      D/C/E/F  89  78  87  94  komut 1000/   0  yon   +524 rota   +523 hata   +1  rota  9598 mm
    +372 ms SAG      D/C/E/F  94  81  83  85  komut 1000/   0  yon   +521 rota   +520 hata   +1  rota  9601 mm
    +382 ms SAG      D/C/E/F  87  81  86  92  komut 1000/   0  yon   +519 rota   +518 hata   +1  rota  9606 mm
    +393 ms SAG      D/C/E/F  91  81  81  81  komut 1000/   0  yon   +517 rota   +515 hata   +2  rota  9612 mm
    +404 ms SAG      D/C/E/F  85  81  82  94  komut 1000/   0  yon   +514 rota   +512 hata   +2  rota  9617 mm
    +415 ms SAG      D/C/E/F  95  83  85  85  komut 1000/   0  yon   +511 rota   +510 hata   +1  rota  9621 mm
    +425 ms SAG      D/C/E/F  87  81  80  83  komut 1000/   0  yon   +509 rota   +508 hata   +1  rota  9624 mm
    +435 ms SAG      D/C/E/F  89  81  82  94  komut 1000/   0  yon   +506 rota   +505 hata   +1  rota  9630 mm
    +445 ms SAG      D/C/E/F  95  81  82  82  komut 1000/   0  yon   +504 rota   +503 hata   +1  rota  9632 mm
    +455 ms SAG      D/C/E/F  86  80  82  92  komut 1000/   0  yon   +502 rota   +501 hata   +1  rota  9637 mm
    +466 ms SAG      D/C/E/F  93  82  79  86  komut 1000/   0  yon   +499 rota   +499 hata   +0  rota  9640 mm
    +476 ms SAG      D/C/E/F  87  81  81  87  komut 1000/   0  yon   +497 rota   +496 hata   +0  rota  9643 mm
    +486 ms SAG      D/C/E/F  90  83  80  89  komut 1000/   0  yon   +494 rota   +494 hata   -0  rota  9648 mm
    +496 ms SAG      D/C/E/F  91  83  82  78  komut 1000/   0  yon   +491 rota   +492 hata   -0  rota  9652 mm
    +506 ms SAG      D/C/E/F  88  85  82  62  komut 1000/   0  yon   +489 rota   +489 hata   -1  rota  9656 mm
    +517 ms SAG      D/C/E/F  91  85  81   0  komut 1000/   0  yon   +486 rota   +487 hata   -1  rota  9661 mm
    +527 ms SAG      D/C/E/F  89  85  83   0  komut 1000/   0  yon   +482 rota   +484 hata   -1  rota  9665 mm
    +538 ms SAG      D/C/E/F  89  87  83  17  komut 1000/   0  yon   +479 rota   +481 hata   -2  rota  9669 mm
    +548 ms SAG      D/C/E/F  88  86  85  63  komut 1000/   0  yon   +477 rota   +479 hata   -2  rota  9674 mm
    +558 ms SAG      D/C/E/F  89  86  82  84  komut 1000/   0  yon   +473 rota   +474 hata   -0  rota  9682 mm
    +568 ms SAG      D/C/E/F  87  87  81  90  komut 1000/   0  yon   +471 rota   +470 hata   +1  rota  9689 mm
    +572 ms SAG      D/C/E/F  87  87  50  90  komut 1000/   0  yon   +469 rota   +468 hata   +1  rota  9689 mm
    +583 ms SAG_BIT  D/C/E/F  88  89  10  86  komut  150/1000  yon   +466 rota   +466 hata   -0  rota  9696 mm
    +596 ms T        D/C/E/F  82  86   0  83  komut  150/1000  yon   +462 rota   +463 hata   -1  rota  9699 mm
    +608 ms T        D/C/E/F  83  84  43  84  komut  150/1000  yon   +459 rota   +461 hata   -2  rota  9706 mm
    +633 ms T        D/C/E/F  83  81  79  83  komut  150/1000  yon   +457 rota   +458 hata   -1  rota  9714 mm
    +644 ms T        D/C/E/F  88  43  88  84  komut  508/1000  yon   +454 rota   +453 hata   +1  rota  9730 mm
    +656 ms T        D/C/E/F  86  30  86  81  komut  665/1000  yon   +454 rota   +453 hata   +1  rota  9736 mm
    +666 ms T        D/C/E/F  92  30  86  83  komut  773/1000  yon   +455 rota   +452 hata   +3  rota  9750 mm
    +676 ms T        D/C/E/F  86  36  85  82  komut  854/1000  yon   +455 rota   +452 hata   +4  rota  9760 mm
    +689 ms T        D/C/E/F  93  49  87  79  komut  977/ 982  yon   +456 rota   +451 hata   +5  rota  9765 mm
    +700 ms T        D/C/E/F  87  64  86  82  komut 1000/ 931  yon   +457 rota   +452 hata   +5  rota  9769 mm
    +711 ms T        D/C/E/F  90  77  83  82  komut 1000/ 852  yon   +458 rota   +452 hata   +6  rota  9776 mm
    +722 ms T        D/C/E/F  85  81  73  81  komut 1000/ 818  yon   +459 rota   +452 hata   +7  rota  9783 mm
    +735 ms T        D/C/E/F  87  84  43  81  komut 1000/ 715  yon   +459 rota   +452 hata   +7  rota  9790 mm
    +746 ms T        D/C/E/F  89  86  32  86  komut 1000/ 688  yon   +459 rota   +452 hata   +8  rota  9796 mm
    +756 ms T        D/C/E/F  87  85  23  84  komut 1000/ 683  yon   +459 rota   +452 hata   +8  rota  9802 mm
    +766 ms T        D/C/E/F  89  83  18  87  komut 1000/ 700  yon   +459 rota   +452 hata   +8  rota  9809 mm
    +778 ms T        D/C/E/F  87  82  15  86  komut 1000/ 730  yon   +459 rota   +452 hata   +7  rota  9819 mm
    +790 ms T        D/C/E/F  89  85  16  88  komut 1000/ 735  yon   +459 rota   +452 hata   +7  rota  9827 mm
    +801 ms T        D/C/E/F  91  84  27  86  komut 1000/ 808  yon   +458 rota   +452 hata   +6  rota  9836 mm
    +813 ms T        D/C/E/F  81  81  38  88  komut 1000/ 910  yon   +457 rota   +452 hata   +6  rota  9844 mm
    +823 ms T        D/C/E/F  73  79  56  86  komut  938/1000  yon   +457 rota   +452 hata   +5  rota  9851 mm
```

### 2. TERS_DONUS + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (22.14 - 24.64 sn)
Yer: rota 12022 mm: onceki eleman 16 L90S (118 mm geride), sonraki 15 L90S (130 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -89 derece farkli
- geri girdigi yer: rota 12504 mm, eleman 15 L90S'den 276 mm sonra (robot arada 112 mm yol gitti)
- robot SAG dondu (-100 derece, 490 ms); burada beklenen eleman 15 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 94/81/85/21
- olaydan once cizgi: -137 ms robotun SAGINDA 16 mm, -126 ms robotun SAGINDA 16 mm, -21 ms robotun SAGINDA 37 mm, -11 ms robotun SAGINDA 46 mm
- olaydan onceki 9 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -115 ms T        D/C/E/F  90  90  92  89  komut  905/ 974  yon   +745 rota   +723 hata  +21  rota 11952 mm
    -104 ms T        D/C/E/F  95  90  91  80  komut  963/ 996  yon   +745 rota   +724 hata  +21  rota 11956 mm
     -92 ms T        D/C/E/F  87  88  93  89  komut  943/1000  yon   +745 rota   +724 hata  +21  rota 11962 mm
     -81 ms T        D/C/E/F  93  88  90  83  komut  852/1000  yon   +744 rota   +723 hata  +21  rota 11969 mm
     -68 ms T        D/C/E/F  92  86  92  87  komut  848/1000  yon   +743 rota   +723 hata  +20  rota 11975 mm
     -57 ms T        D/C/E/F  96  86  91  83  komut  924/1000  yon   +743 rota   +723 hata  +19  rota 11984 mm
     -46 ms T        D/C/E/F  95  84  91  87  komut  925/1000  yon   +743 rota   +723 hata  +19  rota 11992 mm
     -33 ms T        D/C/E/F  95  84  87  79  komut 1000/ 959  yon   +742 rota   +723 hata  +19  rota 11998 mm
     -21 ms T        D/C/E/F  97  82  87  73  komut 1000/ 904  yon   +742 rota   +723 hata  +19  rota 12006 mm
     -11 ms T        D/C/E/F  94  80  87  41  komut 1000/ 899  yon   +742 rota   +723 hata  +19  rota 12015 mm
      +0 ms SAG_BAS  D/C/E/F  94  81  85  21  komut 1000/-1000  yon   +742 rota   +723 hata  +19  rota 12022 mm
     +11 ms SAG      D/C/E/F  89  81  83   6  komut 1000/-1000  yon   +742 rota   +723 hata  +19  rota 12029 mm
     +37 ms SAG      D/C/E/F  86  76  81   0  komut 1000/-1000  yon   +742 rota   +723 hata  +19  rota 12036 mm
     +48 ms SAG      D/C/E/F  94  79  83   0  komut 1000/   0  yon   +741 rota   +723 hata  +18  rota 12051 mm
     +59 ms SAG      D/C/E/F  88  79  82   0  komut 1000/   0  yon   +740 rota   +723 hata  +17  rota 12054 mm
     +69 ms SAG      D/C/E/F  88  77  81   0  komut 1000/   0  yon   +739 rota   +723 hata  +16  rota 12059 mm
     +79 ms SAG      D/C/E/F  94  78  81   0  komut 1000/   0  yon   +738 rota   +723 hata  +15  rota 12062 mm
     +90 ms SAG      D/C/E/F  86  78  38  26  komut 1000/   0  yon   +737 rota   +723 hata  +14  rota 12067 mm
    +100 ms SAG      D/C/E/F  43  11   0  66  komut 1000/   0  yon   +736 rota   +723 hata  +12  rota 12071 mm
    +110 ms SAG      D/C/E/F   0   0   0  86  komut 1000/   0  yon   +734 rota   +723 hata  +11  rota 12075 mm
    +120 ms SAG      D/C/E/F  18  29  32  88  komut 1000/   0  yon   +733 rota   +723 hata   +9  rota 12079 mm
    +130 ms SAG      D/C/E/F  74  72  75  92  komut 1000/   0  yon   +731 rota   +723 hata   +7  rota 12084 mm
    +140 ms SAG      D/C/E/F  94  83  82  88  komut 1000/   0  yon   +729 rota   +723 hata   +6  rota 12088 mm
    +150 ms SAG      D/C/E/F  91  83  82  87  komut 1000/   0  yon   +727 rota   +723 hata   +4  rota 12091 mm
    +161 ms SAG      D/C/E/F  94  84  83  92  komut 1000/   0  yon   +725 rota   +723 hata   +2  rota 12095 mm
    +172 ms SAG      D/C/E/F  90  86  82  85  komut 1000/   0  yon   +723 rota   +723 hata   +0  rota 12099 mm
    +184 ms SAG      D/C/E/F  89  87  85  89  komut 1000/   0  yon   +720 rota   +723 hata   -3  rota 12106 mm
    +194 ms SAG      D/C/E/F  96  91  85  84  komut 1000/   0  yon   +718 rota   +723 hata   -5  rota 12110 mm
    +204 ms SAG      D/C/E/F  89  92  89  95  komut 1000/   0  yon   +716 rota   +723 hata   -8  rota 12115 mm
    +215 ms SAG      D/C/E/F  95  92  89  85  komut 1000/   0  yon   +713 rota   +722 hata   -9  rota 12117 mm
    +225 ms SAG      D/C/E/F  93  92  90  89  komut 1000/   0  yon   +711 rota   +722 hata  -12  rota 12122 mm
    +235 ms SAG      D/C/E/F  89  92  92  96  komut 1000/   0  yon   +709 rota   +723 hata  -14  rota 12127 mm
    +245 ms SAG      D/C/E/F  95  94  91  87  komut 1000/   0  yon   +706 rota   +722 hata  -16  rota 12130 mm
    +255 ms SAG      D/C/E/F  89  92  91  92  komut 1000/   0  yon   +704 rota   +722 hata  -18  rota 12135 mm
    +267 ms SAG      D/C/E/F  93  92  95  92  komut 1000/   0  yon   +701 rota   +722 hata  -20  rota 12139 mm
    +277 ms SAG      D/C/E/F  87  92  96  86  komut 1000/   0  yon   +698 rota   +723 hata  -25  rota 12146 mm
    +287 ms SAG      D/C/E/F  95  92  93  97  komut 1000/   0  yon   +696 rota   +723 hata  -27  rota 12149 mm
    +299 ms SAG      D/C/E/F  89  90  94  94  komut 1000/   0  yon   +693 rota   +722 hata  -29  rota 12155 mm
    +310 ms SAG      D/C/E/F  88  91  95  92  komut 1000/   0  yon   +690 rota   +719 hata  -28  rota 12168 mm
    +321 ms SAG      D/C/E/F  93  91  93  86  komut 1000/   0  yon   +688  (ROTADAN KOPUK)
    +332 ms SAG      D/C/E/F  92  90  97  97  komut 1000/   0  yon   +685  (ROTADAN KOPUK)
    +342 ms SAG      D/C/E/F  90  90  96  85  komut 1000/   0  yon   +683  (ROTADAN KOPUK)
    +352 ms SAG      D/C/E/F  87  89  93  87  komut 1000/   0  yon   +681  (ROTADAN KOPUK)
    +362 ms SAG      D/C/E/F  93  89  96  92  komut 1000/   0  yon   +678  (ROTADAN KOPUK)
    +373 ms SAG      D/C/E/F  86  86  94  84  komut 1000/   0  yon   +675  (ROTADAN KOPUK)
    +384 ms SAG      D/C/E/F  89  86  94  94  komut 1000/   0  yon   +672  (ROTADAN KOPUK)
    +395 ms SAG      D/C/E/F  88  83  93  90  komut 1000/   0  yon   +669  (ROTADAN KOPUK)
    +406 ms SAG      D/C/E/F  86  84  93  88  komut 1000/   0  yon   +666  (ROTADAN KOPUK)
    +416 ms SAG      D/C/E/F  89  82  91  88  komut 1000/   0  yon   +664  (ROTADAN KOPUK)
    +426 ms SAG      D/C/E/F  87  80  89  88  komut 1000/   0  yon   +661  (ROTADAN KOPUK)
    +437 ms SAG      D/C/E/F  87  80  89  87  komut 1000/   0  yon   +658  (ROTADAN KOPUK)
    +448 ms SAG      D/C/E/F  87  80  88  89  komut 1000/   0  yon   +654  (ROTADAN KOPUK)
    +458 ms SAG      D/C/E/F  86  79  87  88  komut 1000/   0  yon   +651  (ROTADAN KOPUK)
    +468 ms SAG      D/C/E/F  86  79  87  90  komut 1000/   0  yon   +649  (ROTADAN KOPUK)
    +478 ms SAG      D/C/E/F  88  79  85  89  komut 1000/   0  yon   +646  (ROTADAN KOPUK)
    +490 ms SAG_BIT  D/C/E/F  88  80  83  89  komut  520/ 520  yon   +642  (ROTADAN KOPUK)
    +500 ms T        D/C/E/F  88  79  83  89  komut  520/ 520  yon   +639  (ROTADAN KOPUK)
    +512 ms T        D/C/E/F  88  79  84  90  komut  520/ 520  yon   +635  (ROTADAN KOPUK)
    +522 ms T        D/C/E/F  89  80  84  89  komut  520/ 520  yon   +632  (ROTADAN KOPUK)
    +532 ms T        D/C/E/F  90  80  83  89  komut  520/ 520  yon   +630  (ROTADAN KOPUK)
    +543 ms T        D/C/E/F  91  80  84  88  komut  520/ 520  yon   +628  (ROTADAN KOPUK)
    +556 ms T        D/C/E/F  90  82  82  88  komut  520/ 520  yon   +625  (ROTADAN KOPUK)
    +566 ms T        D/C/E/F  94  82  83  88  komut  520/ 520  yon   +624  (ROTADAN KOPUK)
    +576 ms T        D/C/E/F  93  81  83  87  komut  520/ 520  yon   +623  (ROTADAN KOPUK)
    +587 ms T        D/C/E/F  94  83  83  86  komut  520/ 520  yon   +622  (ROTADAN KOPUK)
    +597 ms T        D/C/E/F  96  85  84  87  komut  520/ 520  yon   +622 rota   +637 hata  -15  rota 12480 mm
    +607 ms T        D/C/E/F  94  86  82  85  komut  520/ 520  yon   +621 rota   +635 hata  -14  rota 12476 mm
    +617 ms T        D/C/E/F  97  86  82  86  komut  520/ 520  yon   +621 rota   +634 hata  -13  rota 12473 mm
    +628 ms T        D/C/E/F  96  86  85  85  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12468 mm
    +638 ms T        D/C/E/F  95  87  84  87  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12464 mm
    +648 ms T        D/C/E/F  95  86  84  85  komut  520/ 520  yon   +621 rota   +632 hata  -11  rota 12461 mm
    +662 ms T        D/C/E/F  94  88  87  85  komut  520/ 520  yon   +621 rota   +632 hata  -11  rota 12456 mm
    +672 ms T        D/C/E/F  93  90  87  85  komut  520/ 520  yon   +621 rota   +632 hata  -11  rota 12453 mm
    +682 ms T        D/C/E/F  95  92  90  85  komut  520/ 520  yon   +621 rota   +632 hata  -11  rota 12449 mm
    +692 ms T        D/C/E/F  93  91  91  88  komut  520/ 520  yon   +621 rota   +632 hata  -11  rota 12445 mm
    +703 ms T        D/C/E/F  92  90  91  87  komut  520/ 520  yon   +621 rota   +632 hata  -11  rota 12440 mm
    +716 ms T        D/C/E/F  93  90  92  87  komut  520/ 520  yon   +621 rota   +633 hata  -11  rota 12435 mm
    +726 ms T        D/C/E/F  91  90  93  86  komut  520/ 520  yon   +621 rota   +633 hata  -11  rota 12432 mm
    +736 ms T        D/C/E/F  91  89  95  88  komut  520/ 520  yon   +621 rota   +633 hata  -11  rota 12428 mm
    +746 ms T        D/C/E/F  90  91  93  86  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12424 mm
    +756 ms T        D/C/E/F  91  91  95  88  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12421 mm
    +766 ms T        D/C/E/F  92  92  95  87  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12417 mm
    +779 ms T        D/C/E/F  92  91  95  87  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12412 mm
    +789 ms T        D/C/E/F  91  92  94  87  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12408 mm
    +799 ms T        D/C/E/F  91  92  94  87  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12405 mm
    +810 ms T        D/C/E/F  91  93  94  86  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12401 mm
    +820 ms T        D/C/E/F  93  93  94  86  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12397 mm
    +830 ms T        D/C/E/F  93  91  93  86  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12393 mm
    +842 ms T        D/C/E/F  94  92  93  87  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12388 mm
    +852 ms T        D/C/E/F  94  91  93  84  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12384 mm
    +862 ms T        D/C/E/F  95  92  91  86  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12380 mm
    +873 ms T        D/C/E/F  94  88  92  87  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12376 mm
    +891 ms T        D/C/E/F  92  86  89  86  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12375 mm
    +902 ms T        D/C/E/F  94  87  88  86  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12366 mm
    +912 ms T        D/C/E/F  94  85  87  88  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12361 mm
    +922 ms T        D/C/E/F  93  83  85  89  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12356 mm
    +932 ms T        D/C/E/F  95  83  85  88  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12352 mm
    +942 ms T        D/C/E/F  95  83  84  88  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12350 mm
    +952 ms T        D/C/E/F  95  84  83  88  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12345 mm
    +962 ms T        D/C/E/F  95  82  84  89  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12341 mm
    +972 ms T        D/C/E/F  94  81  84  88  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12337 mm
    +982 ms T        D/C/E/F  95  81  83  87  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12334 mm
    +992 ms T        D/C/E/F  92  81  82  87  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12329 mm
   +1005 ms T        D/C/E/F  93  80  83  86  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12325 mm
   +1015 ms T        D/C/E/F  91  79  82  86  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12321 mm
   +1026 ms T        D/C/E/F  91  78  81  86  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12316 mm
   +1036 ms T        D/C/E/F  89  78  83  86  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12312 mm
   +1049 ms T        D/C/E/F  91  80  82  86  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12306 mm
   +1059 ms T        D/C/E/F  90  81  80  87  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12303 mm
   +1069 ms T        D/C/E/F  88  82  82  86  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12299 mm
   +1079 ms T        D/C/E/F  90  81  81  86  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12295 mm
   +1089 ms T        D/C/E/F  89  83  83  86  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12290 mm
   +1099 ms T        D/C/E/F  89  85  82  87  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12288 mm
   +1109 ms T        D/C/E/F  89  86  83  85  komut  520/ 520  yon   +622 rota   +634 hata  -12  rota 12283 mm
   +1120 ms T        D/C/E/F  89  88  85  85  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12279 mm
   +1130 ms T        D/C/E/F  89  88  88  85  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12275 mm
   +1140 ms T        D/C/E/F  92  90  88  86  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12272 mm
   +1150 ms T        D/C/E/F  89  91  90  86  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12268 mm
   +1160 ms T        D/C/E/F  90  92  89  85  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12265 mm
   +1172 ms T        D/C/E/F  88  91  91  85  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12260 mm
   +1182 ms T        D/C/E/F  81  93  93  85  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12257 mm
   +1192 ms T        D/C/E/F  49  92  92  85  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12252 mm
   +1204 ms T        D/C/E/F  22  93  93  85  komut  520/ 520  yon   +621 rota   +634 hata  -12  rota 12247 mm
   +1214 ms T        D/C/E/F   1  92  92  85  komut  520/ 520  yon   +621 rota   +633 hata  -12  rota 12243 mm
   +1224 ms SAG_BAS  D/C/E/F   0  88  91  85  komut -380/ 380  yon   +621 rota   +633 hata  -12  rota 12240 mm
   +1235 ms SAG      D/C/E/F  14  66  91  83  komut -380/ 380  yon   +621 rota   +633 hata  -11  rota 12236 mm
   +1245 ms SAG_BIT  D/C/E/F  46  33  83  77  komut  554/1000  yon   +621 rota   +632 hata  -11  rota 12233 mm
   +1256 ms T        D/C/E/F  86   0  29  49  komut  881/ 898  yon   +621 rota   +631 hata   -9  rota 12230 mm
   +1260 ms SAG_BAS  D/C/E/F  86   0  29  24  komut 1000/-1000  yon   +622 rota   +630 hata   -8  rota 12228 mm
   +1271 ms SAG      D/C/E/F  87   4   4   2  komut 1000/-1000  yon   +622 rota   +629 hata   -7  rota 12225 mm
   +1281 ms SAG      D/C/E/F  88  23   0   0  komut 1000/-1000  yon   +623 rota   +627 hata   -4  rota 12222 mm
   +1291 ms SAG      D/C/E/F  90  47   4   9  komut 1000/-1000  yon   +623 rota   +623 hata   +1  rota 12218 mm
   +1302 ms SAG      D/C/E/F  92  69  25  36  komut 1000/   0  yon   +624 rota   +621 hata   +3  rota 12216 mm
   +1312 ms SAG      D/C/E/F  90  82  48  61  komut 1000/   0  yon   +623 rota   +621 hata   +2  rota 12216 mm
   +1323 ms SAG      D/C/E/F  95  87  89  75  komut 1000/   0  yon   +623 rota   +621 hata   +2  rota 12216 mm
   +1334 ms SAG      D/C/E/F  89  83  88  82  komut 1000/   0  yon   +622 rota   +621 hata   +1  rota 12216 mm
   +1344 ms SAG      D/C/E/F  92  82  91  90  komut 1000/   0  yon   +621 rota   +621 hata   -0  rota 12216 mm
   +1354 ms SAG      D/C/E/F  96  83  87  85  komut 1000/   0  yon   +620 rota   +621 hata   -1  rota 12216 mm
   +1364 ms SAG      D/C/E/F  86  79  87  83  komut 1000/   0  yon   +618 rota   +621 hata   -3  rota 12216 mm
   +1374 ms SAG      D/C/E/F  89  79  85  90  komut 1000/   0  yon   +616 rota   +621 hata   -5  rota 12216 mm
   +1384 ms SAG      D/C/E/F  87  79  86  80  komut 1000/   0  yon   +614 rota   +616 hata   -2  rota 12213 mm
   +1396 ms SAG      D/C/E/F  84  78  85  83  komut 1000/   0  yon   +611 rota   +610 hata   +2  rota 12208 mm
   +1406 ms SAG      D/C/E/F  90  77  81  87  komut 1000/   0  yon   +609 rota   +609 hata   -0  rota 12208 mm
   +1417 ms SAG      D/C/E/F  84  76  84  85  komut 1000/   0  yon   +607 rota   +608 hata   -1  rota 12207 mm
   +1429 ms SAG      D/C/E/F  86  74  82  79  komut 1000/   0  yon   +604 rota   +602 hata   +2  rota 12204 mm
   +1440 ms SAG      D/C/E/F  87  76  82  85  komut 1000/   0  yon   +601 rota   +596 hata   +5  rota 12200 mm
   +1450 ms SAG      D/C/E/F  87  77  80  68  komut 1000/   0  yon   +599 rota   +596 hata   +3  rota 12200 mm
   +1461 ms SAG      D/C/E/F  85  77  83  57  komut 1000/   0  yon   +597 rota   +596 hata   +0  rota 12200 mm
   +1472 ms SAG      D/C/E/F  91  78  80  16  komut 1000/   0  yon   +593 rota   +596 hata   -2  rota 12200 mm
   +1483 ms SAG      D/C/E/F  85  78  82   0  komut 1000/   0  yon   +591 rota   +594 hata   -3  rota 12199 mm
   +1493 ms SAG      D/C/E/F  88  79  82   0  komut 1000/   0  yon   +588 rota   +588 hata   -0  rota 12196 mm
   +1503 ms SAG      D/C/E/F  87  79  80   8  komut 1000/   0  yon   +585 rota   +582 hata   +3  rota 12192 mm
   +1514 ms SAG      D/C/E/F  88  82  80  31  komut 1000/   0  yon   +582 rota   +582 hata   +0  rota 12192 mm
   +1524 ms SAG      D/C/E/F  87  83  77  64  komut 1000/   0  yon   +579 rota   +582 hata   -2  rota 12192 mm
   +1535 ms SAG      D/C/E/F  88  85  68  85  komut 1000/   0  yon   +576 rota   +582 hata   -6  rota 12192 mm
   +1544 ms SAG      D/C/E/F  88  85  41  86  komut 1000/   0  yon   +574 rota   +579 hata   -5  rota 12191 mm
   +1554 ms SAG_BIT  D/C/E/F  89  86  15  85  komut  150/1000  yon   +571 rota   +570 hata   +1  rota 12185 mm
   +1564 ms T        D/C/E/F  89  85   0  85  komut  150/1000  yon   +568 rota   +568 hata   +0  rota 12184 mm
   +1574 ms T        D/C/E/F  87  85   0  86  komut  150/1000  yon   +565 rota   +567 hata   -2  rota 12184 mm
   +1584 ms T        D/C/E/F  88  87  15  85  komut  150/1000  yon   +563 rota   +564 hata   -1  rota 12181 mm
   +1594 ms T        D/C/E/F  88  86  42  85  komut  150/1000  yon   +561 rota   +558 hata   +2  rota 12177 mm
   +1604 ms T        D/C/E/F  93  87  63  83  komut  781/ 898  yon   +560 rota   +557 hata   +3  rota 12176 mm
   +1617 ms T        D/C/E/F  94  89  74  84  komut  857/ 922  yon   +559 rota   +557 hata   +2  rota 12176 mm
   +1629 ms T        D/C/E/F  95  86  79  79  komut  931/ 948  yon   +558 rota   +557 hata   +1  rota 12176 mm
   +1642 ms T        D/C/E/F  93  85  79  83  komut 1000/ 934  yon   +558 rota   +557 hata   +1  rota 12176 mm
   +1654 ms T        D/C/E/F  90  86  76  79  komut 1000/ 852  yon   +558 rota   +557 hata   +1  rota 12176 mm
   +1667 ms T        D/C/E/F  91  89  67  85  komut 1000/ 829  yon   +559 rota   +557 hata   +2  rota 12176 mm
   +1677 ms T        D/C/E/F  92  87  31  83  komut 1000/ 661  yon   +559 rota   +557 hata   +2  rota 12176 mm
   +1689 ms T        D/C/E/F  90  89  18  82  komut 1000/ 671  yon   +559 rota   +557 hata   +2  rota 12176 mm
   +1700 ms T        D/C/E/F  91  90   6  87  komut 1000/ 625  yon   +559 rota   +557 hata   +2  rota 12176 mm
   +1712 ms T        D/C/E/F  88  89   0  87  komut 1000/ 641  yon   +558 rota   +557 hata   +1  rota 12176 mm
   +1722 ms T        D/C/E/F  90  89   0  85  komut 1000/ 655  yon   +558 rota   +557 hata   +1  rota 12176 mm
   +1747 ms T        D/C/E/F  90  89   0  85  komut 1000/ 663  yon   +557 rota   +557 hata   +0  rota 12176 mm
   +1759 ms T        D/C/E/F  90  85   0  86  komut 1000/ 716  yon   +556 rota   +557 hata   -1  rota 12176 mm
   +1769 ms T        D/C/E/F  90  85   0  87  komut 1000/ 724  yon   +555 rota   +557 hata   -2  rota 12176 mm
   +1782 ms T        D/C/E/F  88  85   0  85  komut 1000/ 730  yon   +554 rota   +556 hata   -2  rota 12175 mm
   +1793 ms T        D/C/E/F  90  84   0  88  komut 1000/ 738  yon   +553 rota   +550 hata   +3  rota 12168 mm
   +1805 ms T        D/C/E/F  88  82   0  87  komut 1000/ 747  yon   +552 rota   +550 hata   +2  rota 12168 mm
   +1816 ms T        D/C/E/F  87  82   0  88  komut 1000/ 756  yon   +551 rota   +550 hata   +1  rota 12168 mm
   +1828 ms T        D/C/E/F  88  83   0  85  komut 1000/ 748  yon   +550 rota   +550 hata   -0  rota 12168 mm
   +1838 ms T        D/C/E/F  91  84   0  87  komut 1000/ 747  yon   +549 rota   +550 hata   -1  rota 12168 mm
   +1849 ms T        D/C/E/F  91  83   0  85  komut 1000/ 746  yon   +548 rota   +546 hata   +2  rota 12160 mm
   +1861 ms T        D/C/E/F  89  82  12  88  komut 1000/ 825  yon   +547 rota   +546 hata   +1  rota 12160 mm
   +1874 ms T        D/C/E/F  89  81  22  84  komut 1000/ 873  yon   +546 rota   +546 hata   -0  rota 12160 mm
   +1884 ms T        D/C/E/F  91  81  31  85  komut 1000/ 905  yon   +545 rota   +544 hata   +1  rota 12152 mm
   +1896 ms T        D/C/E/F  90  82  43  86  komut 1000/ 958  yon   +544 rota   +544 hata   -0  rota 12152 mm
   +1908 ms T        D/C/E/F  90  82  64  85  komut  943/1000  yon   +543 rota   +543 hata   +0  rota 12143 mm
   +1920 ms T        D/C/E/F  93  81  71  87  komut  934/1000  yon   +542 rota   +543 hata   -0  rota 12136 mm
   +1932 ms T        D/C/E/F  91  80  75  86  komut  908/1000  yon   +542 rota   +543 hata   -1  rota 12136 mm
   +1945 ms T        D/C/E/F  92  79  78  85  komut  926/1000  yon   +541 rota   +543 hata   -1  rota 12136 mm
   +1955 ms T        D/C/E/F  93  77  79  85  komut  968/ 991  yon   +541 rota   +543 hata   -2  rota 12136 mm
   +1967 ms T        D/C/E/F  92  74  78  84  komut  979/ 980  yon   +541 rota   +543 hata   -2  rota 12136 mm
   +1977 ms T        D/C/E/F  93  74  79  84  komut  975/ 984  yon   +541 rota   +543 hata   -2  rota 12136 mm
   +1987 ms T        D/C/E/F  93  73  79  85  komut  944/1000  yon   +541 rota   +543 hata   -2  rota 12136 mm
   +1997 ms T        D/C/E/F  92  75  80  86  komut 1000/ 959  yon   +541 rota   +543 hata   -2  rota 12136 mm
   +2007 ms T        D/C/E/F  91  74  78  86  komut  976/ 983  yon   +541 rota   +543 hata   -2  rota 12136 mm
   +2020 ms T        D/C/E/F  93  74  81  86  komut  959/1000  yon   +541 rota   +543 hata   -2  rota 12136 mm
   +2031 ms T        D/C/E/F  92  75  81  85  komut  943/1000  yon   +541 rota   +543 hata   -2  rota 12136 mm
   +2042 ms T        D/C/E/F  91  76  83  85  komut  960/ 999  yon   +541 rota   +543 hata   -2  rota 12127 mm
   +2053 ms T        D/C/E/F  92  76  84  85  komut  950/1000  yon   +541 rota   +543 hata   -2  rota 12119 mm
   +2064 ms T        D/C/E/F  92  77  84  85  komut  952/1000  yon   +541 rota   +543 hata   -2  rota 12109 mm
   +2074 ms T        D/C/E/F  92  76  85  85  komut  958/1000  yon   +541 rota   +543 hata   -2  rota 12102 mm
   +2087 ms T        D/C/E/F  92  76  83  86  komut  962/ 997  yon   +542 rota   +544 hata   -2  rota 12095 mm
   +2098 ms T        D/C/E/F  91  77  86  83  komut  961/ 998  yon   +542 rota   +544 hata   -2  rota 12082 mm
   +2109 ms T        D/C/E/F  92  80  86  85  komut  961/ 998  yon   +542 rota   +544 hata   -2  rota 12074 mm
   +2121 ms T        D/C/E/F  90  83  87  84  komut 1000/ 954  yon   +542 rota   +544 hata   -2  rota 12064 mm
   +2132 ms T        D/C/E/F  91  85  87  85  komut  997/ 962  yon   +542 rota   +544 hata   -2  rota 12057 mm
   +2145 ms T        D/C/E/F  91  85  88  85  komut  984/ 975  yon   +542 rota   +544 hata   -2  rota 12046 mm
   +2157 ms T        D/C/E/F  90  86  86  87  komut  979/ 980  yon   +542 rota   +544 hata   -2  rota 12036 mm
   +2168 ms T        D/C/E/F  91  87  85  86  komut  977/ 982  yon   +542 rota   +544 hata   -2  rota 12026 mm
   +2179 ms T        D/C/E/F  92  87  85  85  komut  976/ 983  yon   +542 rota   +544 hata   -2  rota 12018 mm
   +2192 ms T        D/C/E/F  91  87  87  86  komut  982/ 977  yon   +542 rota   +544 hata   -2  rota 12008 mm
   +2203 ms T        D/C/E/F  94  86  88  85  komut  979/ 980  yon   +542 rota   +544 hata   -2  rota 12001 mm
   +2216 ms T        D/C/E/F  93  87  86  85  komut  985/ 974  yon   +542 rota   +544 hata   -2  rota 11990 mm
   +2228 ms T        D/C/E/F  93  86  86  85  komut  996/ 963  yon   +542 rota   +544 hata   -2  rota 11979 mm
   +2240 ms T        D/C/E/F  93  86  85  86  komut  988/ 971  yon   +542 rota   +544 hata   -2  rota 11971 mm
   +2252 ms T        D/C/E/F  94  85  82  86  komut  990/ 969  yon   +542 rota   +544 hata   -2  rota 11961 mm
   +2265 ms T        D/C/E/F  93  84  80  86  komut  984/ 975  yon   +542 rota   +544 hata   -2  rota 11951 mm
   +2276 ms T        D/C/E/F  89  84  77  88  komut  996/ 963  yon   +542 rota   +544 hata   -2  rota 11941 mm
   +2288 ms T        D/C/E/F  91  81  73  85  komut 1000/ 957  yon   +542 rota   +544 hata   -2  rota 11931 mm
   +2300 ms T        D/C/E/F  90  80  71  84  komut 1000/ 959  yon   +542 rota   +544 hata   -2  rota 11923 mm
   +2312 ms T        D/C/E/F  92  80  62  84  komut 1000/ 916  yon   +542 rota   +543 hata   -1  rota 11913 mm
   +2325 ms T        D/C/E/F  87  76  53  81  komut 1000/ 900  yon   +542 rota   +541 hata   +1  rota 11904 mm
   +2335 ms T        D/C/E/F  86  75  50  80  komut 1000/ 894  yon   +541 rota   +541 hata   +1  rota 11904 mm
   +2347 ms T        D/C/E/F  82  67  44  69  komut 1000/ 875  yon   +541 rota   +541 hata   +0  rota 11904 mm
   +2359 ms T        D/C/E/F  70  57  23  53  komut 1000/ 817  yon   +541 rota   +541 hata   -0  rota 11904 mm
   +2369 ms T        D/C/E/F  53  50  12  40  komut 1000/ 831  yon   +540 rota   +541 hata   -0  rota 11904 mm
   +2378 ms SAG_BAS  D/C/E/F  53  41   4  33  komut 1000/-1000  yon   +540 rota   +541 hata   -1  rota 11904 mm
   +2383 ms SAG_BIT  D/C/E/F  46  35   4  33  komut  960/ 960  yon   +540 rota   +541 hata   -1  rota 11904 mm
   +2395 ms T        D/C/E/F  42  32   0  29  komut 1000/ 820  yon   +540 rota   +541 hata   -1  rota 11904 mm
   +2407 ms T        D/C/E/F  39  28   0  31  komut 1000/ 948  yon   +539 rota   +541 hata   -2  rota 11904 mm
   +2418 ms K        D/C/E/F  28  24   0  32  komut  960/ 960  yon   +538 rota   +541 hata   -3  rota 11904 mm
   +2428 ms K        D/C/E/F  21  19   0  33  komut  960/ 960  yon   +537 rota   +535 hata   +2  rota 11897 mm
   +2438 ms K        D/C/E/F  14  12   0  29  komut  960/ 960  yon   +536 rota   +535 hata   +1  rota 11896 mm
   +2448 ms K        D/C/E/F   8   7   0  24  komut  960/ 960  yon   +535 rota   +535 hata   -0  rota 11896 mm
   +2458 ms K        D/C/E/F   3   2   0  18  komut  960/ 960  yon   +533 rota   +535 hata   -1  rota 11896 mm
   +2470 ms K        D/C/E/F   0   0   0  12  komut  960/ 960  yon   +532 rota   +535 hata   -3  rota 11896 mm
   +2480 ms K        D/C/E/F   0   0   0   6  komut  960/ 960  yon   +530 rota   +527 hata   +3  rota 11890 mm
   +2490 ms K        D/C/E/F   0   0   0   0  komut  960/ 960  yon   +528 rota   +524 hata   +4  rota 11888 mm
   +2501 ms K        D/C/E/F   0   0   0   0  komut  960/ 960  yon   +527 rota   +525 hata   +2  rota 11888 mm
   +2511 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   +525 rota   +525 hata   +1  rota 11888 mm
```

## Kavsaklar
- eleman 27 X, 14.5 sn: K algisi yok, donus -, yon degisimi -5 -> duz gecti
- eleman 23 X, 17.1 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 17 X, 21.0 sn: K algisi VAR, donus -, yon degisimi -2 -> duz gecti
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  777 |  3.2 /  0.7 |  0.0 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  770 |  3.8 /  1.1 |  3.4 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  701 |  7.6 /  2.5 |  8.0 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  460 | 31.0 /  9.7 |  8.8 | 0 |  36% | 1
 1 L90S  -> 34 L90S  |  616 |  735 | 10.2 /  2.4 |  5.1 | 2 |  90% | 1
33 L45S  -> 32 R90S  |  324 |  627 | 12.5 /  2.6 |  5.3 | 1 |  90% | 1
32 R90S  -> 31 L90S  |  316 |  669 |  8.8 /  2.9 |  8.7 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  522 | 23.2 /  6.4 | 13.9 | 1 |  59% | 1
30 R90S  -> 29 L45S  |  324 |  716 | 11.9 /  4.0 |  5.2 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  687 | 10.3 /  3.8 |  4.7 | 0 |  79% | 1
24 L90C  -> 23 X     |  280 |  789 |  4.3 /  1.0 |  0.0 | 3 |  89% | 1
23 X     -> 22 R90C  |  452 |  756 |  1.1 /  0.3 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  781 |  1.9 /  0.3 |  0.0 | 1 |  91% | 1
19 L90S  -> 18 R90S  |  340 |  698 | 15.9 /  4.7 |  5.3 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  778 |  2.2 /  0.9 |  0.0 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.34 | SOL |  +79 |  346 | 10 L90C (-8) | kose | 15/39/81/78
  2.53 | SAG |  -77 |  336 | 9 R90C (-10) | kose | 92/91/58/16
  3.22 | SAG |  -73 |  315 | 8 R90C (-12) | kose | 87/78/54/29
  4.40 | SOL |  +71 |  310 | 7 L90C (-26) | kose | 14/80/91/86
  5.51 | SOL |  +83 |  367 | 5 L90C (-22) | kose | 14/24/86/87
  6.17 | SOL |  +53 |  259 | 4 L60S (-45) | kose | 15/29/82/85
  6.96 | SAG |  -49 |  243 | 3 R60S (-28) | kose | 86/65/28/26
  7.61 | SAG | -102 |  463 | 2 R90S (-4) | kose | 93/82/81/4
  8.21 | SOL |  +24 |  153 | 2 R90S (+172) | ters_kipirti | 21/90/94/89
  8.43 | SOL |  +50 |  265 | 1 L90S (-28) | kose | 32/46/21/83
  9.56 | SOL | +142 |  573 | 34 L90S (-146) | kose | 9/61/74/82
 10.43 | SAG |  -25 |  195 | 32 R90S (-72) | kose | 93/93/93/28
 10.63 | SAG |  -29 |  136 | 32 R90S (+20) | kose | 89/79/0/23
 10.90 | SAG |  -36 |  202 | 32 R90S (+44) | kose | 94/93/93/18
 11.43 | SOL |  +99 |  448 | 31 L90S (-43) | kose | 0/83/86/84
 12.06 | SAG | -102 |  465 | 30 R90S (-93) | kose | 94/80/82/24
 13.04 | SOL |  +34 |  182 | 29 L45S (-28) | kose | 30/36/79/90
 13.63 | SOL |  +96 |  427 | 28 L90S (-53) | kose | 8/79/86/88
 14.29 | SAG |   -0 |   28 | 28 L90S (+212) | ters_kipirti | 97/83/64/13
 14.85 | SOL |  +98 |  471 | 26 L90C (-49) | kose | 21/39/8/81
 15.64 | SOL |  +66 |  316 | 25 L90C (+40) | kose | 1/0/87/87
 16.23 | SOL |  +70 |  303 | 24 L90C (-15) | kose | 13/70/81/86
 16.94 | SOL |   +0 |    8 | 24 L90C (+256) | kose | 5/70/80/34
 17.42 | SAG |  -75 |  336 | 22 R90C (-9) | kose | 90/86/50/27
 18.05 | SOL |  +73 |  338 | 21 L90C (-14) | kose | 29/22/81/87
 18.62 | SOL |  +67 |  276 | 20 L90C (-22) | kose | 0/80/82/86
 19.60 | SOL |  +92 |  413 | - | duzeltme | 0/44/86/86
 20.44 | SAG |  -80 |  375 | 18 R90S (-36) | kose | 91/28/29/8
 21.01 | SOL |   +0 |    9 | 17 X (-97) | kavsakta | 28/68/84/83
 21.51 | SOL |  +99 |  446 | 16 L90S (-26) | kose | 3/72/87/87
 22.14 | SAG | -100 |  490 | 15 L90S (-130) | TERS | 94/81/85/21
 23.36 | SAG |   +0 |   21 | 15 L90S (+88) | ters_kipirti | 0/88/91/85
 23.40 | SAG |  -51 |  294 | 15 L90S (+76) | TERS | 86/0/29/24
 24.52 | SAG |   -0 |    5 | 16 L90S (+72) | ters_kipirti | 53/41/4/33

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 34 tetik, 14 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.34 | Sol | 15 | 39 | Keskin | S viraj sonu |
| 2 | 2.53 | Sağ | 16 | 58 | Yay | S viraj 2 |
| 3 | 3.22 | Sağ | 29 | 54 | Yay | S viraj 1 |
| 4 | 4.40 | Sol | 14 | 80 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.51 | Sol | 14 | 24 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.17 | Sol | 15 | 29 | Keskin | çapraz sonu |
| 7 | 6.96 | Sağ | 26 | 28 | Keskin | çapraz başlangıcı |
| 8 | 7.61 | Sağ | 4 | 81 | Yay | iç basamak |
| 9 | 8.21 | Sol | 21 | 90 | Yay | iç basamak |
| 10 | 8.43 | Sol | 32 | 46 | Keskin | üst kenar sonu köşesi |
| 11 | 9.56 | Sol | 9 | 61 | Yay | sol üst köşe (bitişten önce) |
| 12 | 10.43 | Sağ | 28 | 93 | Yay | zikzak 3. köşe |
| 13 | 10.63 | Sağ | 23 | 0 | Keskin | zikzak 3. köşe |
| 14 | 10.90 | Sağ | 18 | 93 | Yay | zikzak 3. köşe |
| 15 | 11.43 | Sol | 0 | 83 | Yay | zikzak 2. köşe |
| 16 | 12.06 | Sağ | 24 | 82 | Yay | zikzak 1. köşe |
| 17 | 13.04 | Sol | 30 | 36 | Keskin | zikzak girişi |
| 18 | 13.63 | Sol | 8 | 79 | Yay | sol kenar köşesi |
| 19 | 14.29 | Sağ | 13 | 64 | Yay | sol kenar köşesi |
| 20 | 14.85 | Sol | 21 | 39 | Keskin | yuvarlak kare 3. köşe |
| 21 | 15.64 | Sol | 1 | 0 | Keskin | yuvarlak kare 2. köşe |
| 22 | 16.23 | Sol | 13 | 70 | Yay | yuvarlak kare 1. köşe |
| 23 | 16.94 | Sol | 5 | 70 | Yay | yuvarlak kare 1. köşe |
| 24 | 17.42 | Sağ | 27 | 50 | Yay | yuvarlak kare girişi |
| 25 | 18.05 | Sol | 29 | 22 | Keskin | sol alt yuvarlak köşe 2 |
| 26 | 18.62 | Sol | 0 | 80 | Yay | sol alt yuvarlak köşe |
| 27 | 19.60 | Sol | 0 | 44 | Keskin | sol alt yuvarlak köşe ile alt basamak arası |
| 28 | 20.44 | Sağ | 8 | 29 | Keskin | kare çıkışı |
| 29 | 21.01 | Sol | 28 | 68 | Yay | sağ kare kavşağı (2. geçiş) |
| 30 | 21.51 | Sol | 3 | 72 | Yay | sağ kare 3. köşe |
| 31 | 22.14 | Sağ | 21 | 85 | Yay | sağ kare 2. köşe |
| 32 | 23.36 | Sağ | 85 | 91 | Yay | sağ kare 2. köşe |
| 33 | 23.40 | Sağ | 24 | 29 | Keskin | sağ kare 2. köşe |
| 34 | 24.52 | Sağ | 33 | 4 | Keskin | sağ kare 3. köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.11 | Sağ | 61 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.09 | 0.10 | Sol | 68 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.26 | 1.28 | Sol | 60 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.30 | 1.31 | Sağ | 47 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.30 | 1.31 | Sol | 47 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.33 | 1.34 | Sol | 15 | altı | S viraj sonu | 1.34 sn dönüş başladı (okuma 15), 79° / 346 ms |
| 1.36 | 1.37 | Sağ | 72 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.36 | 1.37 | Sol | 28 | altı | S viraj sonu | Yeni dönüş yok |
| 1.39 | 1.39 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.61 | 1.61 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.64 | 1.64 | Sol | 28 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.69 | 1.69 | Sol | 57 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.00 | 2.00 | Sol | 74 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.47 | 2.50 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.53 | 2.53 | Sağ | 16 | altı | S viraj 2 | 2.53 sn dönüş başladı (okuma 16), 77° / 336 ms |
| 2.55 | 2.56 | Sağ | 25 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.59 | 2.61 | Sol | 60 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.80 | 2.80 | Sağ | 43 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.82 | 2.83 | Sağ | 25 | altı | S viraj 1 | Yeni dönüş yok |
| 3.15 | 3.18 | Sağ | 56 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.21 | 3.22 | Sağ | 29 | altı | S viraj 1 | 3.22 sn dönüş başladı (okuma 29), 73° / 315 ms |
| 3.25 | 3.26 | Sağ | 35 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.45 | 3.47 | Sağ | 52 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.49 | 3.50 | Sağ | 27 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.39 | 4.40 | Sol | 14 | altı | kesikli bölümün alt köşesi | 4.40 sn dönüş başladı (okuma 14), 71° / 310 ms |
| 4.42 | 4.42 | Sol | 35 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.65 | 4.66 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.68 | 4.68 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.51 | 5.51 | Sol | 14 | altı | sağ üst yuvarlak köşe | 5.51 sn dönüş başladı (okuma 14), 83° / 367 ms |
| 5.54 | 5.54 | Sol | 38 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.82 | 5.82 | Sol | 57 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.84 | 5.84 | Sol | 24 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.17 | 6.17 | Sol | 15 | altı | çapraz sonu | 6.17 sn dönüş başladı (okuma 15), 53° / 259 ms, keskin köşe |
| 6.20 | 6.21 | Sol | 14 | altı | çapraz sonu | Yeni dönüş yok |
| 6.36 | 6.37 | Sol | 9 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.39 | 6.40 | Sol | 8 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.96 | 6.96 | Sağ | 26 | altı | çapraz başlangıcı | 6.96 sn dönüş başladı (okuma 26), 49° / 243 ms, keskin köşe |
| 7.01 | 7.03 | Sağ | 40 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.10 | 7.12 | Sağ | 27 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.16 | 7.16 | Sağ | 33 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.60 | 7.60 | Sağ | 56 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.63 | 7.63 | Sağ | 60 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.01 | 8.03 | Sağ | 12 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.17 | 8.22 | Sol | 9 | altı | iç basamak | 8.21 sn dönüş başladı (okuma 21), 24° / 153 ms, keskin köşe |
| 8.30 | 8.32 | Sol | 19 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.42 | 8.43 | Sol | 32 | altı | üst kenar sonu köşesi | 8.43 sn dönüş başladı (okuma 32), 50° / 265 ms, keskin köşe |
| 8.47 | 8.49 | Sol | 22 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.60 | 8.62 | Sol | 24 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.66 | 8.67 | Sol | 27 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.50 | 9.51 | Sol | 64 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.56 | 9.56 | Sol | 9 | altı | sol üst köşe (bitişten önce) | 9.56 sn dönüş başladı (okuma 9), 142° / 573 ms, keskin köşe |
| 9.59 | 9.59 | Sol | 50 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.05 | 10.05 | Sol | 52 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.09 | 10.09 | Sol | 37 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.38 | 10.45 | Sağ | 11 | altı | zikzak 3. köşe | 10.43 sn dönüş başladı (okuma 28), 25° / 195 ms, keskin köşe |
| 10.51 | 10.54 | Sağ | 16 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 10.61 | 10.66 | Sağ | 8 | altı | zikzak 3. köşe | 10.63 sn dönüş başladı (okuma 23), 29° / 136 ms, keskin köşe |
| 10.73 | 10.77 | Sağ | 26 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.89 | 10.90 | Sağ | 18 | altı | zikzak 3. köşe | 10.90 sn dönüş başladı (okuma 18), 36° / 202 ms, keskin köşe |
| 10.94 | 11.02 | Sağ | 8 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.05 | 11.06 | Sağ | 41 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.41 | 11.41 | Sol | 51 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.44 | 11.45 | Sol | 8 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.81 | 11.81 | Sol | 44 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.84 | 11.84 | Sol | 73 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 12.04 | 12.07 | Sağ | 8 | altı | zikzak 1. köşe | 12.06 sn dönüş başladı (okuma 24), 102° / 465 ms, keskin köşe |
| 12.20 | 12.22 | Sağ | 12 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 12.45 | 12.46 | Sağ | 36 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.49 | 12.49 | Sağ | 11 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.68 | 12.68 | Sağ | 74 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.73 | 12.73 | Sol | 64 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.91 | 12.97 | Sağ | 52 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.92 | 12.98 | Sol | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.03 | 13.05 | Sol | 12 | altı | zikzak girişi | 13.04 sn dönüş başladı (okuma 30), 34° / 182 ms, keskin köşe |
| 13.18 | 13.18 | Sol | 54 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.59 | 13.61 | Sol | 68 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.63 | 13.66 | Sol | 8 | altı | sol kenar köşesi | 13.63 sn dönüş başladı (okuma 8), 96° / 427 ms, keskin köşe |
| 13.99 | 14.00 | Sol | 17 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.02 | 14.02 | Sol | 39 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.28 | 14.29 | Sağ | 13 | altı | sol kenar köşesi | 14.29 sn dönüş başladı (okuma 13), 0° / 28 ms, keskin köşe |
| 14.32 | 14.32 | Sol | 50 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.32 | 14.33 | Sağ | 9 | altı | sol kenar köşesi sonrası | Kavşak |
| 14.34 | 14.35 | Sol | 11 | altı | sol kenar köşesi sonrası | Kavşak |
| 14.37 | 14.67 | Sağ | 10 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 14.81 | 14.84 | Sağ | 71 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.85 | 14.85 | Sol | 21 | altı | yuvarlak kare 3. köşe | 14.85 sn dönüş başladı (okuma 21), 98° / 471 ms |
| 14.87 | 14.87 | Sol | 59 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 15.09 | 15.13 | Sağ | 65 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.25 | 15.25 | Sol | 53 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.28 | 15.29 | Sol | 12 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.48 | 15.55 | Sağ | 39 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.63 | 15.63 | Sol | 50 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.65 | 15.65 | Sağ | 62 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.65 | 15.67 | Sol | 8 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.70 | 15.71 | Sol | 66 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.84 | 15.85 | Sol | 71 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.88 | 15.89 | Sol | 24 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.91 | 15.92 | Sol | 18 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.02 | 16.09 | Sağ | 60 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.11 | 16.11 | Sağ | 73 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.17 | 16.19 | Sol | 65 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.22 | 16.23 | Sol | 13 | altı | yuvarlak kare 1. köşe | 16.23 sn dönüş başladı (okuma 13), 70° / 303 ms |
| 16.25 | 16.26 | Sol | 12 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.31 | 16.32 | Sağ | 67 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.45 | 16.46 | Sol | 31 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.49 | 16.50 | Sol | 13 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.94 | 16.96 | Sağ | 33 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.94 | 16.96 | Sol | 8 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 17.35 | 17.38 | Sağ | 57 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 17.42 | 17.42 | Sağ | 27 | altı | yuvarlak kare girişi | 17.42 sn dönüş başladı (okuma 27), 75° / 336 ms |
| 17.45 | 17.46 | Sağ | 34 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.68 | 17.68 | Sağ | 62 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.71 | 17.72 | Sağ | 17 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.99 | 17.99 | Sol | 73 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.05 | 18.05 | Sol | 29 | altı | sol alt yuvarlak köşe 2 | 18.05 sn dönüş başladı (okuma 29), 73° / 338 ms |
| 18.07 | 18.08 | Sol | 13 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.32 | 18.32 | Sol | 63 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.35 | 18.35 | Sol | 52 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.61 | 18.61 | Sol | 35 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.64 | 18.66 | Sol | 13 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.82 | 18.83 | Sol | 33 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.87 | 18.89 | Sol | 26 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.59 | 19.59 | Sol | 41 | üstü veya eşit | sol alt yuvarlak köşe ile alt basamak arası | Yeni dönüş yok |
| 19.61 | 19.62 | Sol | 8 | altı | sol alt yuvarlak köşe ile alt basamak arası | Yeni dönüş yok |
| 19.94 | 19.94 | Sol | 30 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.96 | 19.97 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.44 | 20.44 | Sağ | 8 | altı | kare çıkışı | 20.44 sn dönüş başladı (okuma 8), 80° / 375 ms, keskin köşe |
| 20.46 | 20.46 | Sağ | 48 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.74 | 20.75 | Sağ | 19 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.77 | 20.78 | Sağ | 22 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.01 | 21.04 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) | 21.01 sn dönüş başladı (okuma 28), 0° / 9 ms |
| 21.02 | 21.02 | Sağ | 42 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.05 | 21.05 | Sağ | 60 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.08 | 21.12 | Sağ | 53 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.50 | 21.50 | Sol | 59 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 21.52 | 21.53 | Sol | 8 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 21.88 | 21.88 | Sol | 62 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.90 | 21.90 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 22.12 | 22.14 | Sağ | 21 | altı | sağ kare 2. köşe | 22.14 sn dönüş başladı (okuma 21), 100° / 490 ms, keskin köşe |
| 22.23 | 22.24 | Sağ | 26 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 22.24 | 22.24 | Sol | 43 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.26 | 22.27 | Sol | 18 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 23.33 | 23.34 | Sol | 22 | altı | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 23.38 | 23.39 | Sol | 14 | altı | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 23.40 | 23.40 | Sağ | 24 | altı | sağ kare 2. köşe | 23.40 sn dönüş başladı (okuma 24), 51° / 294 ms, keskin köşe |
| 23.43 | 23.45 | Sağ | 9 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 23.59 | 23.61 | Sağ | 16 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 23.64 | 23.66 | Sağ | 8 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.49 | 24.61 | Sağ | 12 | altı | sağ kare 3. köşe | 24.52 sn dönüş başladı (okuma 33), 0° / 5 ms, keskin köşe |
| 24.50 | 24.59 | Sol | 8 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.6, 8 R90C 3.2, 7 L90C 4.4, 6 GAP 5.0, 5 L90C 5.6, 4 L60S 6.3, 3 R60S 7.0, 2 R90S 7.7, 1 L90S 8.5, 34 L90S 9.7, 33 L45S 10.0, 32 R90S 10.6, 31 L90S 11.5, 30 R90S 12.3, 29 L45S 13.1, 28 L90S 13.7, 27 X 14.6, 26 L90C 14.9, 25 L90C 15.3, 24 L90C 16.3, 23 X 17.2, 22 R90C 17.4, 21 L90C 18.1, 20 L90C 18.7, 19 L90S 19.7, 18 R90S 20.5, 17 X 21.2, 16 L90S 21.5, 15 L90S 22.4, 14 L90S 22.7

Gorseller:
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-sarjli-kosu3_kart.png
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-sarjli-kosu3_donusler.png
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-sarjli-kosu3_genel.png
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-sarjli-kosu3_yon.png
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-sarjli-kosu3_olay1.png
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-sarjli-kosu3_olay2.png
