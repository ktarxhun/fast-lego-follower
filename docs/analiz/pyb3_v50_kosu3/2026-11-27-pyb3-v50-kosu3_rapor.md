# Kosu analizi: 2026-11-27-pyb3-v50-kosu3

Kaynak: YOGUN bellek kaydi (2597 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 29.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 4.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +3 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 11176 / 14096 mm ilerledi).
Son durum: DUR. Donus 32 (kose 26, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 4, TERS 1), donuslerde toplam 9.0 sn. Ani teker komut degisimi 70 (2.4/sn).

## Kritik olaylar

### 1. TERS_DONUS + ROTADAN_KOPMA  (27.61 - 29.04 sn)
Yer: rota 11135 mm: onceki eleman 19 L90S (207 mm geride), sonraki 18 R90S (133 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +106 derece farkli
- robot SOL dondu (+138 derece, 711 ms); burada beklenen eleman 18 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 17/92/100/100
- olaydan once cizgi: -61 ms robotun SOLUNDA 12 mm, -51 ms robotun SOLUNDA 12 mm, -40 ms robotun SOLUNDA 12 mm, -15 ms robotun SOLUNDA 36 mm, -5 ms robotun SOLUNDA 36 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -102 ms SAG_BIT  D/C/E/F  99  98   1  99  komut  123/ 548  yon   +724 rota   +724 hata   -0  rota 11097 mm
     -92 ms T        D/C/E/F  99  98   7  99  komut  123/ 548  yon   +721 rota   +724 hata   -3  rota 11100 mm
     -81 ms T        D/C/E/F  99  99  77  99  komut  123/ 548  yon   +719 rota   +724 hata   -6  rota 11103 mm
     -71 ms T        D/C/E/F 100  99  99  99  komut  123/ 548  yon   +716 rota   +724 hata   -9  rota 11107 mm
     -61 ms T        D/C/E/F 100  61  99 100  komut  117/ 828  yon   +714 rota   +724 hata  -11  rota 11110 mm
     -51 ms T        D/C/E/F 100   4  99 100  komut  147/ 867  yon   +711 rota   +724 hata  -13  rota 11114 mm
     -40 ms T        D/C/E/F 100  44  99 100  komut  177/ 897  yon   +709 rota   +724 hata  -15  rota 11118 mm
     -26 ms T        D/C/E/F 100  99  99  99  komut  408/ 723  yon   +707 rota   +724 hata  -17  rota 11123 mm
     -15 ms T        D/C/E/F  71 100  99  99  komut  466/ 666  yon   +706 rota   +724 hata  -19  rota 11129 mm
      -5 ms T        D/C/E/F  41 100 100 100  komut  442/ 690  yon   +705 rota   +724 hata  -19  rota 11132 mm
      +0 ms SOL_BAS  D/C/E/F  17  92 100 100  komut   53/ 513  yon   +705 rota   +724 hata  -20  rota 11135 mm
     +10 ms SOL      D/C/E/F   8  44 100 100  komut    0/ 513  yon   +705 rota   +724 hata  -20  rota 11140 mm
     +21 ms SOL      D/C/E/F   7  10 100 100  komut    0/ 513  yon   +705 rota   +724 hata  -20  rota 11146 mm
     +31 ms SOL      D/C/E/F  25   3 100 100  komut    0/ 513  yon   +705 rota   +724 hata  -19  rota 11148 mm
     +41 ms SOL      D/C/E/F  58   2  95 100  komut    0/ 513  yon   +706 rota   +725 hata  -19  rota 11152 mm
     +53 ms SOL      D/C/E/F  99   3  46 100  komut    0/ 513  yon   +707 rota   +725 hata  -18  rota 11154 mm
     +64 ms SOL      D/C/E/F  99  13   8 100  komut    0/ 513  yon   +707 rota   +724 hata  -17  rota 11157 mm
     +74 ms SOL      D/C/E/F  98  52   1  30  komut    0/ 513  yon   +708 rota   +724 hata  -16  rota 11159 mm
     +86 ms SOL      D/C/E/F  98  96   5   2  komut    0/ 513  yon   +710 rota   +724 hata  -14  rota 11161 mm
     +96 ms SOL      D/C/E/F  98  96  43   0  komut    0/ 513  yon   +711 rota   +724 hata  -13  rota 11163 mm
    +106 ms SOL      D/C/E/F  97  95  96   8  komut    0/ 513  yon   +713 rota   +724 hata  -11  rota 11165 mm
    +117 ms SOL      D/C/E/F  97  94  97  59  komut    0/ 513  yon   +715 rota   +724 hata   -9  rota 11167 mm
    +127 ms SOL      D/C/E/F  97  95  97 100  komut    0/ 513  yon   +718 rota   +725 hata   -7  rota 11169 mm
    +137 ms SOL      D/C/E/F  96  95  97  99  komut    0/ 513  yon   +720 rota   +723 hata   -3  rota 11172 mm
    +149 ms SOL      D/C/E/F  97  96  98 100  komut    0/ 513  yon   +723 rota   +724 hata   -1  rota 11174 mm
    +160 ms SOL      D/C/E/F  97  96  98 100  komut    0/ 513  yon   +726 rota   +725 hata   +1  rota 11176 mm
    +170 ms SOL      D/C/E/F  97  97  99 100  komut    0/ 513  yon   +728 rota   +725 hata   +3  rota 11178 mm
    +180 ms SOL      D/C/E/F  97  97  99 100  komut    0/ 513  yon   +731 rota   +725 hata   +6  rota 11180 mm
    +190 ms SOL      D/C/E/F  97  97  99 100  komut    0/ 513  yon   +733 rota   +725 hata   +8  rota 11182 mm
    +215 ms SOL      D/C/E/F  96  98  99 100  komut    0/ 513  yon   +736 rota   +724 hata  +12  rota 11185 mm
    +227 ms SOL      D/C/E/F  97  98  99  99  komut    0/ 513  yon   +742 rota   +724 hata  +19  rota 11190 mm
    +237 ms SOL      D/C/E/F  97  98  99  99  komut    0/ 513  yon   +745 rota   +725 hata  +20  rota 11191 mm
    +248 ms SOL      D/C/E/F  98  98  99  99  komut    0/ 513  yon   +748 rota   +725 hata  +23  rota 11193 mm
    +259 ms SOL      D/C/E/F  98  98  98  99  komut    0/ 513  yon   +750 rota   +726 hata  +24  rota 11194 mm
    +269 ms SOL      D/C/E/F  99  97  98  99  komut    0/ 513  yon   +753 rota   +724 hata  +29  rota 11197 mm
    +279 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 513  yon   +755 rota   +725 hata  +30  rota 11198 mm
    +290 ms SOL      D/C/E/F  99  97  96  99  komut    0/ 513  yon   +758 rota   +725 hata  +33  rota 11200 mm
    +301 ms SOL      D/C/E/F  99  97  96  99  komut    0/ 513  yon   +761 rota   +727 hata  +33  rota 11200 mm
    +311 ms SOL      D/C/E/F  99  97  96  99  komut    0/ 513  yon   +763 rota   +730 hata  +33  rota 11200 mm
    +322 ms SOL      D/C/E/F  99  97  95  99  komut    0/ 513  yon   +765  (ROTADAN KOPUK)
    +332 ms SOL      D/C/E/F 100  97  95  99  komut    0/ 513  yon   +767  (ROTADAN KOPUK)
    +342 ms SOL      D/C/E/F 100  98  95  99  komut    0/ 513  yon   +769  (ROTADAN KOPUK)
    +353 ms SOL      D/C/E/F 100  98  95  99  komut    0/ 513  yon   +771  (ROTADAN KOPUK)
    +364 ms SOL      D/C/E/F 100  98  96  99  komut    0/ 513  yon   +773  (ROTADAN KOPUK)
    +374 ms SOL      D/C/E/F 100  99  96  99  komut    0/ 513  yon   +775  (ROTADAN KOPUK)
    +384 ms SOL      D/C/E/F 100  99  97  99  komut    0/ 513  yon   +777  (ROTADAN KOPUK)
    +395 ms SOL      D/C/E/F 100  98  97  99  komut    0/ 513  yon   +778  (ROTADAN KOPUK)
    +405 ms SOL      D/C/E/F 100  98  97  99  komut    0/ 513  yon   +780  (ROTADAN KOPUK)
    +416 ms SOL      D/C/E/F  99  98  97  98  komut    0/ 513  yon   +782  (ROTADAN KOPUK)
    +427 ms SOL      D/C/E/F  99  97  97  98  komut    0/ 513  yon   +784  (ROTADAN KOPUK)
    +437 ms SOL      D/C/E/F  99  97  97  98  komut    0/ 513  yon   +786  (ROTADAN KOPUK)
    +447 ms SOL      D/C/E/F  98  96  97  98  komut    0/ 513  yon   +788  (ROTADAN KOPUK)
    +457 ms SOL      D/C/E/F  98  95  97  98  komut    0/ 513  yon   +790  (ROTADAN KOPUK)
    +467 ms SOL      D/C/E/F  98  95  97  98  komut    0/ 513  yon   +792  (ROTADAN KOPUK)
    +478 ms SOL      D/C/E/F  97  94  96  98  komut    0/ 513  yon   +794  (ROTADAN KOPUK)
    +489 ms SOL      D/C/E/F  97  94  96  98  komut    0/ 513  yon   +796  (ROTADAN KOPUK)
    +499 ms SOL      D/C/E/F  97  94  94  98  komut    0/ 513  yon   +798  (ROTADAN KOPUK)
    +509 ms SOL      D/C/E/F  97  94  94  98  komut    0/ 513  yon   +800  (ROTADAN KOPUK)
    +521 ms SOL      D/C/E/F  97  94  94  98  komut    0/ 513  yon   +802  (ROTADAN KOPUK)
    +531 ms SOL      D/C/E/F  97  94  94  97  komut    0/ 513  yon   +804  (ROTADAN KOPUK)
    +543 ms SOL      D/C/E/F  97  94  94  97  komut    0/ 513  yon   +807  (ROTADAN KOPUK)
    +553 ms SOL      D/C/E/F  97  95  94  97  komut    0/ 513  yon   +809  (ROTADAN KOPUK)
    +563 ms SOL      D/C/E/F  97  96  94  97  komut    0/ 513  yon   +811  (ROTADAN KOPUK)
    +574 ms SOL      D/C/E/F  97  97  95  97  komut    0/ 513  yon   +813  (ROTADAN KOPUK)
    +584 ms SOL      D/C/E/F  97  98  95  97  komut    0/ 513  yon   +815  (ROTADAN KOPUK)
    +594 ms SOL      D/C/E/F  97  98  96  97  komut    0/ 513  yon   +817  (ROTADAN KOPUK)
    +604 ms SOL      D/C/E/F  97  98  97  97  komut    0/ 513  yon   +820  (ROTADAN KOPUK)
    +616 ms SOL      D/C/E/F  98  99  97  97  komut    0/ 513  yon   +822  (ROTADAN KOPUK)
    +626 ms SOL      D/C/E/F  98  99  97  97  komut    0/ 513  yon   +824  (ROTADAN KOPUK)
    +637 ms SOL      D/C/E/F  98  99  97  97  komut    0/ 513  yon   +827  (ROTADAN KOPUK)
    +647 ms SOL      D/C/E/F  99  99  97  97  komut    0/ 513  yon   +829  (ROTADAN KOPUK)
    +659 ms SOL      D/C/E/F  99  99  97  97  komut    0/ 513  yon   +831  (ROTADAN KOPUK)
    +670 ms SOL      D/C/E/F  99  99  97  97  komut    0/ 513  yon   +834  (ROTADAN KOPUK)
    +680 ms SOL      D/C/E/F 100  98  97  97  komut    0/ 513  yon   +836  (ROTADAN KOPUK)
    +690 ms SOL      D/C/E/F 100  98  96  97  komut    0/ 513  yon   +838  (ROTADAN KOPUK)
    +700 ms SOL      D/C/E/F 100  98  95  97  komut    0/ 513  yon   +840  (ROTADAN KOPUK)
    +711 ms SOL_BIT  D/C/E/F 100  97  95  97  komut  424/ 424  yon   +843  (ROTADAN KOPUK)
    +721 ms T        D/C/E/F 100  97  94  97  komut  424/ 424  yon   +845  (ROTADAN KOPUK)
    +731 ms T        D/C/E/F 100  97  94  97  komut  424/ 424  yon   +847  (ROTADAN KOPUK)
    +741 ms T        D/C/E/F 100  97  94  97  komut  424/ 424  yon   +849  (ROTADAN KOPUK)
    +751 ms T        D/C/E/F 100  97  94  97  komut  424/ 424  yon   +851  (ROTADAN KOPUK)
    +764 ms T        D/C/E/F 100  97  94  97  komut  424/ 424  yon   +854  (ROTADAN KOPUK)
    +774 ms T        D/C/E/F 100  97  95  97  komut  424/ 424  yon   +856  (ROTADAN KOPUK)
    +784 ms T        D/C/E/F 100  97  95  97  komut  424/ 424  yon   +857  (ROTADAN KOPUK)
    +794 ms T        D/C/E/F  99  97  96  97  komut  424/ 424  yon   +858  (ROTADAN KOPUK)
    +804 ms T        D/C/E/F  99  97  96  97  komut  424/ 424  yon   +859  (ROTADAN KOPUK)
    +814 ms T        D/C/E/F  98  97  97  97  komut  424/ 424  yon   +860  (ROTADAN KOPUK)
    +824 ms T        D/C/E/F  98  96  97  97  komut  424/ 424  yon   +860  (ROTADAN KOPUK)
    +834 ms T        D/C/E/F  98  96  97  96  komut  424/ 424  yon   +861  (ROTADAN KOPUK)
    +844 ms T        D/C/E/F  97  96  97  96  komut  424/ 424  yon   +861  (ROTADAN KOPUK)
    +854 ms T        D/C/E/F  97  96  97  97  komut  424/ 424  yon   +862  (ROTADAN KOPUK)
    +864 ms T        D/C/E/F  97  96  97  96  komut  424/ 424  yon   +862  (ROTADAN KOPUK)
    +874 ms T        D/C/E/F  96  95  98  97  komut  424/ 424  yon   +863  (ROTADAN KOPUK)
    +884 ms T        D/C/E/F  96  95  98  97  komut  424/ 424  yon   +863  (ROTADAN KOPUK)
    +894 ms T        D/C/E/F  96  95  97  97  komut  424/ 424  yon   +863  (ROTADAN KOPUK)
    +904 ms T        D/C/E/F  96  94  97  97  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
    +915 ms T        D/C/E/F  96  94  97  97  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
    +926 ms T        D/C/E/F  97  94  96  97  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
    +936 ms T        D/C/E/F  97  94  96  97  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
    +946 ms T        D/C/E/F  97  94  96  97  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
    +956 ms T        D/C/E/F  97  95  96  98  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
    +967 ms T        D/C/E/F  97  95  96  98  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
    +977 ms T        D/C/E/F  97  96  96  98  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
    +990 ms T        D/C/E/F  97  98  97  98  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1000 ms T        D/C/E/F  98  98  97  98  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1010 ms T        D/C/E/F  98  99  98  98  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1020 ms T        D/C/E/F  99  99  99  98  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1030 ms T        D/C/E/F  99  99  99  98  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1040 ms T        D/C/E/F  99 100  99  98  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1051 ms T        D/C/E/F 100 100  99  98  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1064 ms T        D/C/E/F 100 100 100  98  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1074 ms T        D/C/E/F 100 100 100  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1085 ms T        D/C/E/F 100  99 100  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1095 ms T        D/C/E/F 100  99 100  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1105 ms T        D/C/E/F 100  98  99  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1115 ms T        D/C/E/F 100  98  99  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1126 ms T        D/C/E/F 100  98  98  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1136 ms T        D/C/E/F 100  97  98  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1146 ms T        D/C/E/F 100  96  97  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1156 ms T        D/C/E/F 100  96  97  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1178 ms T        D/C/E/F  99  95  97  99  komut  424/ 424  yon   +865  (ROTADAN KOPUK)
   +1189 ms T        D/C/E/F  99  95  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1199 ms T        D/C/E/F  98  96  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1209 ms T        D/C/E/F  98  96  98  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1219 ms T        D/C/E/F  98  96  98  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1229 ms T        D/C/E/F  97  96  99  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1240 ms T        D/C/E/F  97  96  99  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1250 ms T        D/C/E/F  97  96  99 100  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1260 ms T        D/C/E/F  96  96  99 100  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1270 ms T        D/C/E/F  96  96  99 100  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1281 ms T        D/C/E/F  96  96  99 100  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1291 ms T        D/C/E/F  96  96  99 100  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1304 ms T        D/C/E/F  96  96  99 100  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1314 ms T        D/C/E/F  96  95  99  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1325 ms T        D/C/E/F  96  95  98  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1335 ms T        D/C/E/F  96  95  98  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1345 ms T        D/C/E/F  96  95  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1356 ms T        D/C/E/F  97  95  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1366 ms T        D/C/E/F  97  96  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1376 ms T        D/C/E/F  98  96  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1386 ms T        D/C/E/F  98  97  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1396 ms T        D/C/E/F  98  98  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1406 ms T        D/C/E/F  99  98  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1416 ms T        D/C/E/F  99  99  97  99  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1426 ms T        D/C/E/F 100  99  98 100  komut  424/ 424  yon   +864  (ROTADAN KOPUK)
   +1431 ms DUR      D/C/E/F 100  99  98 100  komut    0/   0  yon   +864  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X, 18.8 sn: K algisi yok, donus -, yon degisimi +19 -> duz gecti
- eleman 23 X, 22.1 sn: K algisi VAR, donus -, yon degisimi +7 -> duz gecti
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  559 | 19.0 /  5.8 | 10.1 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  556 | 22.3 /  6.2 |  7.7 | 4 |  98% | 0
 4 L60S  ->  3 R60S  |  396 |  540 | 18.2 /  5.8 | 11.2 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  529 | 17.4 /  6.5 |  7.3 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  569 |  6.1 /  1.6 |  2.2 | 3 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  517 | 14.1 /  4.9 |  5.1 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  561 |  2.0 /  0.7 |  0.0 | 1 |  93% | 1
31 L90S  -> 30 R90S  |  316 |  532 | 15.3 /  5.5 | 13.4 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  542 | 13.6 /  4.5 | 10.0 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  539 | 17.1 /  5.8 |  9.4 | 2 |  91% | 1
24 L90C  -> 23 X     |  280 |  580 |  8.3 /  2.6 | 14.2 | 4 |  91% | 0
23 X     -> 22 R90C  |  452 |  563 | 15.9 /  5.7 | 10.5 | 2 |  97% | 1
20 L90C  -> 19 L90S  |  540 |  364 | 41.0 / 14.3 |  7.7 | 3 |  51% | 3
19 L90S  -> 18 R90S  |  340 |  313 | 58.4 / 16.3 |  9.4 | 2 |  30% | 2

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.78 | SOL |  +62 |  318 | 10 L90C (-15) | kose | 17/99/100/100
  3.38 | SAG |  -62 |  290 | 9 R90C (-6) | kose | 99/97/98/5
  4.21 | SAG |  -64 |  304 | 8 R90C (+3) | kose | 97/94/97/3
  5.83 | SOL |  +56 |  295 | 7 L90C (+24) | kose | 10/98/96/98
  7.21 | SOL |  +53 |  290 | 5 L90C (-51) | kose | 30/99/96/97
  7.80 | SOL |  +22 |  186 | 5 L90C (+128) | kose | 18/97/97/99
  8.32 | SOL |  +36 |  220 | 4 L60S (-17) | kose | 27/15/97/98
  9.31 | SAG |  -43 |  248 | 3 R60S (-29) | kose | 96/99/73/0
 10.21 | SAG |  -76 |  350 | 2 R90S (-22) | kose | 99/98/3/18
 11.09 | SOL |  +66 |  282 | 1 L90S (-25) | kose | 0/1/97/97
 12.56 | SOL | +123 |  639 | 34 L90S (-37) | kose | 10/44/99/98
 13.90 | SAG |  -72 |  295 | 32 R90S (-12) | kose | 100/98/0/10
 14.82 | SOL |  +84 |  462 | 31 L90S (-82) | kose | 25/96/97/97
 15.80 | SAG |  -84 |  372 | 30 R90S (-24) | kose | 100/99/0/30
 16.85 | SOL |  +39 |  218 | 29 L45S (-28) | kose | 9/35/98/99
 17.74 | SOL |  +84 |  483 | 28 L90S (-47) | kose | 32/80/99/100
 18.65 | SAG |   -1 |   10 | 28 L90S (+239) | ters_kipirti | 77/97/0/10
 19.43 | SOL |  +60 |  322 | 26 L90C (+16) | kose | 30/97/95/98
 20.32 | SOL |  +61 |  288 | 25 L90C (-14) | kose | 12/98/98/100
 21.18 | SOL |  +50 |  248 | 24 L90C (-7) | kose | 2/98/97/98
 22.66 | SAG |  -30 |  170 | 22 R90C (-61) | kose | 100/98/97/20
 23.01 | SAG |  -34 |  191 | 22 R90C (+80) | kose | 99/98/74/22
 23.63 | SOL |  +57 |  282 | 21 L90C (-1) | kose | 1/98/98/97
 24.34 | SOL |  +54 |  281 | 20 L90C (-23) | kose | 11/97/95/99
 24.93 | SOL |  +21 |  181 | 20 L90C (+136) | kose | 9/97/97/98
 25.35 | SAG |  -16 |  153 | 20 L90C (+351) | ters_kipirti | 100/96/97/22
 25.77 | SOL |  +17 |  168 | - | duzeltme | 34/96/95/97
 26.05 | SAG |  -12 |  129 | 19 L90S (-98) | ters_kipirti | 100/98/97/25
 26.30 | SOL |  +51 |  254 | 19 L90S (-19) | kose | 24/0/100/99
 26.91 | SOL |  +23 |  181 | 19 L90S (+56) | kose | 0/98/95/98
 27.36 | SAG |  -16 |  150 | 19 L90S (+189) | ters_kipirti | 96/96/98/27
 27.61 | SOL | +138 |  711 | 18 R90S (-133) | TERS | 17/92/100/100

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 32 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.78 | Sol | 17 | 99 | Yay | S viraj sonu |
| 2 | 3.38 | Sağ | 5 | 98 | Yay | S viraj 2 |
| 3 | 4.21 | Sağ | 3 | 97 | Yay | S viraj 1 |
| 4 | 5.83 | Sol | 10 | 98 | Yay | kesikli bölümün alt köşesi |
| 5 | 7.21 | Sol | 30 | 99 | Yay | sağ üst yuvarlak köşe |
| 6 | 7.80 | Sol | 18 | 97 | Yay | sağ üst yuvarlak köşe |
| 7 | 8.32 | Sol | 27 | 15 | Keskin | çapraz sonu |
| 8 | 9.31 | Sağ | 0 | 73 | Yay | çapraz başlangıcı |
| 9 | 10.21 | Sağ | 18 | 3 | Keskin | iç basamak |
| 10 | 11.09 | Sol | 0 | 1 | Keskin | üst kenar sonu köşesi |
| 11 | 12.56 | Sol | 10 | 44 | Keskin | sol üst köşe (bitişten önce) |
| 12 | 13.90 | Sağ | 10 | 0 | Keskin | zikzak 3. köşe |
| 13 | 14.82 | Sol | 25 | 96 | Yay | zikzak 2. köşe |
| 14 | 15.80 | Sağ | 30 | 0 | Keskin | zikzak 1. köşe |
| 15 | 16.85 | Sol | 9 | 35 | Keskin | zikzak girişi |
| 16 | 17.74 | Sol | 32 | 80 | Yay | sol kenar köşesi |
| 17 | 18.65 | Sağ | 10 | 0 | Keskin | sol kenar köşesi |
| 18 | 19.43 | Sol | 30 | 97 | Yay | yuvarlak kare 3. köşe |
| 19 | 20.32 | Sol | 12 | 98 | Yay | yuvarlak kare 2. köşe |
| 20 | 21.18 | Sol | 2 | 98 | Yay | yuvarlak kare 1. köşe |
| 21 | 22.66 | Sağ | 20 | 97 | Yay | yuvarlak kare girişi |
| 22 | 23.01 | Sağ | 22 | 74 | Yay | yuvarlak kare girişi |
| 23 | 23.63 | Sol | 1 | 98 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 24.34 | Sol | 11 | 97 | Yay | sol alt yuvarlak köşe |
| 25 | 24.93 | Sol | 9 | 97 | Yay | sol alt yuvarlak köşe |
| 26 | 25.35 | Sağ | 22 | 97 | Yay | sol alt yuvarlak köşe |
| 27 | 25.77 | Sol | 34 | 96 | Yay | sol alt yuvarlak köşe ile alt basamak arası |
| 28 | 26.05 | Sağ | 25 | 97 | Yay | alt basamak |
| 29 | 26.30 | Sol | 24 | 0 | Keskin | alt basamak |
| 30 | 26.91 | Sol | 0 | 98 | Yay | alt basamak |
| 31 | 27.36 | Sağ | 27 | 98 | Yay | alt basamak |
| 32 | 27.61 | Sol | 17 | 92 | Yay | kare çıkışı |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.78 | 1.78 | Sol | 17 | altı | S viraj sonu | 1.78 sn dönüş başladı (okuma 17), 62° / 318 ms |
| 1.81 | 1.81 | Sol | 38 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.02 | 2.03 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.07 | 2.07 | Sol | 49 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.09 | 3.09 | Sol | 65 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 3.38 | 3.38 | Sağ | 53 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.42 | 3.42 | Sağ | 47 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.63 | 3.64 | Sağ | 14 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.20 | 4.20 | Sağ | 51 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.24 | 4.24 | Sağ | 27 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.43 | 4.43 | Sağ | 26 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.83 | 5.83 | Sol | 10 | altı | kesikli bölümün alt köşesi | 5.83 sn dönüş başladı (okuma 10), 56° / 295 ms |
| 5.86 | 5.86 | Sol | 32 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.06 | 6.06 | Sol | 56 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.10 | 6.10 | Sol | 32 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.21 | 7.21 | Sol | 30 | altı | sağ üst yuvarlak köşe | 7.21 sn dönüş başladı (okuma 30), 53° / 290 ms |
| 7.25 | 7.25 | Sol | 53 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 7.43 | 7.44 | Sol | 15 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.47 | 7.47 | Sol | 43 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.78 | 7.80 | Sol | 18 | altı | sağ üst yuvarlak köşe | 7.80 sn dönüş başladı (okuma 18), 22° / 186 ms |
| 7.86 | 7.87 | Sol | 25 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.90 | 7.91 | Sol | 32 | altı | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 7.96 | 7.96 | Sol | 64 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 8.20 | 8.22 | Sağ | 62 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 8.32 | 8.32 | Sol | 27 | altı | çapraz sonu | 8.32 sn dönüş başladı (okuma 27), 36° / 220 ms, keskin köşe |
| 8.35 | 8.35 | Sol | 51 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.47 | 8.47 | Sol | 18 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.51 | 8.51 | Sol | 29 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 9.31 | 9.31 | Sağ | 68 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 9.35 | 9.35 | Sağ | 56 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 9.49 | 9.49 | Sağ | 14 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.53 | 9.53 | Sağ | 55 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 10.21 | 10.21 | Sağ | 18 | altı | iç basamak | 10.21 sn dönüş başladı (okuma 18), 76° / 350 ms, keskin köşe |
| 10.24 | 10.24 | Sağ | 63 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 10.47 | 10.47 | Sağ | 24 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 10.51 | 10.52 | Sağ | 12 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 11.09 | 11.09 | Sol | 60 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 11.11 | 11.11 | Sol | 34 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 11.30 | 11.31 | Sol | 8 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.34 | 11.36 | Sol | 12 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.56 | 12.56 | Sol | 10 | altı | sol üst köşe (bitişten önce) | 12.56 sn dönüş başladı (okuma 10), 123° / 639 ms, keskin köşe |
| 12.58 | 12.58 | Sol | 31 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.10 | 13.11 | Sol | 25 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 13.15 | 13.15 | Sol | 35 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 13.90 | 13.90 | Sağ | 10 | altı | zikzak 3. köşe | 13.90 sn dönüş başladı (okuma 10), 72° / 295 ms, keskin köşe |
| 13.92 | 13.92 | Sağ | 20 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 14.11 | 14.11 | Sağ | 56 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.15 | 14.16 | Sağ | 27 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.82 | 14.82 | Sol | 25 | altı | zikzak 2. köşe | 14.82 sn dönüş başladı (okuma 25), 84° / 462 ms, keskin köşe |
| 14.85 | 14.85 | Sol | 13 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 15.17 | 15.18 | Sol | 16 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 15.23 | 15.24 | Sol | 18 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 15.80 | 15.80 | Sağ | 30 | altı | zikzak 1. köşe | 15.80 sn dönüş başladı (okuma 30), 84° / 372 ms, keskin köşe |
| 15.83 | 15.83 | Sağ | 15 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 16.11 | 16.11 | Sağ | 20 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 16.14 | 16.14 | Sağ | 38 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 16.85 | 16.85 | Sol | 9 | altı | zikzak girişi | 16.85 sn dönüş başladı (okuma 9), 39° / 218 ms, keskin köşe |
| 16.87 | 16.87 | Sol | 38 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 16.99 | 17.00 | Sol | 12 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 17.04 | 17.05 | Sol | 22 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 17.74 | 17.74 | Sol | 32 | altı | sol kenar köşesi | 17.74 sn dönüş başladı (okuma 32), 84° / 483 ms, keskin köşe |
| 17.76 | 17.76 | Sol | 13 | altı | sol kenar köşesi | Yeni dönüş yok |
| 18.10 | 18.12 | Sol | 8 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.16 | 18.17 | Sol | 15 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.65 | 18.65 | Sağ | 10 | altı | sol kenar köşesi | 18.65 sn dönüş başladı (okuma 10), 1° / 10 ms, keskin köşe |
| 18.69 | 18.69 | Sol | 65 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.43 | 19.43 | Sol | 30 | altı | yuvarlak kare 3. köşe | 19.43 sn dönüş başladı (okuma 30), 60° / 322 ms |
| 19.46 | 19.46 | Sol | 23 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 19.68 | 19.68 | Sol | 41 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 20.32 | 20.32 | Sol | 12 | altı | yuvarlak kare 2. köşe | 20.32 sn dönüş başladı (okuma 12), 61° / 288 ms |
| 20.35 | 20.35 | Sol | 36 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 20.53 | 20.53 | Sol | 20 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 20.56 | 20.56 | Sol | 35 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 21.17 | 21.17 | Sol | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 21.20 | 21.20 | Sol | 64 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 21.34 | 21.36 | Sol | 8 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 21.41 | 21.41 | Sol | 43 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.05 | 22.05 | Sol | 68 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.06 | 22.06 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 22.08 | 22.08 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.66 | 22.66 | Sağ | 20 | altı | yuvarlak kare girişi | 22.66 sn dönüş başladı (okuma 20), 30° / 170 ms |
| 22.81 | 22.82 | Sağ | 13 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 23.01 | 23.01 | Sağ | 22 | altı | yuvarlak kare girişi | 23.01 sn dönüş başladı (okuma 22), 34° / 191 ms |
| 23.17 | 23.17 | Sağ | 62 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 23.62 | 23.62 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 23.65 | 23.65 | Sol | 68 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 23.84 | 23.85 | Sol | 13 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 23.89 | 23.89 | Sol | 52 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 24.32 | 24.34 | Sol | 11 | altı | sol alt yuvarlak köşe | 24.34 sn dönüş başladı (okuma 11), 54° / 281 ms |
| 24.39 | 24.39 | Sol | 32 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 24.60 | 24.60 | Sol | 59 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 24.91 | 24.93 | Sol | 9 | altı | sol alt yuvarlak köşe | 24.93 sn dönüş başladı (okuma 9), 21° / 181 ms |
| 25.00 | 25.00 | Sol | 58 | üstü veya eşit | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 25.04 | 25.05 | Sol | 31 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 25.08 | 25.08 | Sol | 42 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 25.23 | 25.24 | Sağ | 62 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 25.28 | 25.36 | Sağ | 12 | altı | sol alt yuvarlak köşe | 25.35 sn dönüş başladı (okuma 22), 16° / 153 ms |
| 25.46 | 25.46 | Sağ | 36 | üstü veya eşit | sol alt yuvarlak köşe ile alt basamak arası | Yeni dönüş yok |
| 25.61 | 25.67 | Sol | 50 | üstü veya eşit | sol alt yuvarlak köşe ile alt basamak arası | Yeni dönüş yok |
| 25.75 | 25.78 | Sol | 13 | altı | sol alt yuvarlak köşe ile alt basamak arası | 25.77 sn dönüş başladı (okuma 34), 17° / 168 ms |
| 25.89 | 25.89 | Sol | 38 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 26.04 | 26.12 | Sağ | 20 | altı | alt basamak | 26.05 sn dönüş başladı (okuma 25), 12° / 129 ms, keskin köşe |
| 26.30 | 26.30 | Sol | 24 | altı | alt basamak | 26.30 sn dönüş başladı (okuma 24), 51° / 254 ms, keskin köşe |
| 26.37 | 26.38 | Sol | 17 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 26.49 | 26.50 | Sol | 17 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 26.55 | 26.55 | Sol | 47 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 26.89 | 26.91 | Sol | 50 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 26.95 | 26.98 | Sol | 13 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 27.03 | 27.03 | Sol | 13 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 27.06 | 27.06 | Sol | 30 | altı | alt basamak sonrası | Yeni dönüş yok |
| 27.21 | 27.39 | Sağ | 9 | altı | alt basamak | 27.36 sn dönüş başladı (okuma 27), 16° / 150 ms, keskin köşe |
| 27.45 | 27.46 | Sağ | 13 | altı | alt basamak sonrası | Yeni dönüş yok |
| 27.59 | 27.62 | Sol | 8 | altı | kare çıkışı | 27.61 sn dönüş başladı (okuma 17), 138° / 711 ms, keskin köşe |
| 27.64 | 27.65 | Sol | 25 | altı | kare çıkışı | Yeni dönüş yok |
| 27.68 | 27.68 | Sağ | 30 | altı | kare çıkışı | Yeni dönüş yok |
| 27.71 | 27.73 | Sağ | 8 | altı | kare çıkışı | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.4, 8 R90C 4.2, 7 L90C 5.8, 6 GAP 6.7, 5 L90C 7.3, 4 L60S 8.4, 3 R60S 9.4, 2 R90S 10.3, 1 L90S 11.1, 34 L90S 12.7, 33 L45S 13.1, 32 R90S 14.0, 31 L90S 14.9, 30 R90S 15.9, 29 L45S 16.9, 28 L90S 17.9, 27 X 19.0, 26 L90C 19.4, 25 L90C 20.3, 24 L90C 21.2, 23 X 22.2, 22 R90C 22.8, 21 L90C 23.6, 20 L90C 24.4, 19 L90S 26.4

Gorseller:
- docs/analiz/pyb3_v50_kosu3/2026-11-27-pyb3-v50-kosu3_kart.png
- docs/analiz/pyb3_v50_kosu3/2026-11-27-pyb3-v50-kosu3_donusler.png
- docs/analiz/pyb3_v50_kosu3/2026-11-27-pyb3-v50-kosu3_genel.png
- docs/analiz/pyb3_v50_kosu3/2026-11-27-pyb3-v50-kosu3_yon.png
- docs/analiz/pyb3_v50_kosu3/2026-11-27-pyb3-v50-kosu3_olay1.png
