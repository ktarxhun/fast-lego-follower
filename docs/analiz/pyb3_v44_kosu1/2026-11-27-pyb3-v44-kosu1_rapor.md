# Kosu analizi: 2026-11-27-pyb3-v44-kosu1

Kaynak: YOGUN bellek kaydi (704 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 1.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2616 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 6 (kose 4, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 1.7 sn. Ani teker komut degisimi 1 (0.1/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (7.31 - 8.55 sn)
Yer: rota 2640 mm: onceki eleman 7 L90C (28 mm geride), sonraki 6 GAP (108 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +108 derece farkli
- olaydan once cizgi: -131 ms robotun SOLUNDA 11 mm, -120 ms robotun SOLUNDA 11 mm, -107 ms robotun SOLUNDA 10 mm, -96 ms robotun SAGINDA 12 mm, -83 ms robotun SAGINDA 12 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -120 ms SOL      D/C/E/F  99   3  97  97  komut    0/ 504  yon     +3 rota     -2 hata   +4  rota  2616 mm
    -107 ms SOL      D/C/E/F  99  53  97  97  komut    0/ 504  yon     +7 rota     -2 hata   +9  rota  2620 mm
     -96 ms SOL      D/C/E/F  98  97  76  97  komut    0/ 504  yon    +11 rota     -1 hata  +12  rota  2623 mm
     -83 ms SOL      D/C/E/F  98  97   0  98  komut    0/ 504  yon    +16 rota     -1 hata  +17  rota  2628 mm
     -72 ms SOL      D/C/E/F  97  97  99  99  komut    0/ 504  yon    +20 rota     -0 hata  +21  rota  2632 mm
     -60 ms SOL      D/C/E/F  97  97  99  99  komut    0/ 504  yon    +25 rota     +0 hata  +25  rota  2635 mm
     -47 ms SOL      D/C/E/F  97  97  98  98  komut    0/ 504  yon    +30 rota     -0 hata  +30  rota  2639 mm
     -34 ms SOL      D/C/E/F  97  97  98  98  komut    0/ 504  yon    +35 rota     +3 hata  +31  rota  2640 mm
     -23 ms SOL      D/C/E/F  97  97  99  98  komut    0/ 504  yon    +39 rota     +8 hata  +31  rota  2640 mm
     -11 ms SOL      D/C/E/F  97  96  99  98  komut    0/ 504  yon    +43 rota    +12 hata  +31  rota  2640 mm
      +0 ms SOL      D/C/E/F  97  96  99  98  komut    0/ 504  yon    +47  (ROTADAN KOPUK)
     +13 ms SOL      D/C/E/F  97  96  98  98  komut    0/ 504  yon    +50  (ROTADAN KOPUK)
     +26 ms SOL      D/C/E/F  97  96  98  99  komut    0/ 504  yon    +54  (ROTADAN KOPUK)
     +39 ms SOL      D/C/E/F  97  96  97  85  komut    0/ 504  yon    +57  (ROTADAN KOPUK)
     +52 ms SOL      D/C/E/F  97  96  97  99  komut    0/ 504  yon    +60  (ROTADAN KOPUK)
     +65 ms SOL      D/C/E/F  98  96  97  98  komut    0/ 504  yon    +62  (ROTADAN KOPUK)
     +78 ms SOL      D/C/E/F  98  97  97  98  komut    0/ 504  yon    +64  (ROTADAN KOPUK)
     +90 ms SOL      D/C/E/F  99  97  97  98  komut    0/ 504  yon    +66  (ROTADAN KOPUK)
    +101 ms SOL      D/C/E/F  99  98  97  99  komut    0/ 504  yon    +67  (ROTADAN KOPUK)
    +113 ms SOL      D/C/E/F  99  98  98  99  komut    0/ 504  yon    +69  (ROTADAN KOPUK)
    +125 ms SOL      D/C/E/F 100  99  98  99  komut    0/ 504  yon    +70  (ROTADAN KOPUK)
    +136 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 504  yon    +71  (ROTADAN KOPUK)
    +146 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 504  yon    +73  (ROTADAN KOPUK)
    +157 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 504  yon    +74  (ROTADAN KOPUK)
    +169 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 504  yon    +76  (ROTADAN KOPUK)
    +179 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 504  yon    +77  (ROTADAN KOPUK)
    +191 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 504  yon    +79  (ROTADAN KOPUK)
    +201 ms SOL      D/C/E/F 100  99  99 100  komut    0/ 504  yon    +80  (ROTADAN KOPUK)
    +212 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 504  yon    +82  (ROTADAN KOPUK)
    +238 ms SOL      D/C/E/F 100  97  99 100  komut    0/ 504  yon    +84  (ROTADAN KOPUK)
    +250 ms SOL      D/C/E/F  99  94  97  99  komut    0/ 504  yon    +88  (ROTADAN KOPUK)
    +260 ms SOL      D/C/E/F  98  94  97  99  komut    0/ 504  yon    +90  (ROTADAN KOPUK)
    +271 ms SOL      D/C/E/F  98  94  97  99  komut    0/ 504  yon    +92  (ROTADAN KOPUK)
    +283 ms SOL      D/C/E/F  97  94  97  99  komut    0/ 504  yon    +94  (ROTADAN KOPUK)
    +294 ms SOL      D/C/E/F  97  94  97  99  komut    0/ 504  yon    +96  (ROTADAN KOPUK)
    +305 ms SOL      D/C/E/F  97  94  97  99  komut    0/ 504  yon    +97  (ROTADAN KOPUK)
    +317 ms SOL      D/C/E/F  96  95  97  99  komut    0/ 504  yon    +99  (ROTADAN KOPUK)
    +329 ms SOL      D/C/E/F  96  96  98  99  komut    0/ 504  yon   +102  (ROTADAN KOPUK)
    +341 ms SOL      D/C/E/F  96  96  98  99  komut    0/ 504  yon   +103  (ROTADAN KOPUK)
    +352 ms SOL      D/C/E/F  96  96  99  99  komut    0/ 504  yon   +105  (ROTADAN KOPUK)
    +365 ms SOL      D/C/E/F  96  97  99  99  komut    0/ 504  yon   +108  (ROTADAN KOPUK)
    +375 ms SOL      D/C/E/F  96  97  99  99  komut    0/ 504  yon   +110  (ROTADAN KOPUK)
    +385 ms SOL      D/C/E/F  96  97  99  99  komut    0/ 504  yon   +111  (ROTADAN KOPUK)
    +397 ms SOL      D/C/E/F  96  98  99  99  komut    0/ 504  yon   +114  (ROTADAN KOPUK)
    +409 ms SOL      D/C/E/F  97  98  99  99  komut    0/ 504  yon   +116  (ROTADAN KOPUK)
    +420 ms SOL      D/C/E/F  97  97  99  99  komut    0/ 504  yon   +118  (ROTADAN KOPUK)
    +433 ms SOL      D/C/E/F  97  97  99  99  komut    0/ 504  yon   +120  (ROTADAN KOPUK)
    +438 ms SOL      D/C/E/F  98  97  99  99  komut    0/ 504  yon   +121  (ROTADAN KOPUK)
    +448 ms SOL_BIT  D/C/E/F  98  97  98  99  komut  240/ 374  yon   +122  (ROTADAN KOPUK)
    +461 ms T        D/C/E/F  98  97  97  99  komut  480/ 404  yon   +125  (ROTADAN KOPUK)
    +474 ms T        D/C/E/F  99  97  97  99  komut  634/ 434  yon   +127  (ROTADAN KOPUK)
    +486 ms T        D/C/E/F  99  97  96  99  komut  664/ 464  yon   +130  (ROTADAN KOPUK)
    +498 ms T        D/C/E/F 100  97  96  99  komut  685/ 485  yon   +132  (ROTADAN KOPUK)
    +508 ms T        D/C/E/F 100  97  96  99  komut  685/ 485  yon   +133  (ROTADAN KOPUK)
    +520 ms T        D/C/E/F 100  98  96  99  komut  685/ 485  yon   +135  (ROTADAN KOPUK)
    +531 ms T        D/C/E/F  99  98  96  99  komut  667/ 502  yon   +136  (ROTADAN KOPUK)
    +543 ms T        D/C/E/F  99  99  96  99  komut  650/ 520  yon   +137  (ROTADAN KOPUK)
    +555 ms T        D/C/E/F  99  99  97  99  komut  636/ 533  yon   +138  (ROTADAN KOPUK)
    +568 ms T        D/C/E/F  99  99  97  99  komut  619/ 550  yon   +139  (ROTADAN KOPUK)
    +579 ms T        D/C/E/F  99  99  98  99  komut  621/ 548  yon   +140  (ROTADAN KOPUK)
    +591 ms T        D/C/E/F  99  97  97  99  komut  617/ 552  yon   +140  (ROTADAN KOPUK)
    +603 ms T        D/C/E/F  99  97  97  99  komut  603/ 567  yon   +141  (ROTADAN KOPUK)
    +616 ms T        D/C/E/F  99  97  97  98  komut  613/ 556  yon   +141  (ROTADAN KOPUK)
    +628 ms T        D/C/E/F  98  95  97  98  komut  602/ 568  yon   +141  (ROTADAN KOPUK)
    +639 ms T        D/C/E/F  98  94  97  98  komut  591/ 578  yon   +142  (ROTADAN KOPUK)
    +650 ms T        D/C/E/F  97  94  96  98  komut  598/ 571  yon   +142  (ROTADAN KOPUK)
    +662 ms T        D/C/E/F  97  92  96  98  komut  592/ 577  yon   +142  (ROTADAN KOPUK)
    +675 ms T        D/C/E/F  96  92  95  98  komut  588/ 582  yon   +142  (ROTADAN KOPUK)
    +686 ms T        D/C/E/F  96  92  94  98  komut  589/ 581  yon   +142  (ROTADAN KOPUK)
    +698 ms T        D/C/E/F  96  92  94  98  komut  586/ 583  yon   +142  (ROTADAN KOPUK)
    +709 ms T        D/C/E/F  96  93  94  98  komut  586/ 584  yon   +142  (ROTADAN KOPUK)
    +722 ms T        D/C/E/F  96  93  94  98  komut  586/ 583  yon   +142  (ROTADAN KOPUK)
    +733 ms T        D/C/E/F  96  94  94  98  komut  587/ 582  yon   +142  (ROTADAN KOPUK)
    +746 ms T        D/C/E/F  96  95  94  98  komut  593/ 576  yon   +142  (ROTADAN KOPUK)
    +759 ms T        D/C/E/F  96  97  95  97  komut  584/ 585  yon   +142  (ROTADAN KOPUK)
    +772 ms T        D/C/E/F  97  98  96  97  komut  586/ 583  yon   +142  (ROTADAN KOPUK)
    +784 ms T        D/C/E/F  97  98  96  97  komut  585/ 585  yon   +142  (ROTADAN KOPUK)
    +797 ms T        D/C/E/F  97  98  96  97  komut  586/ 584  yon   +142  (ROTADAN KOPUK)
    +809 ms T        D/C/E/F  98  99  97  97  komut  587/ 582  yon   +142  (ROTADAN KOPUK)
    +822 ms T        D/C/E/F  98  99  97  97  komut  595/ 575  yon   +142  (ROTADAN KOPUK)
    +835 ms T        D/C/E/F  99  99  96  97  komut  608/ 562  yon   +143  (ROTADAN KOPUK)
    +848 ms T        D/C/E/F  99  98  97  97  komut  616/ 553  yon   +143  (ROTADAN KOPUK)
    +860 ms T        D/C/E/F  99  98  96  97  komut  612/ 558  yon   +144  (ROTADAN KOPUK)
    +872 ms T        D/C/E/F  99  97  96  97  komut  614/ 556  yon   +144  (ROTADAN KOPUK)
    +883 ms T        D/C/E/F  99  97  95  97  komut  616/ 554  yon   +144  (ROTADAN KOPUK)
    +895 ms T        D/C/E/F  99  97  94  97  komut  616/ 554  yon   +145  (ROTADAN KOPUK)
    +905 ms T        D/C/E/F  99  97  94  97  komut  617/ 553  yon   +145  (ROTADAN KOPUK)
    +917 ms T        D/C/E/F  99  97  94  97  komut  612/ 557  yon   +146  (ROTADAN KOPUK)
    +929 ms T        D/C/E/F  99  97  94  97  komut  609/ 561  yon   +146  (ROTADAN KOPUK)
    +942 ms T        D/C/E/F  95  97  94  97  komut  617/ 552  yon   +146  (ROTADAN KOPUK)
    +954 ms T        D/C/E/F  36  97  94  97  komut  377/ 792  yon   +147  (ROTADAN KOPUK)
    +967 ms T        D/C/E/F   0  82  95  97  komut  137/1000  yon   +148  (ROTADAN KOPUK)
    +977 ms SOL_BAS  D/C/E/F  12   8  95  97  komut    0/ 854  yon   +149  (ROTADAN KOPUK)
    +988 ms SOL      D/C/E/F  74   0  97  97  komut    0/ 614  yon   +150  (ROTADAN KOPUK)
    +999 ms SOL      D/C/E/F  99   4  24  97  komut    0/ 504  yon   +152  (ROTADAN KOPUK)
   +1009 ms SOL      D/C/E/F  99  67   0  98  komut    0/ 504  yon   +154  (ROTADAN KOPUK)
   +1022 ms SOL      D/C/E/F  98  97   0   0  komut    0/ 504  yon   +157  (ROTADAN KOPUK)
   +1033 ms SOL      D/C/E/F  97  96  58   0  komut    0/ 504  yon   +159  (ROTADAN KOPUK)
   +1044 ms SOL      D/C/E/F  97  96  98  29  komut    0/ 504  yon   +161  (ROTADAN KOPUK)
   +1056 ms SOL      D/C/E/F  96  95  97  91  komut    0/ 504  yon   +163  (ROTADAN KOPUK)
   +1069 ms SOL      D/C/E/F  96  95  97  97  komut    0/ 504  yon   +164  (ROTADAN KOPUK)
   +1081 ms SOL      D/C/E/F  96  94  96  96  komut    0/ 504  yon   +165  (ROTADAN KOPUK)
   +1091 ms SOL      D/C/E/F  96  93  96  96  komut    0/ 504  yon   +166  (ROTADAN KOPUK)
   +1103 ms SOL      D/C/E/F  96  93  96  97  komut    0/ 504  yon   +166  (ROTADAN KOPUK)
   +1114 ms SOL      D/C/E/F  96  94  96  98  komut    0/ 504  yon   +166  (ROTADAN KOPUK)
   +1125 ms SOL      D/C/E/F  86  91  95  97  komut    0/ 504  yon   +165  (ROTADAN KOPUK)
   +1137 ms SOL      D/C/E/F  60  61  94  96  komut    0/ 504  yon   +165  (ROTADAN KOPUK)
   +1148 ms SOL      D/C/E/F  23  39  63  63  komut    0/ 504  yon   +164  (ROTADAN KOPUK)
   +1160 ms SOL      D/C/E/F  14  25  18  35  komut    0/ 504  yon   +163  (ROTADAN KOPUK)
   +1170 ms SOL      D/C/E/F   8  17   9   0  komut    0/ 504  yon   +162  (ROTADAN KOPUK)
   +1181 ms SOL      D/C/E/F   5  13   3   0  komut    0/ 504  yon   +160  (ROTADAN KOPUK)
   +1193 ms SOL      D/C/E/F   2  12   0   0  komut    0/ 504  yon   +158  (ROTADAN KOPUK)
   +1204 ms SOL      D/C/E/F   1   2   0   0  komut    0/ 504  yon   +157  (ROTADAN KOPUK)
   +1216 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 504  yon   +154  (ROTADAN KOPUK)
   +1236 ms SOL_BIT  D/C/E/F   0   0   0   0  komut    0/   0  yon   +151  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  512 |  4.9 /  1.9 |  0.0 | 0 |  96% | 0
 8 R90C  ->  7 L90C  |  428 |  506 |  2.7 /  0.9 |  0.0 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  2.16 | SOL |  +54 |  225 | 10 L90C (+4) | kose | 85/99/97/97
  3.85 | SAG |  -56 |  211 | 9 R90C (+10) | kose | 99/97/99/83
  4.77 | SAG |  -53 |  210 | 8 R90C (+34) | kose | 97/97/97/91
  6.41 | SOL |  +52 |  219 | 7 L90C (+1) | kose | 100/99/100/100
  7.17 | SOL | +127 |  592 | 6 GAP (-141) | duzeltme | 100/97/95/97
  8.29 | SOL |   +2 |  259 | - | kopukken | 12/8/95/97

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 2.16 | Sol | 85 | 99 | Yay | S viraj sonu |
| 2 | 3.85 | Sağ | 83 | 99 | Yay | S viraj 2 |
| 3 | 4.77 | Sağ | 91 | 97 | Yay | S viraj 1 |
| 4 | 6.41 | Sol | 100 | 99 | Yay | kesikli bölümün alt köşesi |
| 5 | 7.17 | Sol | 100 | 97 | Yay | kesikli bölüm |
| 6 | 8.29 | Sol | 12 | 8 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 2.07 | 2.07 | Sağ | 60 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.07 | 2.07 | Sol | 55 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.11 | 2.11 | Sol | 29 | altı | S viraj sonu | Yeni dönüş yok |
| 2.15 | 2.15 | Sol | 37 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.33 | 2.33 | Sol | 23 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.35 | 2.36 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.80 | 3.80 | Sağ | 55 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 4.03 | 4.03 | Sağ | 26 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.90 | 4.92 | Sağ | 9 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.95 | 4.95 | Sağ | 44 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 6.36 | 6.36 | Sol | 25 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.40 | 6.40 | Sol | 45 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.60 | 6.60 | Sol | 36 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.05 | 7.08 | Sol | 8 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.15 | 7.15 | Sol | 22 | altı | kesikli bölüm | Yeni dönüş yok |
| 8.26 | 8.26 | Sol | 36 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 8.29 | 8.30 | Sol | 12 | altı | Konum belirsiz | 8.29 sn dönüş başladı (okuma 12), 2° / 259 ms |
| 8.35 | 8.35 | Sağ | 29 | altı | Konum belirsiz | Yeni dönüş yok |
| 8.45 | 8.48 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 8.46 | 8.47 | Sağ | 35 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 2.2, 9 R90C 3.8, 8 R90C 4.7, 7 L90C 6.4

Gorseller:
- docs/analiz/pyb3_v44_kosu1/2026-11-27-pyb3-v44-kosu1_kart.png
- docs/analiz/pyb3_v44_kosu1/2026-11-27-pyb3-v44-kosu1_donusler.png
- docs/analiz/pyb3_v44_kosu1/2026-11-27-pyb3-v44-kosu1_genel.png
- docs/analiz/pyb3_v44_kosu1/2026-11-27-pyb3-v44-kosu1_yon.png
- docs/analiz/pyb3_v44_kosu1/2026-11-27-pyb3-v44-kosu1_olay1.png
