# Kosu analizi: 2026-11-26-pyb3-v11-kosu1

Kaynak: YOGUN bellek kaydi (719 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 7.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 9.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 1697 / 14096 mm ilerledi).
Son durum: DUR. Donus 19 (kose 8, duzlukte duzeltme 8, kavsakta 0, ters taraf kipirtisi 3, TERS 0), donuslerde toplam 2.6 sn. Ani teker komut degisimi 84 (10.9/sn).

## Kritik olaylar

### 1. FAZLA_YOL  (6.78 - 7.54 sn)
Yer: rota 1704 mm: onceki eleman 10 L90C (576 mm geride), sonraki 8 R90C (124 mm ileride)
- 300 mm robot yolunda rota 8 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -54 ms robotun SOLUNDA 11 mm, -44 ms robotun SOLUNDA 11 mm, -34 ms robotun SOLUNDA 11 mm, -22 ms robotun SOLUNDA 12 mm, -11 ms robotun SOLUNDA 12 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -114 ms T        D/C/E/F  68  97  97  99  komut  607/ 592  yon     +2 rota    +14 hata  -11  rota  1704 mm
    -102 ms T        D/C/E/F  85  97  97  99  komut  721/ 478  yon     +3 rota    +13 hata  -10  rota  1704 mm
     -90 ms T        D/C/E/F  99  96  96  99  komut  745/ 454  yon     +4 rota    +14 hata  -10  rota  1704 mm
     -78 ms T        D/C/E/F  99  94  95  99  komut  768/ 431  yon     +5 rota    +14 hata   -8  rota  1704 mm
     -67 ms T        D/C/E/F  99  58  95  99  komut  525/ 674  yon     +7 rota    +14 hata   -7  rota  1704 mm
     -54 ms T        D/C/E/F  99  16  95  99  komut  305/ 894  yon     +8 rota    +14 hata   -6  rota  1704 mm
     -44 ms T        D/C/E/F  99   0  95  99  komut  252/ 947  yon     +9 rota    +14 hata   -5  rota  1704 mm
     -34 ms T        D/C/E/F  99   0  95  98  komut  260/ 939  yon     +9 rota    +14 hata   -5  rota  1704 mm
     -22 ms T        D/C/E/F  99   0  96  98  komut  252/ 947  yon    +10 rota    +14 hata   -4  rota  1704 mm
     -11 ms T        D/C/E/F  98   0  96  98  komut  274/ 925  yon    +11 rota    +14 hata   -3  rota  1704 mm
      +0 ms T        D/C/E/F  98  10  96  98  komut  362/ 837  yon    +11 rota    +14 hata   -2  rota  1704 mm
     +12 ms T        D/C/E/F  98  33  96  98  komut  515/ 684  yon    +12 rota    +13 hata   -1  rota  1704 mm
     +22 ms T        D/C/E/F  97  74  97  98  komut  761/ 438  yon    +13 rota    +14 hata   -0  rota  1704 mm
     +34 ms T        D/C/E/F  97  96  96  98  komut  854/ 345  yon    +15 rota    +14 hata   +1  rota  1704 mm
     +45 ms T        D/C/E/F  96  95  12  98  komut 1000/   0  yon    +16 rota    +14 hata   +3  rota  1704 mm
     +57 ms T        D/C/E/F  96  95   0  98  komut 1000/   0  yon    +18 rota    +14 hata   +4  rota  1704 mm
     +69 ms T        D/C/E/F  96  95   0  98  komut 1000/   0  yon    +20 rota    +14 hata   +6  rota  1704 mm
     +79 ms T        D/C/E/F  95  94  35  98  komut  974/ 225  yon    +21 rota    +14 hata   +7  rota  1704 mm
     +89 ms T        D/C/E/F  95  93  96  68  komut  700/ 499  yon    +22 rota    +14 hata   +8  rota  1704 mm
     +97 ms SAG_BAS  D/C/E/F  95  92  97  17  komut  600/-1000  yon    +23 rota    +14 hata   +9  rota  1704 mm
    +109 ms SAG      D/C/E/F  95  92  96   0  komut  600/   0  yon    +23 rota    +14 hata  +10  rota  1704 mm
    +119 ms SAG      D/C/E/F  95  93  96   0  komut  600/   0  yon    +23 rota    +14 hata  +10  rota  1704 mm
    +129 ms SAG      D/C/E/F  95  93  95   0  komut  600/   0  yon    +23 rota    +14 hata   +9  rota  1704 mm
    +140 ms SAG      D/C/E/F  95  93  95   0  komut  600/   0  yon    +22 rota    +14 hata   +8  rota  1704 mm
    +152 ms SAG      D/C/E/F  95  94  96   0  komut  600/   0  yon    +20 rota    +14 hata   +6  rota  1704 mm
    +163 ms SAG      D/C/E/F  96  95  96   1  komut  600/   0  yon    +18 rota    +14 hata   +3  rota  1704 mm
    +173 ms SAG      D/C/E/F  96  96  96  63  komut  600/   0  yon    +15 rota    +14 hata   +1  rota  1704 mm
    +183 ms SAG      D/C/E/F  96  97  96  99  komut  600/   0  yon    +12 rota    +12 hata   +0  rota  1707 mm
    +193 ms SAG      D/C/E/F  97  98  75  99  komut  600/   0  yon     +9 rota    +11 hata   -2  rota  1711 mm
    +198 ms SAG      D/C/E/F  97  98   0  99  komut  600/   0  yon     +8 rota    +10 hata   -2  rota  1712 mm
    +210 ms SAG_BIT  D/C/E/F  98  99   0  98  komut    0/1000  yon     +3 rota    +10 hata   -7  rota  1712 mm
    +220 ms T        D/C/E/F  98  99  41  98  komut    0/1000  yon     -0 rota    +10 hata  -10  rota  1712 mm
    +230 ms T        D/C/E/F  98  99  98  97  komut    0/1000  yon     -4 rota    +10 hata  -14  rota  1712 mm
    +240 ms T        D/C/E/F  99  16  97  97  komut    0/1000  yon     -7 rota    +10 hata  -17  rota  1712 mm
    +251 ms T        D/C/E/F  99   0  97  97  komut    0/1000  yon    -10 rota     +9 hata  -19  rota  1712 mm
    +261 ms T        D/C/E/F  99  30  97  96  komut -100/1000  yon    -13 rota    +10 hata  -23  rota  1712 mm
    +271 ms T        D/C/E/F  99 100  96  96  komut  376/ 723  yon    -15 rota    +10 hata  -25  rota  1712 mm
    +281 ms T        D/C/E/F  42  99  96  96  komut  231/ 968  yon    -17 rota    +10 hata  -27  rota  1712 mm
    +291 ms T        D/C/E/F   1  98  97  96  komut  253/ 946  yon    -19 rota    +10 hata  -28  rota  1712 mm
    +303 ms T        D/C/E/F   0  98  97  97  komut  316/ 883  yon    -20 rota    +10 hata  -29  rota  1712 mm
    +313 ms T        D/C/E/F   0  97  96  97  komut  379/ 820  yon    -20 rota    +10 hata  -30  rota  1712 mm
    +324 ms T        D/C/E/F   0  96  94  96  komut  416/ 783  yon    -20 rota    +10 hata  -30  rota  1712 mm
    +336 ms T        D/C/E/F   0  96  94  96  komut  477/ 722  yon    -20 rota    +10 hata  -29  rota  1712 mm
    +357 ms T        D/C/E/F   0  96  94  97  komut  558/ 641  yon    -19 rota    +10 hata  -29  rota  1712 mm
    +361 ms SOL_BAS  D/C/E/F   0  96  94  96  komut -1000/ 600  yon    -17 rota    +10 hata  -27  rota  1712 mm
    +371 ms SOL      D/C/E/F   3  96  93  96  komut    0/ 600  yon    -16 rota    +10 hata  -26  rota  1712 mm
    +381 ms SOL      D/C/E/F  33  96  93  96  komut    0/ 600  yon    -15 rota    +10 hata  -24  rota  1712 mm
    +391 ms SOL      D/C/E/F  77  97  93  96  komut    0/ 600  yon    -13 rota    +10 hata  -23  rota  1712 mm
    +401 ms SOL      D/C/E/F  99  85  94  96  komut    0/ 600  yon    -12 rota    +10 hata  -22  rota  1712 mm
    +411 ms SOL      D/C/E/F  98  30  95  96  komut    0/ 600  yon    -10 rota    +10 hata  -20  rota  1712 mm
    +422 ms SOL      D/C/E/F  98   0  96  96  komut    0/ 600  yon     -8 rota    +10 hata  -18  rota  1712 mm
    +432 ms SOL      D/C/E/F  98   0  97  97  komut    0/ 600  yon     -6 rota    +11 hata  -16  rota  1712 mm
    +444 ms SOL      D/C/E/F  97   7  97  97  komut    0/ 600  yon     -4 rota     +9 hata  -13  rota  1712 mm
    +455 ms SOL      D/C/E/F  96  69  97  82  komut    0/ 600  yon     -1 rota    +10 hata  -11  rota  1712 mm
    +465 ms SOL      D/C/E/F  96  96  97  85  komut    0/ 600  yon     +1 rota    +10 hata   -9  rota  1712 mm
    +470 ms SOL      D/C/E/F  96  96  28  85  komut    0/ 600  yon     +1 rota     +9 hata   -8  rota  1712 mm
    +482 ms SOL_BIT  D/C/E/F  95  96   0  98  komut 1000/   0  yon     +4 rota    +11 hata   -7  rota  1712 mm
    +494 ms T        D/C/E/F  95  95   0  98  komut 1000/ -50  yon     +6 rota    +10 hata   -3  rota  1712 mm
    +504 ms T        D/C/E/F  96  95  59  84  komut  939/ 260  yon     +8 rota    +10 hata   -2  rota  1712 mm
    +516 ms T        D/C/E/F  96  95  99   9  komut  987/ 212  yon    +11 rota    +10 hata   +1  rota  1712 mm
    +526 ms T        D/C/E/F  95  94  97   0  komut 1000/ 151  yon    +13 rota    +10 hata   +3  rota  1712 mm
    +536 ms T        D/C/E/F  95  94  96  18  komut  964/ 235  yon    +14 rota    +10 hata   +4  rota  1712 mm
    +548 ms T        D/C/E/F  95  94  95  87  komut  749/ 450  yon    +16 rota    +10 hata   +5  rota  1712 mm
    +559 ms T        D/C/E/F  95  95  95  97  komut  646/ 553  yon    +16 rota    +10 hata   +6  rota  1712 mm
    +569 ms T        D/C/E/F  96  95  95  98  komut  610/ 589  yon    +17 rota    +10 hata   +7  rota  1712 mm
    +580 ms T        D/C/E/F  97  96  96  98  komut  566/ 633  yon    +17 rota    +10 hata   +7  rota  1712 mm
    +592 ms T        D/C/E/F  97  96  96  98  komut  509/ 690  yon    +16 rota    +10 hata   +6  rota  1712 mm
    +603 ms T        D/C/E/F  98  97  96  97  komut  498/ 701  yon    +16 rota    +10 hata   +6  rota  1712 mm
    +613 ms T        D/C/E/F  98  98  96  97  komut  482/ 717  yon    +15 rota    +10 hata   +5  rota  1712 mm
    +624 ms T        D/C/E/F  99  98  97  98  komut  463/ 736  yon    +14 rota    +10 hata   +4  rota  1712 mm
    +637 ms T        D/C/E/F  99  99  98  98  komut  466/ 733  yon    +13 rota    +10 hata   +3  rota  1712 mm
    +649 ms T        D/C/E/F  99  99  99  98  komut  485/ 714  yon    +12 rota    +10 hata   +2  rota  1712 mm
    +660 ms T        D/C/E/F  99  99  99  98  komut  507/ 692  yon    +11 rota    +10 hata   +1  rota  1712 mm
    +670 ms T        D/C/E/F  99  99  99  98  komut  526/ 673  yon    +10 rota    +10 hata   +0  rota  1712 mm
    +682 ms T        D/C/E/F  99  99  99  98  komut  571/ 628  yon    +10 rota    +10 hata   +0  rota  1712 mm
    +692 ms T        D/C/E/F  99  99  99  98  komut  594/ 605  yon    +10 rota    +10 hata   -0  rota  1712 mm
    +704 ms T        D/C/E/F  99  99  99  99  komut  618/ 581  yon    +10 rota    +10 hata   -0  rota  1712 mm
    +715 ms T        D/C/E/F  99  98  99  99  komut  650/ 549  yon    +10 rota    +10 hata   +0  rota  1712 mm
    +726 ms T        D/C/E/F  99  97  98  99  komut  658/ 541  yon    +10 rota    +10 hata   +0  rota  1712 mm
    +737 ms T        D/C/E/F  99  95  98  99  komut  673/ 526  yon    +11 rota    +10 hata   +1  rota  1712 mm
    +749 ms T        D/C/E/F  99  94  97  99  komut  665/ 534  yon    +11 rota    +10 hata   +1  rota  1712 mm
    +760 ms T        D/C/E/F  98  94  97  99  komut  659/ 540  yon    +12 rota    +10 hata   +2  rota  1712 mm
    +771 ms T        D/C/E/F  98  93  96  99  komut  639/ 560  yon    +12 rota    +10 hata   +2  rota  1712 mm
    +783 ms T        D/C/E/F  97  93  96  99  komut  613/ 586  yon    +13 rota    +10 hata   +2  rota  1712 mm
    +795 ms T        D/C/E/F  97  93  96  99  komut  611/ 588  yon    +13 rota    +10 hata   +3  rota  1712 mm
    +806 ms T        D/C/E/F  96  93  96  99  komut  573/ 626  yon    +13 rota    +10 hata   +3  rota  1712 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  382 | 40.9 / 12.0 | 13.1 | 4 |  62% | 3

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.43 | SAG |  -19 |   97 | - | duzeltme | 95/97/99/22
  0.69 | SOL |  +22 |  174 | - | duzeltme | 26/96/96/97
  1.26 | SAG |  -20 |  154 | - | duzeltme | 98/99/98/11
  1.57 | SOL |  +17 |  103 | - | duzeltme | 0/96/99/99
  1.90 | SOL |  +19 |  142 | - | duzeltme | 21/97/95/97
  2.20 | SAG |  -18 |  103 | - | duzeltme | 98/94/98/0
  2.52 | SAG |  -19 |  146 | - | duzeltme | 99/98/97/0
  2.81 | SOL |  +17 |  103 | 10 L90C (-96) | kose | 0/99/100/100
  3.12 | SOL |  +19 |  157 | 10 L90C (-48) | kose | 29/95/93/97
  3.44 | SAG |  -18 |  107 | 10 L90C (+0) | ters_kipirti | 94/95/98/4
  3.71 | SOL |  +53 |  272 | 10 L90C (+0) | kose | 2/97/98/99
  4.20 | SOL |  +20 |  149 | 10 L90C (+112) | kose | 22/96/94/99
  5.06 | SOL |  +19 |  112 | 10 L90C (+302) | kose | 0/97/97/99
  5.32 | SAG |  -18 |  111 | - | duzeltme | 95/96/99/0
  5.66 | SAG |  -19 |  119 | 9 R90C (-80) | kose | 97/93/95/20
  5.93 | SOL |  +18 |  149 | 9 R90C (-8) | ters_kipirti | 4/99/96/96
  6.35 | SAG |  -46 |  186 | 9 R90C (+42) | kose | 99/98/4/13
  6.87 | SAG |  -20 |  113 | 8 R90C (-124) | kose | 95/92/97/17
  7.14 | SOL |  +21 |  121 | 8 R90C (-116) | ters_kipirti | 0/96/94/96

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 19 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.43 | Sağ | 22 | 99 | Yay | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 2 | 0.69 | Sol | 26 | 96 | Yay | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 3 | 1.26 | Sağ | 11 | 98 | Yay | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 4 | 1.57 | Sol | 0 | 96 | Yay | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 5 | 1.90 | Sol | 21 | 97 | Yay | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 6 | 2.20 | Sağ | 0 | 98 | Yay | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 7 | 2.52 | Sağ | 0 | 97 | Yay | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 8 | 2.81 | Sol | 0 | 99 | Yay | S viraj sonu |
| 9 | 3.12 | Sol | 29 | 95 | Yay | S viraj sonu |
| 10 | 3.44 | Sağ | 4 | 98 | Yay | S viraj sonu |
| 11 | 3.71 | Sol | 2 | 97 | Yay | S viraj sonu |
| 12 | 4.20 | Sol | 22 | 96 | Yay | S viraj sonu |
| 13 | 5.06 | Sol | 0 | 97 | Yay | S viraj sonu |
| 14 | 5.32 | Sağ | 0 | 99 | Yay | S viraj sonu ile S viraj 2 arası |
| 15 | 5.66 | Sağ | 20 | 95 | Yay | S viraj 2 |
| 16 | 5.93 | Sol | 4 | 99 | Yay | S viraj 2 |
| 17 | 6.35 | Sağ | 13 | 4 | Keskin | S viraj 2 |
| 18 | 6.87 | Sağ | 17 | 97 | Yay | S viraj 1 |
| 19 | 7.14 | Sol | 0 | 96 | Yay | S viraj 1 |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.43 | 0.46 | Sağ | 22 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 0.43 sn dönüş başladı (okuma 22), 19° / 97 ms |
| 0.58 | 0.58 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.60 | 0.61 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.67 | 0.69 | Sol | 26 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 0.69 sn dönüş başladı (okuma 26), 22° / 174 ms |
| 0.80 | 0.81 | Sol | 26 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.26 | 1.26 | Sağ | 11 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 1.26 sn dönüş başladı (okuma 11), 20° / 154 ms |
| 1.30 | 1.30 | Sağ | 60 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.37 | 1.37 | Sağ | 46 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.48 | 1.48 | Sol | 40 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.60 | 1.61 | Sol | 22 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.90 | 1.90 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 1.90 sn dönüş başladı (okuma 21), 19° / 142 ms |
| 1.99 | 1.99 | Sol | 16 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 2.21 | 2.24 | Sağ | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 2.52 | 2.52 | Sağ | 40 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 2.61 | 2.61 | Sağ | 29 | altı | S viraj sonu | Yeni dönüş yok |
| 2.72 | 2.72 | Sol | 29 | altı | S viraj sonu | Yeni dönüş yok |
| 2.83 | 2.84 | Sol | 16 | altı | S viraj sonu | Yeni dönüş yok |
| 3.12 | 3.12 | Sol | 29 | altı | S viraj sonu | 3.12 sn dönüş başladı (okuma 29), 19° / 157 ms |
| 3.16 | 3.19 | Sol | 23 | altı | S viraj sonu | Yeni dönüş yok |
| 3.23 | 3.23 | Sol | 54 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 3.33 | 3.35 | Sağ | 10 | altı | S viraj sonu | Yeni dönüş yok |
| 3.45 | 3.46 | Sağ | 32 | altı | S viraj sonu | Yeni dönüş yok |
| 3.60 | 3.61 | Sol | 13 | altı | S viraj sonu | Yeni dönüş yok |
| 3.65 | 3.67 | Sağ | 53 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 3.76 | 3.77 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.93 | 3.94 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.96 | 3.96 | Sol | 38 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 4.09 | 4.10 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 4.19 | 4.20 | Sol | 22 | altı | S viraj sonu | 4.20 sn dönüş başladı (okuma 22), 20° / 149 ms |
| 4.25 | 4.27 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 4.30 | 4.30 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 4.55 | 4.55 | Sol | 67 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 5.05 | 5.05 | Sol | 68 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 5.24 | 5.24 | Sağ | 15 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 5.35 | 5.37 | Sağ | 17 | altı | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 5.65 | 5.66 | Sağ | 20 | altı | S viraj 2 | 5.66 sn dönüş başladı (okuma 20), 19° / 119 ms |
| 5.73 | 5.73 | Sağ | 42 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 5.83 | 5.83 | Sol | 61 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 5.87 | 5.88 | Sol | 29 | altı | S viraj 2 | Yeni dönüş yok |
| 5.92 | 5.92 | Sol | 26 | altı | S viraj 2 | Yeni dönüş yok |
| 6.01 | 6.03 | Sol | 15 | altı | S viraj 2 | Yeni dönüş yok |
| 6.16 | 6.16 | Sol | 68 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 6.35 | 6.35 | Sağ | 13 | altı | S viraj 2 | 6.35 sn dönüş başladı (okuma 13), 46° / 186 ms |
| 6.41 | 6.42 | Sağ | 18 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 6.47 | 6.48 | Sağ | 38 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 6.51 | 6.51 | Sağ | 56 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 6.65 | 6.66 | Sol | 60 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 6.87 | 6.87 | Sağ | 17 | altı | S viraj 1 | 6.87 sn dönüş başladı (okuma 17), 20° / 113 ms |
| 6.95 | 6.95 | Sağ | 63 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 7.06 | 7.06 | Sol | 42 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 7.16 | 7.16 | Sol | 33 | altı | S viraj 1 | Yeni dönüş yok |
| 7.29 | 7.29 | Sağ | 9 | altı | S viraj 1 | Yeni dönüş yok |
| 7.31 | 7.31 | Sağ | 18 | altı | S viraj 1 | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 3.3, 9 R90C 6.2

Gorseller:
- docs/analiz/pyb3_v11_kosu1/2026-11-26-pyb3-v11-kosu1_kart.png
- docs/analiz/pyb3_v11_kosu1/2026-11-26-pyb3-v11-kosu1_donusler.png
- docs/analiz/pyb3_v11_kosu1/2026-11-26-pyb3-v11-kosu1_genel.png
- docs/analiz/pyb3_v11_kosu1/2026-11-26-pyb3-v11-kosu1_yon.png
- docs/analiz/pyb3_v11_kosu1/2026-11-26-pyb3-v11-kosu1_olay1.png
