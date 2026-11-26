# Kosu analizi: 2026-11-26-pyb3-v2-kosu1

Kaynak: YOGUN bellek kaydi (214 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 2.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 97, siyah 33.
Hizalama: robot ve rota yonu arasinda ortalama 5.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 448 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 2 (kose 0, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 0.9 sn. Ani teker komut degisimi 8 (3.4/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (0.97 - 2.37 sn)
Yer: rota 528 mm: onceki eleman 11 L90C (640 mm geride), sonraki 10 L90C (432 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -41 derece farkli
- olaydan once cizgi: -119 ms robotun SAGINDA 36 mm, -115 ms robotun SAGINDA 12 mm, -82 ms robotun SOLUNDA 12 mm, -59 ms robotun SOLUNDA 36 mm, -48 ms robotun SOLUNDA 36 mm
- olaydan onceki 7 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -115 ms SAG      D/C/E/F  99  98   0 100  komut  680/   0  yon     +1 rota     +2 hata   -1  rota   495 mm
    -105 ms SAG_BIT  D/C/E/F  99  99  92 100  komut    0/ 850  yon     -3 rota     +2 hata   -5  rota   498 mm
     -92 ms T        D/C/E/F  99  99  99 100  komut    0/ 850  yon     -8 rota     +5 hata  -13  rota   503 mm
     -82 ms T        D/C/E/F  99   3  99 100  komut    0/ 850  yon    -13 rota     +2 hata  -14  rota   504 mm
     -71 ms T        D/C/E/F  99  99  98 100  komut  360/ 760  yon    -17 rota     +3 hata  -20  rota   511 mm
     -59 ms T        D/C/E/F   3  98  97 100  komut  333/ 866  yon    -22 rota     +1 hata  -23  rota   514 mm
     -48 ms T        D/C/E/F   3  98  98 100  komut  245/1000  yon    -25 rota     +1 hata  -26  rota   517 mm
     -36 ms T        D/C/E/F  89  98  98 100  komut  480/ 880  yon    -29 rota     +1 hata  -30  rota   521 mm
     -24 ms T        D/C/E/F  99  98  99 100  komut  480/ 880  yon    -32 rota     +2 hata  -33  rota   528 mm
     -12 ms T        D/C/E/F  99  98  99 100  komut  480/ 880  yon    -34 rota     -0 hata  -33  rota   528 mm
      +0 ms T        D/C/E/F  99  97  99 100  komut  480/ 880  yon    -36  (ROTADAN KOPUK)
     +11 ms T        D/C/E/F  98  96  99 100  komut  504/ 855  yon    -37  (ROTADAN KOPUK)
     +22 ms T        D/C/E/F  98  96  99 100  komut  555/ 804  yon    -38  (ROTADAN KOPUK)
     +34 ms T        D/C/E/F  97  96  99 100  komut  618/ 741  yon    -39  (ROTADAN KOPUK)
     +46 ms T        D/C/E/F  97  96  99 100  komut  650/ 709  yon    -39  (ROTADAN KOPUK)
     +58 ms T        D/C/E/F  96  94  98 100  komut  673/ 686  yon    -39  (ROTADAN KOPUK)
     +71 ms T        D/C/E/F  96  93  97  99  komut  695/ 664  yon    -39  (ROTADAN KOPUK)
     +84 ms T        D/C/E/F  96  93  97  99  komut  699/ 660  yon    -39  (ROTADAN KOPUK)
     +95 ms T        D/C/E/F  96  93  96  99  komut  692/ 667  yon    -39  (ROTADAN KOPUK)
    +106 ms T        D/C/E/F  95  92  95  99  komut  715/ 644  yon    -39  (ROTADAN KOPUK)
    +117 ms T        D/C/E/F  95  92  95  99  komut  692/ 667  yon    -39  (ROTADAN KOPUK)
    +128 ms T        D/C/E/F  95  93  95  99  komut  671/ 688  yon    -39  (ROTADAN KOPUK)
    +139 ms T        D/C/E/F  96  94  95  99  komut  698/ 661  yon    -39  (ROTADAN KOPUK)
    +151 ms T        D/C/E/F  95  95  95  99  komut  674/ 685  yon    -39  (ROTADAN KOPUK)
    +163 ms T        D/C/E/F  96  96  95  99  komut  677/ 682  yon    -39  (ROTADAN KOPUK)
    +175 ms T        D/C/E/F  96  97  96  99  komut  669/ 690  yon    -39  (ROTADAN KOPUK)
    +186 ms T        D/C/E/F  97  98  96  99  komut  671/ 688  yon    -39  (ROTADAN KOPUK)
    +198 ms T        D/C/E/F  97  99  97  99  komut  673/ 686  yon    -39  (ROTADAN KOPUK)
    +209 ms T        D/C/E/F  98  99  97  99  komut  666/ 693  yon    -39  (ROTADAN KOPUK)
    +220 ms T        D/C/E/F  99  99  97  99  komut  675/ 684  yon    -39  (ROTADAN KOPUK)
    +232 ms T        D/C/E/F  99  99  97  98  komut  675/ 684  yon    -39  (ROTADAN KOPUK)
    +244 ms T        D/C/E/F  99  99  97  98  komut  678/ 681  yon    -39  (ROTADAN KOPUK)
    +254 ms T        D/C/E/F  99  99  97  98  komut  649/ 710  yon    -39  (ROTADAN KOPUK)
    +266 ms T        D/C/E/F  99  98  96  98  komut  880/ 480  yon    -38  (ROTADAN KOPUK)
    +278 ms T        D/C/E/F  99  97  96  98  komut  880/ 480  yon    -35  (ROTADAN KOPUK)
    +288 ms T        D/C/E/F  99  96  95  97  komut  880/ 480  yon    -34  (ROTADAN KOPUK)
    +300 ms T        D/C/E/F  99  95  93  97  komut  880/ 480  yon    -32  (ROTADAN KOPUK)
    +313 ms T        D/C/E/F  99  96  93  97  komut  880/ 480  yon    -30  (ROTADAN KOPUK)
    +324 ms T        D/C/E/F 100  96  95  98  komut  818/ 541  yon    -28  (ROTADAN KOPUK)
    +336 ms T        D/C/E/F  99  95  95  98  komut  880/ 480  yon    -27  (ROTADAN KOPUK)
    +348 ms T        D/C/E/F  99  95  93  97  komut  870/ 489  yon    -25  (ROTADAN KOPUK)
    +360 ms T        D/C/E/F  99  96  94  97  komut  867/ 492  yon    -24  (ROTADAN KOPUK)
    +373 ms T        D/C/E/F  98  96  95  97  komut  874/ 485  yon    -23  (ROTADAN KOPUK)
    +383 ms T        D/C/E/F  98  96  95  97  komut  826/ 533  yon    -21  (ROTADAN KOPUK)
    +394 ms T        D/C/E/F  97  96  95  97  komut  811/ 548  yon    -21  (ROTADAN KOPUK)
    +406 ms T        D/C/E/F  97  96  96  97  komut  832/ 527  yon    -20  (ROTADAN KOPUK)
    +417 ms T        D/C/E/F  97  95  96  97  komut  802/ 557  yon    -19  (ROTADAN KOPUK)
    +429 ms T        D/C/E/F  96  95  96  97  komut  794/ 565  yon    -18  (ROTADAN KOPUK)
    +442 ms T        D/C/E/F  95  95  96  97  komut  786/ 573  yon    -17  (ROTADAN KOPUK)
    +453 ms T        D/C/E/F  95  95  96  97  komut  779/ 580  yon    -17  (ROTADAN KOPUK)
    +466 ms T        D/C/E/F  95  94  96  97  komut  788/ 571  yon    -16  (ROTADAN KOPUK)
    +477 ms T        D/C/E/F  96  94  96  97  komut  757/ 602  yon    -15  (ROTADAN KOPUK)
    +489 ms T        D/C/E/F  96  94  96  97  komut  693/ 666  yon    -15  (ROTADAN KOPUK)
    +499 ms T        D/C/E/F  96  94  94  97  komut  686/ 673  yon    -15  (ROTADAN KOPUK)
    +512 ms T        D/C/E/F  95  93  93  96  komut  662/ 697  yon    -15  (ROTADAN KOPUK)
    +522 ms T        D/C/E/F  95  93  92  93  komut  670/ 689  yon    -15  (ROTADAN KOPUK)
    +532 ms T        D/C/E/F  91  91  90  85  komut  679/ 680  yon    -15  (ROTADAN KOPUK)
    +544 ms T        D/C/E/F  84  93  87  92  komut  724/ 635  yon    -15  (ROTADAN KOPUK)
    +556 ms T        D/C/E/F  97  95  91  96  komut  773/ 586  yon    -15  (ROTADAN KOPUK)
    +568 ms T        D/C/E/F  98  98  96  98  komut  698/ 661  yon    -15  (ROTADAN KOPUK)
    +579 ms T        D/C/E/F  98  98  94  96  komut  737/ 622  yon    -14  (ROTADAN KOPUK)
    +590 ms T        D/C/E/F  98  98  94  96  komut  727/ 632  yon    -14  (ROTADAN KOPUK)
    +602 ms T        D/C/E/F  99  99  95  96  komut  669/ 690  yon    -14  (ROTADAN KOPUK)
    +614 ms T        D/C/E/F  99  99  96  96  komut  693/ 666  yon    -14  (ROTADAN KOPUK)
    +625 ms T        D/C/E/F  99  99  91  87  komut  732/ 627  yon    -14  (ROTADAN KOPUK)
    +637 ms T        D/C/E/F  85  90  68  44  komut  837/ 522  yon    -14  (ROTADAN KOPUK)
    +645 ms SAG_BAS  D/C/E/F  70  74  53  33  komut  680/-1000  yon    -14  (ROTADAN KOPUK)
    +656 ms SAG      D/C/E/F  62  67  45  28  komut  680/-1000  yon    -14  (ROTADAN KOPUK)
    +666 ms SAG      D/C/E/F  61  63  43  28  komut  680/-1000  yon    -14  (ROTADAN KOPUK)
    +676 ms SAG      D/C/E/F  59  60  41  25  komut  680/-1000  yon    -14  (ROTADAN KOPUK)
    +688 ms SAG      D/C/E/F  53  51  27  21  komut  680/   0  yon    -15  (ROTADAN KOPUK)
    +700 ms SAG      D/C/E/F  47  38  24  19  komut  680/   0  yon    -16  (ROTADAN KOPUK)
    +710 ms SAG      D/C/E/F  50  36  24  23  komut  680/   0  yon    -18  (ROTADAN KOPUK)
    +720 ms SAG      D/C/E/F  52  35  25  29  komut  680/   0  yon    -19  (ROTADAN KOPUK)
    +731 ms SAG      D/C/E/F  51  36  27  42  komut  680/   0  yon    -21  (ROTADAN KOPUK)
    +752 ms SAG      D/C/E/F  51  36  27  42  komut  680/   0  yon    -22  (ROTADAN KOPUK)
    +762 ms SAG      D/C/E/F  52  35  34  23  komut  680/   0  yon    -26  (ROTADAN KOPUK)
    +772 ms SAG      D/C/E/F  52  40  33  27  komut  680/   0  yon    -27  (ROTADAN KOPUK)
    +782 ms SAG      D/C/E/F  56  45  36  31  komut  680/   0  yon    -27  (ROTADAN KOPUK)
    +792 ms SAG      D/C/E/F  53  45  39  35  komut  680/   0  yon    -27  (ROTADAN KOPUK)
    +802 ms SAG      D/C/E/F  49  48  42  37  komut  680/   0  yon    -27  (ROTADAN KOPUK)
    +812 ms SAG      D/C/E/F  45  46  43  33  komut  680/   0  yon    -27  (ROTADAN KOPUK)
    +823 ms SAG      D/C/E/F  42  50  46  36  komut  680/   0  yon    -28  (ROTADAN KOPUK)
    +833 ms SAG      D/C/E/F  45  49  48  40  komut  680/   0  yon    -28  (ROTADAN KOPUK)
    +843 ms SAG      D/C/E/F  42  48  49  62  komut  680/   0  yon    -28  (ROTADAN KOPUK)
    +855 ms SAG      D/C/E/F  38  45  48  96  komut  680/   0  yon    -29  (ROTADAN KOPUK)
    +867 ms SAG      D/C/E/F  33  41  45 100  komut  680/   0  yon    -29  (ROTADAN KOPUK)
    +877 ms SAG      D/C/E/F  31  37  45 100  komut  680/   0  yon    -30  (ROTADAN KOPUK)
    +887 ms SAG      D/C/E/F  31  36  46 100  komut  680/   0  yon    -31  (ROTADAN KOPUK)
    +897 ms SAG      D/C/E/F  29  35  44 100  komut  680/   0  yon    -31  (ROTADAN KOPUK)
    +907 ms SAG      D/C/E/F  31  34  41 100  komut  680/   0  yon    -32  (ROTADAN KOPUK)
    +917 ms SAG      D/C/E/F  32  31  36 100  komut  680/   0  yon    -32  (ROTADAN KOPUK)
    +928 ms SAG      D/C/E/F  35  30  37 100  komut  680/   0  yon    -32  (ROTADAN KOPUK)
    +938 ms SAG      D/C/E/F  34  29  46 100  komut  680/   0  yon    -33  (ROTADAN KOPUK)
    +949 ms SAG      D/C/E/F  34  30  61 100  komut  680/   0  yon    -33  (ROTADAN KOPUK)
    +959 ms SAG      D/C/E/F  35  31  74 100  komut  680/   0  yon    -33  (ROTADAN KOPUK)
    +971 ms SAG      D/C/E/F  37  32  86 100  komut  680/   0  yon    -33  (ROTADAN KOPUK)
    +981 ms SAG      D/C/E/F  39  32  90 100  komut  680/   0  yon    -33  (ROTADAN KOPUK)
    +991 ms SAG      D/C/E/F  40  34  81 100  komut  680/   0  yon    -32  (ROTADAN KOPUK)
   +1002 ms SAG      D/C/E/F  39  35  69 100  komut  680/   0  yon    -32  (ROTADAN KOPUK)
   +1013 ms SAG      D/C/E/F  37  37  57 100  komut  680/   0  yon    -31  (ROTADAN KOPUK)
   +1023 ms SAG      D/C/E/F  36  37  44  97  komut  680/   0  yon    -30  (ROTADAN KOPUK)
   +1033 ms SAG      D/C/E/F  37  40  35  88  komut  680/   0  yon    -29  (ROTADAN KOPUK)
   +1043 ms SAG      D/C/E/F  38  41  30  90  komut  680/   0  yon    -28  (ROTADAN KOPUK)
   +1054 ms SAG      D/C/E/F  39  42  31  94  komut  680/   0  yon    -27  (ROTADAN KOPUK)
   +1064 ms SAG      D/C/E/F  40  42  31  99  komut  680/   0  yon    -26  (ROTADAN KOPUK)
   +1075 ms SAG      D/C/E/F  39  41  33 100  komut  680/   0  yon    -26  (ROTADAN KOPUK)
   +1085 ms SAG      D/C/E/F  33  37  35 100  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1095 ms SAG      D/C/E/F  29  31  35  86  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1105 ms SAG      D/C/E/F  24  25  33  61  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1116 ms SAG      D/C/E/F  20  11  30  44  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1126 ms SAG      D/C/E/F  16   5  27  36  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1136 ms SAG      D/C/E/F  13   0  24  35  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1146 ms SAG      D/C/E/F  11   0  20  34  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1157 ms SAG      D/C/E/F   8   0  17  33  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1168 ms SAG      D/C/E/F   5   0  15  30  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1178 ms SAG      D/C/E/F   2   0  14  28  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1188 ms SAG      D/C/E/F   0   0  13  25  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1198 ms SAG      D/C/E/F   0   0  11  21  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1208 ms SAG      D/C/E/F   0   0   8  20  komut  680/   0  yon    -26  (ROTADAN KOPUK)
   +1218 ms SAG      D/C/E/F   0   0   9  18  komut  680/   0  yon    -26  (ROTADAN KOPUK)
   +1229 ms SAG      D/C/E/F   0   0  10  16  komut  680/   0  yon    -26  (ROTADAN KOPUK)
   +1241 ms SAG      D/C/E/F   0   0  11  16  komut  680/   0  yon    -26  (ROTADAN KOPUK)
   +1252 ms SAG      D/C/E/F   0   0  13  14  komut  680/   0  yon    -26  (ROTADAN KOPUK)
   +1262 ms SAG      D/C/E/F   0   0  14  13  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1273 ms SAG      D/C/E/F   0   0  12   9  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1283 ms SAG      D/C/E/F   0   0  10   8  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1293 ms SAG      D/C/E/F   0   0   6   6  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1303 ms SAG      D/C/E/F   0   0   3   4  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1313 ms SAG      D/C/E/F   0   0   0   1  komut  680/   0  yon    -25  (ROTADAN KOPUK)
   +1323 ms SAG      D/C/E/F   0   0   0   0  komut  680/   0  yon    -24  (ROTADAN KOPUK)
   +1333 ms SAG      D/C/E/F   0   0   0   0  komut  680/   0  yon    -24  (ROTADAN KOPUK)
   +1343 ms SAG      D/C/E/F   0   0   0   0  komut  680/   0  yon    -24  (ROTADAN KOPUK)
   +1354 ms SAG      D/C/E/F   0   0   0   0  komut  680/   0  yon    -24  (ROTADAN KOPUK)
   +1364 ms SAG      D/C/E/F   0   0   0   0  komut  680/   0  yon    -24  (ROTADAN KOPUK)
   +1374 ms SAG      D/C/E/F   0   0   0   0  komut  680/   0  yon    -23  (ROTADAN KOPUK)
   +1384 ms SAG      D/C/E/F   0   0   0   0  komut  680/   0  yon    -23  (ROTADAN KOPUK)
   +1394 ms SAG      D/C/E/F   0   0   0   0  komut  680/   0  yon    -23  (ROTADAN KOPUK)
   +1398 ms SAG_BIT  D/C/E/F   0   0   0   0  komut    0/   0  yon    -23  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.75 | SAG |  -21 |  112 | - | duzeltme | 96/97/99/0
  1.61 | SAG |  -10 |  753 | - | kopukken | 70/74/53/33

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 2 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.75 | Sağ | 0 | 99 | Yay | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 2 | 1.61 | Sağ | 33 | 53 | Yay | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.74 | 0.74 | Sağ | 43 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.85 | 0.85 | Sağ | 66 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.61 | 1.81 | Sağ | 19 | altı | Konum belirsiz | 1.61 sn dönüş başladı (okuma 33), 10° / 753 ms |
| 1.61 | 2.13 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.07 | 2.25 | Sağ | 8 | altı | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)


Gorseller:
- docs/analiz/pyb3_v2_kosu1/2026-11-26-pyb3-v2-kosu1_kart.png
- docs/analiz/pyb3_v2_kosu1/2026-11-26-pyb3-v2-kosu1_donusler.png
- docs/analiz/pyb3_v2_kosu1/2026-11-26-pyb3-v2-kosu1_genel.png
- docs/analiz/pyb3_v2_kosu1/2026-11-26-pyb3-v2-kosu1_yon.png
- docs/analiz/pyb3_v2_kosu1/2026-11-26-pyb3-v2-kosu1_olay1.png
