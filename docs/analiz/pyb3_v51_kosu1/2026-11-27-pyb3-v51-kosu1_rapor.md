# Kosu analizi: 2026-11-27-pyb3-v51-kosu1

Kaynak: YOGUN bellek kaydi (762 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2448 / 14096 mm ilerledi).
Son durum: DUR. Donus 10 (kose 8, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 2.0 sn. Ani teker komut degisimi 16 (1.8/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (7.70 - 8.70 sn)
Yer: rota 2616 mm: onceki eleman 7 L90C (4 mm geride), sonraki 6 GAP (132 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +103 derece farkli
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -108 ms SOL      D/C/E/F  97  96  95  97  komut   35/ 569  yon     +1 rota     -6 hata   +6  rota  2596 mm
     -96 ms SOL      D/C/E/F  98  98  95  98  komut   35/ 569  yon    +10 rota     -4 hata  +14  rota  2603 mm
     -86 ms SOL      D/C/E/F  98  98  95  97  komut   35/ 569  yon    +13 rota     -3 hata  +16  rota  2605 mm
     -74 ms SOL      D/C/E/F  98  99  96  97  komut   35/ 569  yon    +16 rota     -3 hata  +20  rota  2608 mm
     -63 ms SOL      D/C/E/F  99  99  96  98  komut   35/ 569  yon    +20 rota     -2 hata  +23  rota  2610 mm
     -52 ms SOL      D/C/E/F  99  99  97  96  komut   35/ 569  yon    +24 rota     -1 hata  +24  rota  2611 mm
     -41 ms SOL      D/C/E/F  99  99  97  97  komut   35/ 569  yon    +28 rota     -2 hata  +29  rota  2614 mm
     -31 ms SOL      D/C/E/F 100  99  97  97  komut   35/ 569  yon    +31 rota     -2 hata  +32  rota  2616 mm
     -21 ms SOL      D/C/E/F 100  99  97  97  komut   35/ 569  yon    +34 rota     +1 hata  +32  rota  2616 mm
     -11 ms SOL      D/C/E/F 100  99  97  97  komut   35/ 569  yon    +37 rota     +4 hata  +32  rota  2616 mm
      +0 ms SOL      D/C/E/F 100  99  97  97  komut   35/ 569  yon    +40  (ROTADAN KOPUK)
     +11 ms SOL      D/C/E/F  99  99  97  97  komut   35/ 569  yon    +42  (ROTADAN KOPUK)
     +22 ms SOL      D/C/E/F  99  98  97  97  komut   35/ 569  yon    +45  (ROTADAN KOPUK)
     +32 ms SOL      D/C/E/F  99  98  97  97  komut   35/ 569  yon    +47  (ROTADAN KOPUK)
     +42 ms SOL      D/C/E/F  99  97  96  97  komut   35/ 569  yon    +49  (ROTADAN KOPUK)
     +52 ms SOL      D/C/E/F  99  96  96  97  komut   35/ 569  yon    +51  (ROTADAN KOPUK)
     +62 ms SOL      D/C/E/F  99  96  96  97  komut   35/ 569  yon    +53  (ROTADAN KOPUK)
     +72 ms SOL      D/C/E/F  99  96  95  97  komut   35/ 569  yon    +55  (ROTADAN KOPUK)
     +82 ms SOL      D/C/E/F  99  96  95  97  komut   35/ 569  yon    +57  (ROTADAN KOPUK)
     +92 ms SOL      D/C/E/F  99  95  95  97  komut   35/ 569  yon    +59  (ROTADAN KOPUK)
    +102 ms SOL      D/C/E/F  99  95  95  97  komut   35/ 569  yon    +62  (ROTADAN KOPUK)
    +113 ms SOL      D/C/E/F  98  95  95  97  komut   35/ 569  yon    +64  (ROTADAN KOPUK)
    +124 ms SOL      D/C/E/F  98  95  96  97  komut   35/ 569  yon    +66  (ROTADAN KOPUK)
    +134 ms SOL      D/C/E/F  98  95  96  97  komut   35/ 569  yon    +68  (ROTADAN KOPUK)
    +144 ms SOL      D/C/E/F  97  96  97  97  komut   35/ 569  yon    +70  (ROTADAN KOPUK)
    +154 ms SOL      D/C/E/F  97  96  97  97  komut   35/ 569  yon    +73  (ROTADAN KOPUK)
    +165 ms SOL      D/C/E/F  97  96  98  97  komut   35/ 569  yon    +75  (ROTADAN KOPUK)
    +175 ms SOL      D/C/E/F  96  96  98  97  komut   35/ 569  yon    +78  (ROTADAN KOPUK)
    +185 ms SOL      D/C/E/F  96  96  98  98  komut   35/ 569  yon    +80  (ROTADAN KOPUK)
    +195 ms SOL_BIT  D/C/E/F  96  96  98  98  komut  427/ 427  yon    +83  (ROTADAN KOPUK)
    +206 ms T        D/C/E/F  96  96  98  98  komut  427/ 427  yon    +85  (ROTADAN KOPUK)
    +219 ms T        D/C/E/F  96  96  99  98  komut  427/ 427  yon    +88  (ROTADAN KOPUK)
    +229 ms T        D/C/E/F  96  96  99  98  komut  427/ 427  yon    +91  (ROTADAN KOPUK)
    +242 ms T        D/C/E/F  96  96  99  98  komut  427/ 427  yon    +94  (ROTADAN KOPUK)
    +255 ms T        D/C/E/F  96  96  98  98  komut  427/ 427  yon    +97  (ROTADAN KOPUK)
    +265 ms T        D/C/E/F  96  95  97  98  komut  427/ 427  yon    +99  (ROTADAN KOPUK)
    +275 ms T        D/C/E/F  96  95  97  98  komut  427/ 427  yon   +101  (ROTADAN KOPUK)
    +286 ms T        D/C/E/F  97  95  97  98  komut  427/ 427  yon   +102  (ROTADAN KOPUK)
    +296 ms T        D/C/E/F  98  96  97  98  komut  427/ 427  yon   +104  (ROTADAN KOPUK)
    +306 ms T        D/C/E/F  98  96  97  98  komut  427/ 427  yon   +105  (ROTADAN KOPUK)
    +319 ms T        D/C/E/F  98  97  97  98  komut  427/ 427  yon   +106  (ROTADAN KOPUK)
    +329 ms T        D/C/E/F  99  98  97  99  komut  427/ 427  yon   +107  (ROTADAN KOPUK)
    +339 ms T        D/C/E/F  99  98  97  99  komut  427/ 427  yon   +108  (ROTADAN KOPUK)
    +349 ms T        D/C/E/F 100  98  97  99  komut  427/ 427  yon   +109  (ROTADAN KOPUK)
    +359 ms T        D/C/E/F 100  99  98  99  komut  427/ 427  yon   +109  (ROTADAN KOPUK)
    +369 ms T        D/C/E/F 100  99  99  99  komut  427/ 427  yon   +110  (ROTADAN KOPUK)
    +381 ms T        D/C/E/F 100  99  99  99  komut  427/ 427  yon   +110  (ROTADAN KOPUK)
    +391 ms T        D/C/E/F 100  99  99  99  komut  427/ 427  yon   +111  (ROTADAN KOPUK)
    +401 ms T        D/C/E/F 100  99  99  99  komut  427/ 427  yon   +111  (ROTADAN KOPUK)
    +411 ms T        D/C/E/F 100  99  99  99  komut  427/ 427  yon   +111  (ROTADAN KOPUK)
    +422 ms T        D/C/E/F 100  99  99  99  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +435 ms T        D/C/E/F 100  99  99 100  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +447 ms T        D/C/E/F 100  97  99  99  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +457 ms T        D/C/E/F 100  96  99 100  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +467 ms T        D/C/E/F  99  96  99 100  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +479 ms T        D/C/E/F  99  95  98  99  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +490 ms T        D/C/E/F  99  95  98  99  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +500 ms T        D/C/E/F  98  94  97  99  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +511 ms T        D/C/E/F  98  94  97  99  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +522 ms T        D/C/E/F  97  94  97  99  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +535 ms T        D/C/E/F  97  94  97  99  komut  427/ 427  yon   +113  (ROTADAN KOPUK)
    +545 ms T        D/C/E/F  96  94  97  99  komut  427/ 427  yon   +112  (ROTADAN KOPUK)
    +557 ms T        D/C/E/F  96  94  97  99  komut  427/ 427  yon   +111  (ROTADAN KOPUK)
    +570 ms T        D/C/E/F  95  95  98  99  komut  427/ 427  yon   +110  (ROTADAN KOPUK)
    +582 ms T        D/C/E/F  95  95  98  99  komut  427/ 427  yon   +108  (ROTADAN KOPUK)
    +595 ms T        D/C/E/F  95  96  99  99  komut  427/ 427  yon   +106  (ROTADAN KOPUK)
    +607 ms T        D/C/E/F  95  96  99  99  komut  427/ 427  yon   +104  (ROTADAN KOPUK)
    +618 ms T        D/C/E/F  96  96  99  99  komut  427/ 427  yon   +102  (ROTADAN KOPUK)
    +628 ms T        D/C/E/F  96  97  99  99  komut  427/ 427  yon   +100  (ROTADAN KOPUK)
    +638 ms T        D/C/E/F  96  97  99  99  komut  427/ 427  yon    +99  (ROTADAN KOPUK)
    +649 ms T        D/C/E/F  96  97  99  99  komut  427/ 427  yon    +98  (ROTADAN KOPUK)
    +660 ms T        D/C/E/F  97  97  99  99  komut  427/ 427  yon    +96  (ROTADAN KOPUK)
    +670 ms T        D/C/E/F  97  97  98  99  komut  427/ 427  yon    +95  (ROTADAN KOPUK)
    +680 ms T        D/C/E/F  97  96  98  99  komut  427/ 427  yon    +94  (ROTADAN KOPUK)
    +690 ms T        D/C/E/F  98  96  97  99  komut  427/ 427  yon    +94  (ROTADAN KOPUK)
    +703 ms T        D/C/E/F  98  96  96  99  komut  427/ 427  yon    +93  (ROTADAN KOPUK)
    +713 ms T        D/C/E/F  98  96  95  99  komut  427/ 427  yon    +92  (ROTADAN KOPUK)
    +723 ms T        D/C/E/F  99  96  95  99  komut  427/ 427  yon    +91  (ROTADAN KOPUK)
    +735 ms T        D/C/E/F  99  96  95  99  komut  427/ 427  yon    +90  (ROTADAN KOPUK)
    +746 ms T        D/C/E/F  99  97  95  99  komut  427/ 427  yon    +89  (ROTADAN KOPUK)
    +756 ms T        D/C/E/F  99  98  95  99  komut  427/ 427  yon    +88  (ROTADAN KOPUK)
    +766 ms T        D/C/E/F  99  98  95  99  komut  427/ 427  yon    +88  (ROTADAN KOPUK)
    +778 ms T        D/C/E/F  99  99  96  99  komut  427/ 427  yon    +87  (ROTADAN KOPUK)
    +788 ms T        D/C/E/F  99  99  96  99  komut  427/ 427  yon    +86  (ROTADAN KOPUK)
    +798 ms T        D/C/E/F  99  99  97  99  komut  427/ 427  yon    +85  (ROTADAN KOPUK)
    +808 ms T        D/C/E/F  99  99  97  99  komut  427/ 427  yon    +85  (ROTADAN KOPUK)
    +819 ms T        D/C/E/F  99  99  97  99  komut  427/ 427  yon    +84  (ROTADAN KOPUK)
    +829 ms T        D/C/E/F  99  98  97  98  komut  427/ 427  yon    +84  (ROTADAN KOPUK)
    +842 ms T        D/C/E/F  99  98  97  98  komut  427/ 427  yon    +85  (ROTADAN KOPUK)
    +854 ms T        D/C/E/F  99  96  97  98  komut  427/ 427  yon    +86  (ROTADAN KOPUK)
    +866 ms T        D/C/E/F  98  95  97  98  komut  427/ 427  yon    +87  (ROTADAN KOPUK)
    +876 ms T        D/C/E/F  98  94  96  98  komut  427/ 427  yon    +89  (ROTADAN KOPUK)
    +886 ms T        D/C/E/F  97  92  95  72  komut  427/ 427  yon    +90  (ROTADAN KOPUK)
    +896 ms T        D/C/E/F  95  79  77  53  komut  427/ 427  yon    +91  (ROTADAN KOPUK)
    +907 ms T        D/C/E/F  77  57  55  37  komut  427/ 427  yon    +92  (ROTADAN KOPUK)
    +918 ms T        D/C/E/F  58  37  35  23  komut  607/ 342  yon    +93  (ROTADAN KOPUK)
    +930 ms K        D/C/E/F  24  19   5  12  komut  534/ 534  yon    +94  (ROTADAN KOPUK)
    +941 ms K        D/C/E/F  12   0   0   4  komut  534/ 534  yon    +94  (ROTADAN KOPUK)
    +951 ms K        D/C/E/F   1   0   0   0  komut  534/ 534  yon    +94  (ROTADAN KOPUK)
    +961 ms K        D/C/E/F   0   0   0   0  komut  534/ 534  yon    +94  (ROTADAN KOPUK)
    +988 ms T        D/C/E/F   0   0   0   0  komut  481/ 515  yon    +94  (ROTADAN KOPUK)
   +1000 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon    +94  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  471 |  9.6 /  2.3 |  3.3 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  482 |  3.8 /  1.4 |  6.6 | 2 |  98% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.74 | SOL |  +52 |  248 | 10 L90C (-15) | kose | 4/99/98/97
  2.32 | SOL |  +20 |  141 | 10 L90C (+120) | kose | 20/99/98/100
  2.63 | SAG |  -18 |  115 | 10 L90C (+184) | ters_kipirti | 95/96/96/20
  3.84 | SAG |  -54 |  253 | 9 R90C (+0) | kose | 99/99/99/17
  4.48 | SAG |  -20 |  154 | 8 R90C (-132) | kose | 96/96/99/27
  4.79 | SOL |  +15 |   76 | 8 R90C (-38) | ters_kipirti | 0/96/98/99
  5.02 | SAG |  -17 |   68 | 8 R90C (+16) | kose | 99/96/95/0
  5.28 | SAG |  -32 |  197 | 8 R90C (+68) | kose | 96/97/5/23
  6.88 | SOL |  +53 |  265 | 7 L90C (-18) | kose | 4/99/100/100
  7.42 | SOL | +108 |  481 | 7 L90C (+120) | kose | 32/99/95/98

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 10 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.74 | Sol | 4 | 99 | Yay | S viraj sonu |
| 2 | 2.32 | Sol | 20 | 99 | Yay | S viraj sonu |
| 3 | 2.63 | Sağ | 20 | 96 | Yay | S viraj sonu |
| 4 | 3.84 | Sağ | 17 | 99 | Yay | S viraj 2 |
| 5 | 4.48 | Sağ | 27 | 99 | Yay | S viraj 1 |
| 6 | 4.79 | Sol | 0 | 96 | Yay | S viraj 1 |
| 7 | 5.02 | Sağ | 0 | 95 | Yay | S viraj 1 |
| 8 | 5.28 | Sağ | 23 | 5 | Keskin | S viraj 1 |
| 9 | 6.88 | Sol | 4 | 99 | Yay | kesikli bölümün alt köşesi |
| 10 | 7.42 | Sol | 32 | 99 | Yay | kesikli bölümün alt köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.69 | 1.69 | Sağ | 57 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.77 | 1.77 | Sol | 40 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.93 | 1.93 | Sol | 39 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.97 | 1.98 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.29 | 2.32 | Sol | 20 | altı | S viraj sonu | 2.32 sn dönüş başladı (okuma 20), 20° / 141 ms |
| 2.41 | 2.41 | Sol | 23 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.54 | 2.54 | Sağ | 21 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 2.59 | 2.63 | Sağ | 20 | altı | S viraj sonu | 2.63 sn dönüş başladı (okuma 20), 18° / 115 ms |
| 2.69 | 2.69 | Sağ | 39 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.84 | 3.84 | Sağ | 17 | altı | S viraj 2 | 3.84 sn dönüş başladı (okuma 17), 54° / 253 ms |
| 3.89 | 3.89 | Sağ | 49 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.03 | 4.03 | Sağ | 53 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.07 | 4.07 | Sağ | 18 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.47 | 4.48 | Sağ | 27 | altı | S viraj 1 | 4.48 sn dönüş başladı (okuma 27), 20° / 154 ms |
| 4.59 | 4.59 | Sağ | 39 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 4.71 | 4.72 | Sol | 10 | altı | S viraj 1 | Yeni dönüş yok |
| 4.82 | 4.82 | Sol | 42 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 4.95 | 4.95 | Sağ | 10 | altı | S viraj 1 | Yeni dönüş yok |
| 5.08 | 5.08 | Sağ | 23 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.27 | 5.28 | Sağ | 23 | altı | S viraj 1 | 5.28 sn dönüş başladı (okuma 23), 32° / 197 ms |
| 5.34 | 5.34 | Sağ | 65 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.41 | 5.41 | Sağ | 43 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.45 | 5.45 | Sağ | 43 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.87 | 6.87 | Sol | 42 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.91 | 6.92 | Sol | 16 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 7.06 | 7.07 | Sol | 24 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.11 | 7.11 | Sol | 23 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.39 | 7.44 | Sol | 20 | altı | kesikli bölümün alt köşesi | 7.42 sn dönüş başladı (okuma 32), 108° / 481 ms |
| 8.59 | 8.63 | Sağ | 12 | altı | Konum belirsiz | Kavşak |
| 8.62 | 8.64 | Sol | 12 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.8, 8 R90C 5.0, 7 L90C 6.9

Gorseller:
- docs/analiz/pyb3_v51_kosu1/2026-11-27-pyb3-v51-kosu1_kart.png
- docs/analiz/pyb3_v51_kosu1/2026-11-27-pyb3-v51-kosu1_donusler.png
- docs/analiz/pyb3_v51_kosu1/2026-11-27-pyb3-v51-kosu1_genel.png
- docs/analiz/pyb3_v51_kosu1/2026-11-27-pyb3-v51-kosu1_yon.png
- docs/analiz/pyb3_v51_kosu1/2026-11-27-pyb3-v51-kosu1_olay1.png
