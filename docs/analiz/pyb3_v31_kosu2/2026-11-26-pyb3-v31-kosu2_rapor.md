# Kosu analizi: 2026-11-26-pyb3-v31-kosu2

Kaynak: YOGUN bellek kaydi (832 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 9.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 19.
Hizalama: robot ve rota yonu arasinda ortalama 5.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2709 / 14096 mm ilerledi).
Son durum: DUR. Donus 15 (kose 14, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 2.6 sn. Ani teker komut degisimi 70 (7.5/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (7.99 - 8.73 sn)
Yer: rota 2568 mm: onceki eleman 8 R90C (564 mm geride), sonraki 6 GAP (180 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -69 ms robotun SAGINDA 12 mm, -57 ms robotun SAGINDA 12 mm, -33 ms robotun SOLUNDA 12 mm, -22 ms robotun SOLUNDA 12 mm, -10 ms robotun SOLUNDA 12 mm
- olaydan onceki 4 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -116 ms T        D/C/E/F  98  98  66  99  komut  950/-700  yon    -11 rota    -19 hata   +9  rota  2561 mm
    -104 ms T        D/C/E/F  98  98  23  99  komut  875/ 285  yon     -9 rota    -17 hata   +9  rota  2562 mm
     -91 ms T        D/C/E/F  99  99   5 100  komut  823/ 406  yon     -8 rota    -16 hata   +8  rota  2566 mm
     -81 ms T        D/C/E/F  99  99  14 100  komut  708/ 591  yon     -8 rota    -16 hata   +8  rota  2568 mm
     -69 ms T        D/C/E/F  99  99  36 100  komut  685/ 684  yon     -9 rota    -16 hata   +7  rota  2568 mm
     -57 ms T        D/C/E/F  99  99  71 100  komut  449/ 950  yon    -10 rota    -16 hata   +6  rota  2568 mm
     -45 ms T        D/C/E/F  99  99  99 100  komut  337/1000  yon    -12 rota    -16 hata   +4  rota  2568 mm
     -33 ms T        D/C/E/F 100  17 100 100  komut  369/1000  yon    -14 rota    -16 hata   +2  rota  2568 mm
     -22 ms T        D/C/E/F  99   1  99  99  komut  306/1000  yon    -16 rota    -16 hata   +0  rota  2568 mm
     -10 ms T        D/C/E/F  99   1  99  99  komut  342/1000  yon    -17 rota    -16 hata   -1  rota  2568 mm
      +0 ms T        D/C/E/F  99   5  99  99  komut  366/1000  yon    -18 rota    -16 hata   -2  rota  2568 mm
     +10 ms T        D/C/E/F  99  21  99  99  komut  411/ 988  yon    -19 rota    -16 hata   -3  rota  2568 mm
     +23 ms T        D/C/E/F 100  43  99  99  komut  554/ 845  yon    -19 rota    -16 hata   -3  rota  2568 mm
     +34 ms T        D/C/E/F  99  82  99  99  komut  679/ 720  yon    -20 rota    -16 hata   -3  rota  2568 mm
     +56 ms T        D/C/E/F  99  82  99  99  komut  698/ 701  yon    -20 rota    -16 hata   -3  rota  2568 mm
     +67 ms T        D/C/E/F  65  95  97  99  komut  741/ 658  yon    -19 rota    -16 hata   -3  rota  2568 mm
     +78 ms T        D/C/E/F  68  95  96  99  komut  736/ 663  yon    -19 rota    -16 hata   -3  rota  2568 mm
     +89 ms T        D/C/E/F  93  94  95  99  komut  766/ 633  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +100 ms T        D/C/E/F  96  92  95  99  komut  755/ 644  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +113 ms T        D/C/E/F  96  92  95  99  komut  735/ 664  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +125 ms T        D/C/E/F  96  93  95  99  komut  702/ 697  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +135 ms T        D/C/E/F  95  94  95  99  komut  705/ 694  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +147 ms T        D/C/E/F  95  94  96  99  komut  697/ 702  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +160 ms T        D/C/E/F  95  95  97  99  komut  651/ 748  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +172 ms T        D/C/E/F  95  96  97  99  komut  693/ 706  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +183 ms T        D/C/E/F  95  96  97  99  komut  683/ 716  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +193 ms T        D/C/E/F  95  97  97  99  komut  707/ 692  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +205 ms T        D/C/E/F  83  97  97  99  komut  687/ 712  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +215 ms T        D/C/E/F  96  97  97  98  komut  701/ 698  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +227 ms T        D/C/E/F  96  97  97  98  komut  714/ 685  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +239 ms T        D/C/E/F  97  97  97  98  komut  715/ 684  yon    -18 rota    -16 hata   -1  rota  2568 mm
    +252 ms T        D/C/E/F  97  97  96  98  komut  693/ 706  yon    -18 rota    -16 hata   -1  rota  2568 mm
    +265 ms T        D/C/E/F  98  97  95  98  komut  706/ 693  yon    -18 rota    -16 hata   -1  rota  2568 mm
    +275 ms T        D/C/E/F  98  96  95  98  komut  689/ 710  yon    -18 rota    -16 hata   -1  rota  2568 mm
    +287 ms T        D/C/E/F  99  97  94  98  komut  683/ 716  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +298 ms T        D/C/E/F  99  96  94  98  komut  680/ 719  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +310 ms T        D/C/E/F  99  96  94  98  komut  674/ 725  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +322 ms T        D/C/E/F  99  97  93  98  komut  694/ 705  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +332 ms T        D/C/E/F  99  98  93  98  komut  687/ 712  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +343 ms T        D/C/E/F  99  98  94  98  komut  700/ 699  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +355 ms T        D/C/E/F  99  98  94  97  komut  725/ 674  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +366 ms T        D/C/E/F  99  99  94  97  komut  687/ 712  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +377 ms T        D/C/E/F  99  99  95  97  komut  743/ 656  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +387 ms T        D/C/E/F  99  99  95  97  komut  725/ 674  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +400 ms T        D/C/E/F  99  98  96  97  komut  706/ 693  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +412 ms T        D/C/E/F  99  97  96  96  komut  711/ 688  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +423 ms T        D/C/E/F  99  97  96  96  komut  696/ 703  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +436 ms T        D/C/E/F  99  96  96  96  komut  700/ 699  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +447 ms T        D/C/E/F  98  95  96  96  komut  685/ 714  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +460 ms T        D/C/E/F  97  93  95  96  komut  681/ 718  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +472 ms T        D/C/E/F  97  93  95  96  komut  684/ 715  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +484 ms T        D/C/E/F  96  92  94  96  komut  680/ 719  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +495 ms T        D/C/E/F  96  92  93  96  komut  675/ 724  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +508 ms T        D/C/E/F  96  93  94  96  komut  700/ 699  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +520 ms T        D/C/E/F  96  92  93  96  komut  720/ 679  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +532 ms T        D/C/E/F  96  93  93  96  komut  721/ 678  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +544 ms T        D/C/E/F  96  94  94  96  komut  722/ 677  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +556 ms T        D/C/E/F  96  94  93  96  komut  965/ 434  yon    -17 rota    -16 hata   -1  rota  2568 mm
    +568 ms T        D/C/E/F  95  95  94  96  komut  862/ 537  yon    -16 rota    -16 hata   +0  rota  2568 mm
    +580 ms T        D/C/E/F  95  96  94  96  komut  816/ 583  yon    -15 rota    -16 hata   +1  rota  2568 mm
    +592 ms T        D/C/E/F  95  97  95  96  komut  881/ 518  yon    -14 rota    -16 hata   +2  rota  2568 mm
    +602 ms T        D/C/E/F  96  97  96  96  komut  800/ 599  yon    -14 rota    -16 hata   +2  rota  2568 mm
    +614 ms T        D/C/E/F  96  98  95  91  komut  638/ 761  yon    -13 rota    -16 hata   +3  rota  2568 mm
    +627 ms T        D/C/E/F  96  98  95  76  komut  763/ 636  yon    -14 rota    -16 hata   +3  rota  2568 mm
    +640 ms T        D/C/E/F  62  71  51  52  komut  662/ 737  yon    -14 rota    -16 hata   +2  rota  2568 mm
    +644 ms SAG_BAS  D/C/E/F  62  71  51  33  komut  620/-1000  yon    -14 rota    -16 hata   +2  rota  2568 mm
    +650 ms SAG_BIT  D/C/E/F  50  57  39  33  komut  680/ 680  yon    -14 rota    -16 hata   +2  rota  2568 mm
    +660 ms T        D/C/E/F  43  46  27  16  komut  549/ 850  yon    -15 rota    -16 hata   +1  rota  2568 mm
    +672 ms T        D/C/E/F  42  37  19  14  komut  512/ 887  yon    -16 rota    -16 hata   -0  rota  2568 mm
    +683 ms T        D/C/E/F  41  31  13  12  komut  450/ 950  yon    -18 rota    -16 hata   -2  rota  2568 mm
    +693 ms T        D/C/E/F  38  26   8  25  komut  415/ 984  yon    -19 rota    -16 hata   -3  rota  2568 mm
    +704 ms T        D/C/E/F  39  27   7  66  komut  399/1000  yon    -21 rota    -17 hata   -5  rota  2568 mm
    +716 ms T        D/C/E/F  40  27   8  98  komut  353/1000  yon    -23 rota    -16 hata   -6  rota  2568 mm
    +728 ms T        D/C/E/F  31  15   6  70  komut  405/ 994  yon    -24 rota    -16 hata   -8  rota  2568 mm
    +737 ms SOL_BAS  D/C/E/F  30  13   3  61  komut -1000/ 620  yon    -25 rota    -16 hata   -9  rota  2568 mm
    +748 ms SOL      D/C/E/F  31  17   8  68  komut -1000/ 620  yon    -26 rota    -15 hata  -12  rota  2571 mm
    +758 ms SOL      D/C/E/F  32  21  26  72  komut -1000/ 620  yon    -28 rota    -13 hata  -15  rota  2576 mm
    +768 ms SOL      D/C/E/F  31  22  54  65  komut -1000/ 620  yon    -28 rota    -11 hata  -17  rota  2579 mm
    +778 ms SOL      D/C/E/F  31  24  83  56  komut    0/ 620  yon    -29 rota    -11 hata  -18  rota  2581 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  594 | 20.1 /  6.5 |  6.6 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  632 | 20.5 /  6.5 |  6.8 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.65 | SOL |  +55 |  232 | 10 L90C (-14) | kose | 6/99/100/100
  2.05 | SOL |  +19 |  148 | 10 L90C (+104) | kose | 28/98/95/97
  2.54 | SOL |  +15 |  125 | 10 L90C (+144) | kose | 29/97/98/97
  3.53 | SAG |  -43 |  244 | 9 R90C (-27) | kose | 98/97/98/3
  3.91 | SAG |  -20 |  170 | 9 R90C (+80) | kose | 98/95/98/3
  4.26 | SAG |  -21 |  166 | 9 R90C (+112) | kose | 99/95/97/22
  4.76 | SAG |  -17 |  127 | 8 R90C (-124) | kose | 95/94/96/29
  5.14 | SAG |  -43 |  195 | 8 R90C (+19) | kose | 95/92/88/31
  5.52 | SAG |  -22 |  155 | 8 R90C (+108) | kose | 95/93/97/18
  5.88 | SAG |  -16 |  135 | 8 R90C (+132) | kose | 95/95/98/14
  6.97 | SOL |  +32 |  183 | 7 L90C (-26) | kose | 25/96/97/98
  7.32 | SOL |  +26 |  199 | 7 L90C (+48) | kose | 11/98/95/96
  7.67 | SOL |  +18 |  153 | 7 L90C (+96) | kose | 9/83/96/98
  8.63 | SAG |   -0 |    6 | 7 L90C (+136) | ters_kipirti | 62/71/51/33
  8.73 | SOL |  +59 |  389 | 7 L90C (+136) | kose | 30/13/3/61

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 15 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.65 | Sol | 6 | 99 | Yay | S viraj sonu |
| 2 | 2.05 | Sol | 28 | 98 | Yay | S viraj sonu |
| 3 | 2.54 | Sol | 29 | 97 | Yay | S viraj sonu |
| 4 | 3.53 | Sağ | 3 | 98 | Yay | S viraj 2 |
| 5 | 3.91 | Sağ | 3 | 98 | Yay | S viraj 2 |
| 6 | 4.26 | Sağ | 22 | 97 | Yay | S viraj 2 |
| 7 | 4.76 | Sağ | 29 | 96 | Yay | S viraj 1 |
| 8 | 5.14 | Sağ | 31 | 88 | Yay | S viraj 1 |
| 9 | 5.52 | Sağ | 18 | 97 | Yay | S viraj 1 |
| 10 | 5.88 | Sağ | 14 | 98 | Yay | S viraj 1 |
| 11 | 6.97 | Sol | 25 | 96 | Yay | kesikli bölümün alt köşesi |
| 12 | 7.32 | Sol | 11 | 98 | Yay | kesikli bölümün alt köşesi |
| 13 | 7.67 | Sol | 9 | 83 | Yay | kesikli bölümün alt köşesi |
| 14 | 8.63 | Sağ | 33 | 51 | Yay | kesikli bölümün alt köşesi |
| 15 | 8.73 | Sol | 30 | 13 | Keskin | kesikli bölümün alt köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.62 | 1.62 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.67 | 1.68 | Sol | 9 | altı | S viraj sonu | Yeni dönüş yok |
| 1.82 | 1.83 | Sol | 22 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.86 | 1.86 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.04 | 2.06 | Sol | 9 | altı | S viraj sonu | 2.05 sn dönüş başladı (okuma 28), 19° / 148 ms |
| 2.16 | 2.16 | Sol | 31 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.24 | 2.25 | Sol | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.52 | 2.55 | Sol | 16 | altı | S viraj sonu | 2.54 sn dönüş başladı (okuma 29), 15° / 125 ms |
| 2.62 | 2.62 | Sol | 51 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.79 | 2.79 | Sol | 74 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.32 | 3.32 | Sol | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.39 | 3.42 | Sağ | 60 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.52 | 3.52 | Sağ | 45 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.56 | 3.56 | Sağ | 22 | altı | S viraj 2 | Yeni dönüş yok |
| 3.70 | 3.70 | Sağ | 25 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.74 | 3.75 | Sağ | 15 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.91 | 3.91 | Sağ | 59 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.96 | 4.00 | Sağ | 21 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.25 | 4.26 | Sağ | 22 | altı | S viraj 2 | 4.26 sn dönüş başladı (okuma 22), 21° / 166 ms |
| 4.37 | 4.37 | Sağ | 23 | altı | S viraj 1 | Yeni dönüş yok |
| 4.73 | 4.77 | Sağ | 12 | altı | S viraj 1 | 4.76 sn dönüş başladı (okuma 29), 17° / 127 ms |
| 5.04 | 5.05 | Sağ | 72 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 5.14 | 5.14 | Sağ | 31 | altı | S viraj 1 | 5.14 sn dönüş başladı (okuma 31), 43° / 195 ms |
| 5.19 | 5.20 | Sağ | 15 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.25 | 5.25 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.51 | 5.52 | Sağ | 18 | altı | S viraj 1 | 5.52 sn dönüş başladı (okuma 18), 22° / 155 ms |
| 5.57 | 5.59 | Sağ | 21 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.87 | 5.88 | Sağ | 14 | altı | S viraj 1 | 5.88 sn dönüş başladı (okuma 14), 16° / 135 ms |
| 5.98 | 5.98 | Sağ | 17 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.85 | 6.88 | Sol | 68 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.97 | 6.97 | Sol | 25 | altı | kesikli bölümün alt köşesi | 6.97 sn dönüş başladı (okuma 25), 32° / 183 ms |
| 7.00 | 7.00 | Sol | 18 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 7.12 | 7.13 | Sol | 27 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.31 | 7.32 | Sol | 11 | altı | kesikli bölümün alt köşesi | 7.32 sn dönüş başladı (okuma 11), 26° / 199 ms |
| 7.36 | 7.37 | Sol | 27 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.44 | 7.45 | Sol | 24 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.49 | 7.49 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.67 | 7.67 | Sol | 9 | altı | kesikli bölümün alt köşesi | 7.67 sn dönüş başladı (okuma 9), 18° / 153 ms |
| 7.74 | 7.75 | Sol | 11 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.79 | 7.80 | Sol | 11 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.06 | 8.07 | Sol | 65 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.63 | 8.69 | Sağ | 12 | altı | kesikli bölümün alt köşesi | 8.63 sn dönüş başladı (okuma 33), 0° / 6 ms |
| 8.63 | 8.95 | Sol | 8 | altı | kesikli bölümün alt köşesi | 8.73 sn dönüş başladı (okuma 30), 59° / 389 ms |
| 8.72 | 8.90 | Sağ | 11 | altı | kesikli bölüm | Yeni dönüş yok |
| 8.98 | 9.17 | Sol | 9 | altı | kesikli bölüm | Kavşak |
| 9.00 | 9.00 | Sağ | 8 | altı | kesikli bölüm | Yeni dönüş yok |
| 9.03 | 9.20 | Sağ | 8 | altı | kesikli bölüm | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.7, 9 R90C 3.6, 8 R90C 5.1, 7 L90C 7.0

Gorseller:
- docs/analiz/pyb3_v31_kosu2/2026-11-26-pyb3-v31-kosu2_kart.png
- docs/analiz/pyb3_v31_kosu2/2026-11-26-pyb3-v31-kosu2_donusler.png
- docs/analiz/pyb3_v31_kosu2/2026-11-26-pyb3-v31-kosu2_genel.png
- docs/analiz/pyb3_v31_kosu2/2026-11-26-pyb3-v31-kosu2_yon.png
- docs/analiz/pyb3_v31_kosu2/2026-11-26-pyb3-v31-kosu2_olay1.png
