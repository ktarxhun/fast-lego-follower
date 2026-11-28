# Kosu analizi: 2026-11-27-pyb3-v46-kosu1

Kaynak: YOGUN bellek kaydi (764 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 27.
Hizalama: robot ve rota yonu arasinda ortalama 1.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2696 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 6 (kose 4, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 1.7 sn. Ani teker komut degisimi 5 (0.6/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (7.51 - 8.36 sn)
Yer: rota 2720 mm: onceki eleman 7 L90C (108 mm geride), sonraki 6 GAP (28 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +99 derece farkli
- olaydan once cizgi: -97 ms robotun SAGINDA 36 mm, -86 ms robotun SAGINDA 36 mm, -74 ms robotun SAGINDA 36 mm
- olaydan onceki 10 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -108 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 440  yon    +20 rota     +7 hata  +13  rota  2706 mm
     -97 ms SOL      D/C/E/F  99  98  98  64  komut    0/ 440  yon    +23 rota     +7 hata  +16  rota  2710 mm
     -86 ms SOL      D/C/E/F  99  98  98   3  komut    0/ 440  yon    +26 rota     +9 hata  +17  rota  2712 mm
     -74 ms SOL      D/C/E/F 100  98  97   3  komut    0/ 440  yon    +29 rota     +8 hata  +21  rota  2715 mm
     -63 ms SOL      D/C/E/F 100  98  97  99  komut    0/ 440  yon    +32 rota     +9 hata  +23  rota  2717 mm
     -53 ms SOL      D/C/E/F 100  98  97  98  komut    0/ 440  yon    +34 rota    +10 hata  +24  rota  2718 mm
     -43 ms SOL      D/C/E/F 100  98  97  98  komut    0/ 440  yon    +36 rota    +10 hata  +26  rota  2720 mm
     -32 ms SOL      D/C/E/F 100  98  97  98  komut    0/ 440  yon    +38 rota    +12 hata  +26  rota  2720 mm
     -20 ms SOL      D/C/E/F 100  98  97  98  komut    0/ 440  yon    +41 rota    +15 hata  +26  rota  2720 mm
     -10 ms SOL      D/C/E/F 100  99  98  99  komut    0/ 440  yon    +43 rota    +17 hata  +26  rota  2720 mm
      +0 ms SOL      D/C/E/F 100  99  98  99  komut    0/ 440  yon    +45  (ROTADAN KOPUK)
     +11 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 440  yon    +47  (ROTADAN KOPUK)
     +22 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 440  yon    +49  (ROTADAN KOPUK)
     +32 ms SOL      D/C/E/F 100  98  99  99  komut    0/ 440  yon    +51  (ROTADAN KOPUK)
     +42 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 440  yon    +52  (ROTADAN KOPUK)
     +52 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 440  yon    +54  (ROTADAN KOPUK)
     +62 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 440  yon    +55  (ROTADAN KOPUK)
     +72 ms SOL      D/C/E/F  98  97  99  99  komut    0/ 440  yon    +56  (ROTADAN KOPUK)
     +82 ms SOL      D/C/E/F  98  96  99  99  komut    0/ 440  yon    +58  (ROTADAN KOPUK)
     +92 ms SOL      D/C/E/F  98  96 100  99  komut    0/ 440  yon    +59  (ROTADAN KOPUK)
    +102 ms SOL      D/C/E/F  98  95  99  99  komut    0/ 440  yon    +61  (ROTADAN KOPUK)
    +114 ms SOL      D/C/E/F  97  95  99  99  komut    0/ 440  yon    +62  (ROTADAN KOPUK)
    +126 ms SOL      D/C/E/F  97  95  98 100  komut    0/ 440  yon    +64  (ROTADAN KOPUK)
    +137 ms SOL      D/C/E/F  97  94  98 100  komut    0/ 440  yon    +66  (ROTADAN KOPUK)
    +147 ms SOL      D/C/E/F  97  94  97 100  komut    0/ 440  yon    +67  (ROTADAN KOPUK)
    +157 ms SOL      D/C/E/F  97  95  97 100  komut    0/ 440  yon    +69  (ROTADAN KOPUK)
    +167 ms SOL      D/C/E/F  97  95  97 100  komut    0/ 440  yon    +70  (ROTADAN KOPUK)
    +178 ms SOL      D/C/E/F  97  95  97  99  komut    0/ 440  yon    +72  (ROTADAN KOPUK)
    +189 ms SOL      D/C/E/F  97  96  97  99  komut    0/ 440  yon    +74  (ROTADAN KOPUK)
    +199 ms SOL      D/C/E/F  97  97  97  99  komut    0/ 440  yon    +75  (ROTADAN KOPUK)
    +210 ms SOL      D/C/E/F  97  97  98  99  komut    0/ 440  yon    +77  (ROTADAN KOPUK)
    +220 ms SOL      D/C/E/F  97  98  99  99  komut    0/ 440  yon    +79  (ROTADAN KOPUK)
    +233 ms SOL      D/C/E/F  97  98  99 100  komut    0/ 440  yon    +81  (ROTADAN KOPUK)
    +244 ms SOL      D/C/E/F  98  99  99 100  komut    0/ 440  yon    +83  (ROTADAN KOPUK)
    +255 ms SOL      D/C/E/F  98  99  99 100  komut    0/ 440  yon    +84  (ROTADAN KOPUK)
    +267 ms SOL      D/C/E/F  98  99  99 100  komut    0/ 440  yon    +87  (ROTADAN KOPUK)
    +277 ms SOL      D/C/E/F  99  99  99 100  komut    0/ 440  yon    +88  (ROTADAN KOPUK)
    +287 ms SOL      D/C/E/F  99  99  99 100  komut    0/ 440  yon    +90  (ROTADAN KOPUK)
    +297 ms SOL      D/C/E/F 100  99  99 100  komut    0/ 440  yon    +92  (ROTADAN KOPUK)
    +308 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 440  yon    +93  (ROTADAN KOPUK)
    +318 ms SOL      D/C/E/F 100  98  99  99  komut    0/ 440  yon    +95  (ROTADAN KOPUK)
    +328 ms SOL      D/C/E/F 100  97  98  99  komut    0/ 440  yon    +97  (ROTADAN KOPUK)
    +338 ms SOL      D/C/E/F 100  97  98  99  komut    0/ 440  yon    +99  (ROTADAN KOPUK)
    +348 ms SOL      D/C/E/F  99  97  98  99  komut    0/ 440  yon   +100  (ROTADAN KOPUK)
    +358 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 440  yon   +102  (ROTADAN KOPUK)
    +368 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 440  yon   +104  (ROTADAN KOPUK)
    +379 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 440  yon   +106  (ROTADAN KOPUK)
    +389 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 440  yon   +108  (ROTADAN KOPUK)
    +399 ms SOL      D/C/E/F 100  97  96  99  komut    0/ 440  yon   +109  (ROTADAN KOPUK)
    +411 ms SOL      D/C/E/F 100  97  97  99  komut    0/ 440  yon   +111  (ROTADAN KOPUK)
    +421 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 440  yon   +113  (ROTADAN KOPUK)
    +431 ms SOL      D/C/E/F  99  98  98  99  komut    0/ 440  yon   +115  (ROTADAN KOPUK)
    +444 ms SOL_BIT  D/C/E/F  98  97  98  99  komut  320/ 328  yon   +117  (ROTADAN KOPUK)
    +454 ms T        D/C/E/F  98  97  98  99  komut  558/ 358  yon   +118  (ROTADAN KOPUK)
    +464 ms T        D/C/E/F  98  97  98 100  komut  588/ 388  yon   +120  (ROTADAN KOPUK)
    +475 ms T        D/C/E/F  98  97  98 100  komut  611/ 411  yon   +122  (ROTADAN KOPUK)
    +487 ms T        D/C/E/F  98  97  98 100  komut  611/ 411  yon   +124  (ROTADAN KOPUK)
    +499 ms T        D/C/E/F  97  96  98  99  komut  599/ 423  yon   +125  (ROTADAN KOPUK)
    +510 ms T        D/C/E/F  96  95  98  99  komut  586/ 436  yon   +126  (ROTADAN KOPUK)
    +521 ms T        D/C/E/F  95  94  97  99  komut  559/ 463  yon   +127  (ROTADAN KOPUK)
    +531 ms T        D/C/E/F  95  93  96  98  komut  545/ 477  yon   +128  (ROTADAN KOPUK)
    +541 ms T        D/C/E/F  96  93  96  99  komut  532/ 490  yon   +128  (ROTADAN KOPUK)
    +551 ms T        D/C/E/F  96  94  96  99  komut  537/ 485  yon   +128  (ROTADAN KOPUK)
    +561 ms T        D/C/E/F  96  93  94  98  komut  543/ 479  yon   +129  (ROTADAN KOPUK)
    +589 ms T        D/C/E/F  96  94  93  98  komut  564/ 458  yon   +130  (ROTADAN KOPUK)
    +601 ms T        D/C/E/F  96  94  93  98  komut  552/ 470  yon   +131  (ROTADAN KOPUK)
    +611 ms T        D/C/E/F  96  95  93  98  komut  543/ 479  yon   +132  (ROTADAN KOPUK)
    +622 ms T        D/C/E/F  96  97  92  97  komut  508/ 514  yon   +132  (ROTADAN KOPUK)
    +633 ms T        D/C/E/F  97  98  93  98  komut  522/ 500  yon   +132  (ROTADAN KOPUK)
    +644 ms T        D/C/E/F  99  99  97  98  komut  510/ 512  yon   +132  (ROTADAN KOPUK)
    +656 ms T        D/C/E/F 100 100  99  99  komut  532/ 490  yon   +132  (ROTADAN KOPUK)
    +669 ms T        D/C/E/F 100 100  99 100  komut  551/ 471  yon   +133  (ROTADAN KOPUK)
    +681 ms T        D/C/E/F  85 100 100 100  komut  554/ 468  yon   +134  (ROTADAN KOPUK)
    +692 ms T        D/C/E/F  99 100 100 100  komut  562/ 460  yon   +135  (ROTADAN KOPUK)
    +702 ms T        D/C/E/F 100 100  99  99  komut  569/ 453  yon   +136  (ROTADAN KOPUK)
    +712 ms T        D/C/E/F 100 100  98  98  komut  584/ 438  yon   +136  (ROTADAN KOPUK)
    +724 ms T        D/C/E/F 100  99  97  97  komut  589/ 433  yon   +138  (ROTADAN KOPUK)
    +736 ms T        D/C/E/F 100  98  96  43  komut  764/ 193  yon   +139  (ROTADAN KOPUK)
    +747 ms T        D/C/E/F 100  97  69  24  komut 1000/   0  yon   +140  (ROTADAN KOPUK)
    +757 ms SAG_BAS  D/C/E/F 100  89  24  11  komut  909/   0  yon   +141  (ROTADAN KOPUK)
    +767 ms SAG      D/C/E/F 100  63   9   2  komut  669/   0  yon   +142  (ROTADAN KOPUK)
    +777 ms SAG      D/C/E/F  98  42   0   0  komut  440/   0  yon   +143  (ROTADAN KOPUK)
    +787 ms SAG      D/C/E/F  74  24   0   0  komut  440/   0  yon   +144  (ROTADAN KOPUK)
    +797 ms SAG      D/C/E/F  52  10   0   0  komut  440/   0  yon   +145  (ROTADAN KOPUK)
    +807 ms SAG      D/C/E/F  31   0   0   0  komut  440/   0  yon   +146  (ROTADAN KOPUK)
    +817 ms SAG      D/C/E/F  14   0   0   0  komut  440/   0  yon   +147  (ROTADAN KOPUK)
    +827 ms SAG      D/C/E/F   0   0   0   0  komut  440/   0  yon   +147  (ROTADAN KOPUK)
    +837 ms SAG      D/C/E/F   0   0   0   0  komut  440/   0  yon   +148  (ROTADAN KOPUK)
    +844 ms SAG_BIT  D/C/E/F   0   0   0   0  komut    0/   0  yon   +148 rota   +122 hata  +26  rota  2720 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  512 |  3.7 /  1.3 |  3.3 | 0 |  98% | 0
 8 R90C  ->  7 L90C  |  428 |  494 |  3.4 /  0.9 |  2.8 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  2.23 | SOL |  +56 |  218 | 10 L90C (+7) | kose | 100/99/97/96
  3.90 | SAG |  -57 |  211 | 9 R90C (+22) | kose | 96/95/98/99
  4.78 | SAG |  -54 |  216 | 8 R90C (+33) | kose | 98/99/97/97
  6.42 | SOL |  +53 |  239 | 7 L90C (+9) | kose | 100/97/97/100
  7.27 | SOL | +127 |  685 | 6 GAP (-93) | duzeltme | 96/94/94/96
  8.27 | SAG |   +7 |   87 | - | kopukken | 100/89/24/11

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 2.23 | Sol | 100 | 99 | Yay | S viraj sonu |
| 2 | 3.90 | Sağ | 99 | 98 | Yay | S viraj 2 |
| 3 | 4.78 | Sağ | 97 | 97 | Yay | S viraj 1 |
| 4 | 6.42 | Sol | 100 | 97 | Yay | kesikli bölümün alt köşesi |
| 5 | 7.27 | Sol | 96 | 94 | Yay | kesikli bölüm |
| 6 | 8.27 | Sağ | 11 | 24 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 2.13 | 2.13 | Sağ | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.17 | 2.17 | Sol | 18 | altı | S viraj sonu | Yeni dönüş yok |
| 2.37 | 2.38 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.42 | 2.42 | Sol | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.83 | 3.83 | Sağ | 45 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.87 | 3.87 | Sağ | 32 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.03 | 4.03 | Sağ | 22 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.69 | 4.70 | Sağ | 20 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.74 | 4.74 | Sağ | 29 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.91 | 4.91 | Sağ | 41 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.96 | 4.96 | Sağ | 37 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 6.34 | 6.35 | Sol | 19 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.38 | 6.38 | Sol | 46 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.57 | 6.57 | Sol | 36 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.62 | 6.62 | Sol | 23 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.19 | 7.22 | Sol | 48 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 7.24 | 7.24 | Sol | 44 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 7.42 | 7.42 | Sağ | 64 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 8.25 | 8.27 | Sağ | 11 | altı | Konum belirsiz | 8.27 sn dönüş başladı (okuma 11), 7° / 87 ms |
| 8.30 | 8.33 | Sol | 14 | altı | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 2.2, 9 R90C 3.9, 8 R90C 4.7, 7 L90C 6.4

Gorseller:
- docs/analiz/pyb3_v46_kosu1/2026-11-27-pyb3-v46-kosu1_kart.png
- docs/analiz/pyb3_v46_kosu1/2026-11-27-pyb3-v46-kosu1_donusler.png
- docs/analiz/pyb3_v46_kosu1/2026-11-27-pyb3-v46-kosu1_genel.png
- docs/analiz/pyb3_v46_kosu1/2026-11-27-pyb3-v46-kosu1_yon.png
- docs/analiz/pyb3_v46_kosu1/2026-11-27-pyb3-v46-kosu1_olay1.png
