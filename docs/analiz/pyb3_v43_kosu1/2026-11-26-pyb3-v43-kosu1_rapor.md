# Kosu analizi: 2026-11-26-pyb3-v43-kosu1

Kaynak: YOGUN bellek kaydi (710 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2552 / 14096 mm ilerledi).
Son durum: DUR. Donus 8 (kose 7, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 1.3 sn. Ani teker komut degisimi 76 (9.3/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (7.55 - 8.17 sn)
Yer: rota 2632 mm: onceki eleman 7 L90C (20 mm geride), sonraki 6 GAP (116 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +111 derece farkli
- olaydan once cizgi: -135 ms robotun SAGINDA 34 mm
- olaydan onceki 11 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -112 ms SOL      D/C/E/F  98  93  96  98  komut    0/ 580  yon    +15 rota     -2 hata  +17  rota  2613 mm
    -100 ms SOL      D/C/E/F  97  93  96  98  komut    0/ 580  yon    +17 rota     -2 hata  +19  rota  2616 mm
     -90 ms SOL      D/C/E/F  97  93  96  98  komut    0/ 580  yon    +19 rota     -2 hata  +21  rota  2620 mm
     -80 ms SOL      D/C/E/F  96  93  96  98  komut    0/ 580  yon    +22 rota     -1 hata  +23  rota  2623 mm
     -69 ms SOL      D/C/E/F  96  94  96  98  komut    0/ 580  yon    +24 rota     -1 hata  +25  rota  2625 mm
     -58 ms SOL      D/C/E/F  96  94  97  98  komut    0/ 580  yon    +26 rota     -1 hata  +27  rota  2628 mm
     -48 ms SOL      D/C/E/F  96  95  97  98  komut    0/ 580  yon    +29 rota     -0 hata  +29  rota  2630 mm
     -35 ms SOL      D/C/E/F  96  95  98  98  komut    0/ 580  yon    +32 rota     +1 hata  +31  rota  2632 mm
     -25 ms SOL      D/C/E/F  96  96  98  98  komut    0/ 580  yon    +35 rota     +3 hata  +31  rota  2632 mm
     -13 ms SOL      D/C/E/F  96  96  99  98  komut    0/ 580  yon    +37 rota     +6 hata  +31  rota  2632 mm
      +0 ms SOL      D/C/E/F  96  97  99  98  komut    0/ 580  yon    +41  (ROTADAN KOPUK)
     +10 ms SOL      D/C/E/F  96  98  99  99  komut    0/ 580  yon    +43  (ROTADAN KOPUK)
     +20 ms SOL      D/C/E/F  96  98  99  99  komut    0/ 580  yon    +46  (ROTADAN KOPUK)
     +31 ms SOL      D/C/E/F  97  98  99  99  komut    0/ 580  yon    +48  (ROTADAN KOPUK)
     +43 ms SOL      D/C/E/F  97  98  99  99  komut    0/ 580  yon    +51  (ROTADAN KOPUK)
     +53 ms SOL      D/C/E/F  98  98  99  99  komut    0/ 580  yon    +54  (ROTADAN KOPUK)
     +63 ms SOL      D/C/E/F  98  98  99  99  komut    0/ 580  yon    +56  (ROTADAN KOPUK)
     +76 ms SOL      D/C/E/F  98  98  98  99  komut    0/ 580  yon    +59  (ROTADAN KOPUK)
     +86 ms SOL      D/C/E/F  98  97  97  99  komut    0/ 580  yon    +62  (ROTADAN KOPUK)
     +97 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 580  yon    +64  (ROTADAN KOPUK)
    +109 ms SOL      D/C/E/F  99  96  97  99  komut    0/ 580  yon    +66  (ROTADAN KOPUK)
    +119 ms SOL      D/C/E/F  99  96  97  99  komut    0/ 580  yon    +69  (ROTADAN KOPUK)
    +130 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 580  yon    +71  (ROTADAN KOPUK)
    +142 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 580  yon    +74  (ROTADAN KOPUK)
    +152 ms SOL      D/C/E/F  99  98  97  99  komut    0/ 580  yon    +76  (ROTADAN KOPUK)
    +163 ms SOL      D/C/E/F  99  98  97  99  komut    0/ 580  yon    +78  (ROTADAN KOPUK)
    +176 ms SOL      D/C/E/F  99  99  98  99  komut    0/ 580  yon    +81  (ROTADAN KOPUK)
    +186 ms SOL      D/C/E/F  99  99  99  99  komut    0/ 580  yon    +84  (ROTADAN KOPUK)
    +197 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 580  yon    +86  (ROTADAN KOPUK)
    +208 ms SOL      D/C/E/F 100  98  99  99  komut    0/ 580  yon    +89  (ROTADAN KOPUK)
    +220 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 580  yon    +92  (ROTADAN KOPUK)
    +231 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 580  yon    +94  (ROTADAN KOPUK)
    +242 ms SOL      D/C/E/F  98  97  99  99  komut    0/ 580  yon    +96  (ROTADAN KOPUK)
    +254 ms SOL      D/C/E/F  98  96  99  99  komut    0/ 580  yon    +99  (ROTADAN KOPUK)
    +264 ms SOL      D/C/E/F  98  95  99  99  komut    0/ 580  yon   +101  (ROTADAN KOPUK)
    +275 ms SOL      D/C/E/F  97  94  99  99  komut    0/ 580  yon   +104  (ROTADAN KOPUK)
    +286 ms SOL      D/C/E/F  97  94  98  99  komut    0/ 580  yon   +106  (ROTADAN KOPUK)
    +296 ms SOL      D/C/E/F  97  93  98  99  komut    0/ 580  yon   +108  (ROTADAN KOPUK)
    +300 ms SOL      D/C/E/F  96  93  97  99  komut    0/ 580  yon   +109  (ROTADAN KOPUK)
    +310 ms SOL_BIT  D/C/E/F  96  93  97  99  komut  480/ 140  yon   +112  (ROTADAN KOPUK)
    +321 ms T        D/C/E/F  96  93  97  99  komut  870/ 170  yon   +114  (ROTADAN KOPUK)
    +346 ms T        D/C/E/F  96  93  97  99  komut  900/ 200  yon   +116  (ROTADAN KOPUK)
    +356 ms T        D/C/E/F  96  94  97  99  komut  920/ 220  yon   +121  (ROTADAN KOPUK)
    +367 ms T        D/C/E/F  96  94  96  99  komut  906/ 293  yon   +123  (ROTADAN KOPUK)
    +377 ms T        D/C/E/F  95  95  97  99  komut  859/ 380  yon   +124  (ROTADAN KOPUK)
    +387 ms T        D/C/E/F  96  96  97  99  komut  784/ 455  yon   +125  (ROTADAN KOPUK)
    +398 ms T        D/C/E/F  96  98  98  99  komut  694/ 545  yon   +126  (ROTADAN KOPUK)
    +409 ms T        D/C/E/F  97  98  98  99  komut  647/ 592  yon   +126  (ROTADAN KOPUK)
    +419 ms T        D/C/E/F  97  98  98  99  komut  615/ 624  yon   +126  (ROTADAN KOPUK)
    +430 ms T        D/C/E/F  97  98  98  99  komut  589/ 650  yon   +126  (ROTADAN KOPUK)
    +441 ms T        D/C/E/F  98  99  98  99  komut  492/ 747  yon   +126  (ROTADAN KOPUK)
    +453 ms T        D/C/E/F  98  99  98  99  komut  567/ 672  yon   +125  (ROTADAN KOPUK)
    +464 ms T        D/C/E/F  99  98  98  99  komut  644/ 595  yon   +125  (ROTADAN KOPUK)
    +475 ms T        D/C/E/F  99  98  98  99  komut  666/ 573  yon   +125  (ROTADAN KOPUK)
    +485 ms T        D/C/E/F  99  98  97  99  komut  579/ 660  yon   +125  (ROTADAN KOPUK)
    +496 ms T        D/C/E/F  84  97  97  98  komut  613/ 626  yon   +125  (ROTADAN KOPUK)
    +509 ms T        D/C/E/F  52  96  89  97  komut  295/ 944  yon   +125  (ROTADAN KOPUK)
    +521 ms T        D/C/E/F  18  80  59  74  komut  177/ 860  yon   +125  (ROTADAN KOPUK)
    +526 ms K        D/C/E/F   9  60  59  40  komut  337/ 700  yon   +125  (ROTADAN KOPUK)
    +538 ms K        D/C/E/F   2  33   4  16  komut  620/ 620  yon   +125  (ROTADAN KOPUK)
    +548 ms K        D/C/E/F   0  12   0   3  komut  620/ 620  yon   +127  (ROTADAN KOPUK)
    +558 ms K        D/C/E/F   0   0   0   1  komut  620/ 620  yon   +128  (ROTADAN KOPUK)
    +568 ms K        D/C/E/F   1   0   0   0  komut  620/ 620  yon   +130  (ROTADAN KOPUK)
    +578 ms K        D/C/E/F   9   0   0   0  komut  620/ 620  yon   +131  (ROTADAN KOPUK)
    +588 ms K        D/C/E/F   8   0   0   0  komut  620/ 620  yon   +131  (ROTADAN KOPUK)
    +598 ms K        D/C/E/F   0   0   0   0  komut  620/ 620  yon   +131  (ROTADAN KOPUK)
    +608 ms K        D/C/E/F   0   0   0   0  komut  620/ 620  yon   +130  (ROTADAN KOPUK)
    +618 ms K        D/C/E/F   0   0   0   0  komut  620/ 620  yon   +130  (ROTADAN KOPUK)
    +622 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   +130  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  495 | 22.7 /  7.3 |  6.6 | 3 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  496 | 22.1 /  6.5 |  8.8 | 3 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.73 | SOL |  +44 |  130 | 10 L90C (+9) | kose | 87/96/97/99
  2.20 | SOL |  +11 |   55 | 10 L90C (+119) | kose | 94/98/95/96
  3.72 | SAG |  -52 |  158 | 9 R90C (+19) | kose | 95/95/98/85
  4.20 | SAG |  -15 |   50 | 9 R90C (+119) | kose | 96/97/86/100
  4.36 | SOL |  +11 |   54 | 8 R90C (-124) | ters_kipirti | 100/99/97/99
  5.03 | SAG |  -49 |  149 | 8 R90C (+42) | kose | 99/99/99/98
  6.78 | SOL |  +39 |  171 | 7 L90C (+16) | kose | 97/94/96/99
  7.31 | SOL | +128 |  549 | 7 L90C (+134) | kose | 100/99/97/97

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 8 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.73 | Sol | 87 | 96 | Yay | S viraj sonu |
| 2 | 2.20 | Sol | 94 | 98 | Yay | S viraj sonu |
| 3 | 3.72 | Sağ | 85 | 98 | Yay | S viraj 2 |
| 4 | 4.20 | Sağ | 100 | 86 | Yay | S viraj 2 |
| 5 | 4.36 | Sol | 100 | 99 | Yay | S viraj 1 |
| 6 | 5.03 | Sağ | 98 | 99 | Yay | S viraj 1 |
| 7 | 6.78 | Sol | 97 | 94 | Yay | kesikli bölümün alt köşesi |
| 8 | 7.31 | Sol | 100 | 99 | Yay | kesikli bölümün alt köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.65 | 1.65 | Sol | 52 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.68 | 1.68 | Sol | 55 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.71 | 1.71 | Sol | 35 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.80 | 1.81 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.84 | 1.84 | Sol | 55 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.91 | 1.95 | Sol | 57 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.09 | 2.19 | Sol | 33 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.47 | 2.54 | Sol | 48 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.72 | 3.72 | Sağ | 14 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.08 | 4.08 | Sağ | 62 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.17 | 4.19 | Sağ | 15 | altı | S viraj 1 | Yeni dönüş yok |
| 4.32 | 4.32 | Sol | 61 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 4.34 | 4.36 | Sol | 15 | altı | S viraj 1 | Yeni dönüş yok |
| 4.96 | 4.96 | Sağ | 45 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.00 | 5.01 | Sağ | 17 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.16 | 5.16 | Sağ | 13 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 6.74 | 6.74 | Sol | 27 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.76 | 6.76 | Sol | 10 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.89 | 6.89 | Sol | 50 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.93 | 6.93 | Sol | 50 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.11 | 7.11 | Sol | 15 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.25 | 7.25 | Sol | 62 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.38 | 7.38 | Sağ | 27 | altı | kesikli bölüm | Yeni dönüş yok |
| 7.41 | 7.41 | Sağ | 29 | altı | kesikli bölüm | Yeni dönüş yok |
| 8.05 | 8.07 | Sol | 9 | altı | Konum belirsiz | Kavşak |
| 8.07 | 8.08 | Sağ | 16 | altı | Konum belirsiz | Kavşak |
| 8.12 | 8.13 | Sol | 8 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.7, 9 R90C 3.5, 8 R90C 4.9, 7 L90C 6.6

Gorseller:
- docs/analiz/pyb3_v43_kosu1/pyb3_v43_kosu1/2026-11-26-pyb3-v43-kosu1_kart.png
- docs/analiz/pyb3_v43_kosu1/pyb3_v43_kosu1/2026-11-26-pyb3-v43-kosu1_donusler.png
- docs/analiz/pyb3_v43_kosu1/pyb3_v43_kosu1/2026-11-26-pyb3-v43-kosu1_genel.png
- docs/analiz/pyb3_v43_kosu1/pyb3_v43_kosu1/2026-11-26-pyb3-v43-kosu1_yon.png
- docs/analiz/pyb3_v43_kosu1/pyb3_v43_kosu1/2026-11-26-pyb3-v43-kosu1_olay1.png
