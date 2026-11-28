# Kosu analizi: 2026-11-25-pb-v2-kosu1

Kaynak: YOGUN bellek kaydi (571 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 6.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 89, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 6.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2362 / 14096 mm ilerledi).
Son durum: DUR. Donus 9 (kose 7, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 2.1 sn. Ani teker komut degisimi 29 (4.8/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (4.30 - 5.07 sn)
Yer: rota 1984 mm: onceki eleman 9 R90C (248 mm geride), sonraki 7 L90C (448 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -69 ms robotun SAGINDA 31 mm, -59 ms robotun SAGINDA 32 mm, -49 ms robotun SAGINDA 23 mm, -19 ms robotun SAGINDA 9 mm, -12 ms robotun SAGINDA 12 mm
- olaydan onceki 7 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
     -99 ms SAG      D/C/E/F  93  85  92  91  komut 1000/-420  yon    -72 rota    -70 hata   -1  rota  1954 mm
     -89 ms SAG      D/C/E/F  87  82  94  58  komut 1000/-420  yon    -74 rota    -73 hata   -1  rota  1960 mm
     -79 ms SAG      D/C/E/F  99  84  91  11  komut 1000/-420  yon    -78 rota    -75 hata   -3  rota  1963 mm
     -69 ms SAG      D/C/E/F  87  81  94   0  komut 1000/-420  yon    -80 rota    -75 hata   -5  rota  1967 mm
     -59 ms SAG      D/C/E/F  94  83  90  16  komut 1000/-420  yon    -83 rota    -78 hata   -6  rota  1968 mm
     -49 ms SAG      D/C/E/F  95  82  89  70  komut 1000/-420  yon    -87 rota    -80 hata   -7  rota  1973 mm
     -39 ms SAG      D/C/E/F  89  84  90  89  komut 1000/-420  yon    -90 rota    -82 hata   -8  rota  1976 mm
     -29 ms SAG      D/C/E/F  98  82  84  89  komut 1000/-420  yon    -93 rota    -84 hata   -9  rota  1977 mm
     -19 ms SAG      D/C/E/F  89  85  60  97  komut 1000/-420  yon    -96 rota    -84 hata  -12  rota  1981 mm
     -12 ms SAG      D/C/E/F  95  85   5  85  komut 1000/-420  yon    -98 rota    -85 hata  -13  rota  1983 mm
      +0 ms SAG_BIT  D/C/E/F  95  84   0  96  komut  546/ 973  yon   -102 rota    -85 hata  -17  rota  1984 mm
     +10 ms T        D/C/E/F  90  82  30  86  komut  481/1000  yon   -106 rota    -85 hata  -21  rota  1984 mm
     +21 ms T        D/C/E/F  86  54  82  91  komut  220/1000  yon   -109 rota    -86 hata  -23  rota  1984 mm
     +32 ms T        D/C/E/F  94   2  86  88  komut  240/1000  yon   -112 rota    -86 hata  -27  rota  1984 mm
     +42 ms T        D/C/E/F  93   0  87  90  komut  260/1000  yon   -115 rota    -85 hata  -29  rota  1984 mm
     +52 ms T        D/C/E/F 100  29  86  84  komut  409/1000  yon   -116 rota    -85 hata  -31  rota  1984 mm
     +64 ms T        D/C/E/F  92  69  87  86  komut  763/ 996  yon   -118 rota    -86 hata  -33  rota  1984 mm
     +74 ms T        D/C/E/F 100  85  87  88  komut  904/ 895  yon   -119 rota    -85 hata  -34  rota  1984 mm
     +84 ms T        D/C/E/F  71  86  87  86  komut  879/ 960  yon   -119 rota    -85 hata  -34  rota  1984 mm
     +95 ms T        D/C/E/F  45  88  87  83  komut  815/1000  yon   -119 rota    -85 hata  -34  rota  1984 mm
    +117 ms T        D/C/E/F  25  90  87  83  komut  757/1000  yon   -120 rota    -85 hata  -34  rota  1984 mm
    +124 ms SOL_BAS  D/C/E/F   0  89  88  80  komut -600/1000  yon   -119 rota    -85 hata  -34  rota  1984 mm
    +134 ms SOL      D/C/E/F   0  90  88  85  komut -600/1000  yon   -119 rota    -85 hata  -34  rota  1984 mm
    +146 ms SOL      D/C/E/F   0  94  93  86  komut -600/1000  yon   -119 rota    -85 hata  -33  rota  1984 mm
    +156 ms SOL      D/C/E/F   1  95  92  84  komut -600/1000  yon   -118 rota    -86 hata  -33  rota  1984 mm
    +167 ms SOL      D/C/E/F   7  98  97  86  komut -600/1000  yon   -117 rota    -85 hata  -32  rota  1984 mm
    +178 ms SOL      D/C/E/F  11  96  97  92  komut -150/1000  yon   -116 rota    -85 hata  -31  rota  1984 mm
    +188 ms SOL      D/C/E/F  12  95  99  85  komut -150/1000  yon   -115 rota    -85 hata  -30  rota  1984 mm
    +198 ms SOL      D/C/E/F   3 100  99  91  komut -150/1000  yon   -114 rota    -85 hata  -28  rota  1984 mm
    +208 ms SOL      D/C/E/F   0  96 100  86  komut -150/1000  yon   -112 rota    -85 hata  -26  rota  1984 mm
    +218 ms SOL      D/C/E/F   0  99 100  90  komut -150/1000  yon   -110 rota    -85 hata  -25  rota  1984 mm
    +228 ms SOL      D/C/E/F   0  97  99  87  komut -150/1000  yon   -108 rota    -86 hata  -22  rota  1984 mm
    +238 ms SOL      D/C/E/F  13  97  98  89  komut -150/1000  yon   -106 rota    -85 hata  -21  rota  1984 mm
    +248 ms SOL      D/C/E/F  39 100 100  89  komut -150/1000  yon   -104 rota    -86 hata  -18  rota  1984 mm
    +258 ms SOL      D/C/E/F  93  95  99  88  komut -150/1000  yon   -101 rota    -85 hata  -16  rota  1984 mm
    +268 ms SOL      D/C/E/F 100  93  96  85  komut -150/1000  yon    -99 rota    -85 hata  -14  rota  1984 mm
    +280 ms SOL      D/C/E/F  98  91  98  89  komut -150/1000  yon    -96 rota    -86 hata  -11  rota  1984 mm
    +290 ms SOL      D/C/E/F  95  66  96  86  komut -150/1000  yon    -94 rota    -86 hata   -8  rota  1984 mm
    +294 ms SOL      D/C/E/F  95  33  97  86  komut -150/1000  yon    -93 rota    -86 hata   -7  rota  1984 mm
    +304 ms SOL_BIT  D/C/E/F 100  33  98  86  komut  883/ 636  yon    -91 rota    -85 hata   -6  rota  1984 mm
    +314 ms T        D/C/E/F  95   0  95  88  komut  731/ 828  yon    -88 rota    -86 hata   -3  rota  1984 mm
    +324 ms T        D/C/E/F 100  23  95  87  komut  863/ 736  yon    -86 rota    -85 hata   -1  rota  1984 mm
    +334 ms T        D/C/E/F  93  61  89  83  komut 1000/ 570  yon    -84 rota    -85 hata   +1  rota  1984 mm
    +344 ms T        D/C/E/F 100  81  86  84  komut 1000/ 489  yon    -82 rota    -85 hata   +3  rota  1984 mm
    +355 ms T        D/C/E/F  94  87  60  85  komut 1000/ 502  yon    -80 rota    -85 hata   +5  rota  1984 mm
    +365 ms T        D/C/E/F 100  87  22  84  komut 1000/ 446  yon    -79 rota    -85 hata   +6  rota  1984 mm
    +375 ms T        D/C/E/F  93  85   0  90  komut 1000/ 351  yon    -78 rota    -85 hata   +8  rota  1984 mm
    +385 ms T        D/C/E/F  97  86   0  85  komut 1000/ 524  yon    -77 rota    -85 hata   +8  rota  1984 mm
    +396 ms T        D/C/E/F  92  84   3  91  komut 1000/ 555  yon    -76 rota    -85 hata   +9  rota  1984 mm
    +407 ms T        D/C/E/F  97  87  16  88  komut 1000/ 666  yon    -76 rota    -85 hata   +9  rota  1984 mm
    +418 ms T        D/C/E/F  95  83  48  90  komut  995/ 844  yon    -76 rota    -85 hata   +9  rota  1984 mm
    +430 ms T        D/C/E/F  98  86  52  88  komut  925/ 914  yon    -76 rota    -85 hata   +9  rota  1984 mm
    +441 ms T        D/C/E/F  93  83  59  92  komut  878/ 961  yon    -77 rota    -85 hata   +8  rota  1984 mm
    +452 ms T        D/C/E/F  97  84  57  86  komut  868/ 971  yon    -78 rota    -85 hata   +7  rota  1984 mm
    +462 ms T        D/C/E/F  93  83  54  91  komut  905/ 934  yon    -79 rota    -85 hata   +7  rota  1984 mm
    +473 ms T        D/C/E/F  98  83  49  86  komut  957/ 882  yon    -80 rota    -85 hata   +6  rota  1984 mm
    +483 ms T        D/C/E/F  96  83  43  88  komut 1000/ 809  yon    -80 rota    -85 hata   +5  rota  1984 mm
    +493 ms T        D/C/E/F 100  84  42  86  komut 1000/ 804  yon    -80 rota    -85 hata   +5  rota  1984 mm
    +503 ms T        D/C/E/F  96  85  48  90  komut  998/ 841  yon    -81 rota    -85 hata   +5  rota  1984 mm
    +513 ms T        D/C/E/F  98  86  53  87  komut  986/ 853  yon    -81 rota    -85 hata   +4  rota  1984 mm
    +525 ms T        D/C/E/F  96  86  56  88  komut  972/ 867  yon    -82 rota    -85 hata   +4  rota  1984 mm
    +536 ms T        D/C/E/F  94  87  59  88  komut  963/ 876  yon    -82 rota    -85 hata   +4  rota  1984 mm
    +547 ms T        D/C/E/F  95  88  60  87  komut  954/ 885  yon    -82 rota    -85 hata   +3  rota  1984 mm
    +558 ms T        D/C/E/F  95  90  63  90  komut  956/ 883  yon    -83 rota    -85 hata   +3  rota  1984 mm
    +568 ms T        D/C/E/F  98  92  64  89  komut  969/ 870  yon    -83 rota    -85 hata   +2  rota  1984 mm
    +579 ms T        D/C/E/F  96  92  67  88  komut  958/ 881  yon    -84 rota    -85 hata   +2  rota  1984 mm
    +590 ms T        D/C/E/F  98  93  70  87  komut  954/ 885  yon    -84 rota    -85 hata   +2  rota  1984 mm
    +600 ms T        D/C/E/F  97  94  73  88  komut  957/ 882  yon    -84 rota    -85 hata   +1  rota  1984 mm
    +612 ms T        D/C/E/F  96  97  74  88  komut  973/ 866  yon    -84 rota    -85 hata   +1  rota  1984 mm
    +624 ms T        D/C/E/F  98  94  79  87  komut  944/ 895  yon    -85 rota    -85 hata   +1  rota  1984 mm
    +635 ms T        D/C/E/F  97  94  83  86  komut  904/ 935  yon    -85 rota    -85 hata   +1  rota  1984 mm
    +646 ms T        D/C/E/F  97  96  87  87  komut  922/ 917  yon    -85 rota    -85 hata   +0  rota  1984 mm
    +657 ms T        D/C/E/F  98  94  93  88  komut  883/ 956  yon    -85 rota    -86 hata   +0  rota  1984 mm
    +667 ms T        D/C/E/F  98  95  92  87  komut  900/ 939  yon    -85 rota    -85 hata   +0  rota  1984 mm
    +677 ms T        D/C/E/F 100  96  93  86  komut  901/ 938  yon    -86 rota    -86 hata   +0  rota  1984 mm
    +688 ms T        D/C/E/F 100  95  94  87  komut  913/ 926  yon    -86 rota    -86 hata   -0  rota  1984 mm
    +698 ms T        D/C/E/F 100  95  94  86  komut  922/ 917  yon    -86 rota    -86 hata   -0  rota  1984 mm
    +708 ms T        D/C/E/F  98  96  95  87  komut  924/ 915  yon    -86 rota    -86 hata   -0  rota  1984 mm
    +718 ms T        D/C/E/F  99  94  94  86  komut  930/ 909  yon    -86 rota    -86 hata   -0  rota  1984 mm
    +730 ms T        D/C/E/F  99  95  94  87  komut  929/ 910  yon    -86 rota    -86 hata   +0  rota  1984 mm
    +741 ms T        D/C/E/F 100  94  94  87  komut  924/ 915  yon    -86 rota    -86 hata   +0  rota  1984 mm
    +752 ms T        D/C/E/F  99  92  95  87  komut  925/ 914  yon    -85 rota    -86 hata   +0  rota  1984 mm
    +763 ms T        D/C/E/F  98  90  95  87  komut  910/ 929  yon    -85 rota    -86 hata   +0  rota  1984 mm
    +773 ms T        D/C/E/F  99  90  97  85  komut  908/ 931  yon    -85 rota    -86 hata   +0  rota  1984 mm
    +783 ms T        D/C/E/F  97  89  94  85  komut  909/ 930  yon    -85 rota    -86 hata   +0  rota  1984 mm
    +793 ms T        D/C/E/F  99  86  93  84  komut  909/ 930  yon    -85 rota    -86 hata   +0  rota  1984 mm
    +803 ms T        D/C/E/F  98  83  94  80  komut  911/ 928  yon    -85 rota    -86 hata   +0  rota  1984 mm
    +814 ms T        D/C/E/F  96  83  94  71  komut  938/ 901  yon    -85 rota    -86 hata   +0  rota  1984 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  538 | 44.3 / 18.1 |  3.0 | 6 |  58% | 2
 8 R90C  ->  7 L90C  |  428 |  659 | 24.1 / 10.2 |  3.3 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.48 | SOL |  +89 |  383 | 10 L90C (-2) | kose | 3/44/80/75
  2.05 | SAG |  -28 |  188 | 10 L90C (+192) | ters_kipirti | 94/79/85/28
  2.45 | SOL |  +29 |  214 | 10 L90C (+328) | kose | 29/84/86/87
  2.86 | SAG |  -43 |  272 | 9 R90C (-81) | kose | 100/87/88/17
  3.28 | SAG |  -52 |  282 | 9 R90C (+73) | kose | 96/84/87/14
  3.85 | SAG |  -98 |  444 | 8 R90C (+4) | kose | 89/80/27/5
  4.42 | SOL |  +28 |  180 | 8 R90C (+156) | ters_kipirti | 0/89/88/80
  5.15 | SAG |  -18 |  164 | 8 R90C (+156) | kose | 92/80/90/30
  6.00 | SOL |   -0 |    5 | 7 L90C (+0) | kose | 33/74/77/38

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 9 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.48 | Sol | 3 | 44 | Keskin | S viraj sonu |
| 2 | 2.05 | Sağ | 28 | 85 | Yay | S viraj sonu |
| 3 | 2.45 | Sol | 29 | 84 | Yay | S viraj sonu |
| 4 | 2.86 | Sağ | 17 | 88 | Yay | S viraj 2 |
| 5 | 3.28 | Sağ | 14 | 87 | Yay | S viraj 2 |
| 6 | 3.85 | Sağ | 5 | 27 | Keskin | S viraj 1 |
| 7 | 4.42 | Sol | 0 | 89 | Yay | S viraj 1 |
| 8 | 5.15 | Sağ | 30 | 90 | Yay | S viraj 1 |
| 9 | 6.00 | Sol | 33 | 74 | Yay | kesikli bölümün alt köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.09 | 0.09 | Sol | 72 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.09 | 0.10 | Sağ | 69 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.39 | 1.41 | Sol | 60 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.42 | 1.43 | Sağ | 48 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.43 | 1.44 | Sol | 55 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.49 | 1.49 | Sağ | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.50 | 1.52 | Sol | 33 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.77 | 1.78 | Sol | 16 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.81 | 1.81 | Sol | 50 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.87 | 1.88 | Sol | 57 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.03 | 2.06 | Sağ | 12 | altı | S viraj sonu | 2.05 sn dönüş başladı (okuma 28), 28° / 188 ms |
| 2.15 | 2.18 | Sağ | 11 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 2.29 | 2.29 | Sol | 63 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.44 | 2.46 | Sol | 10 | altı | S viraj sonu | 2.45 sn dönüş başladı (okuma 29), 29° / 214 ms |
| 2.59 | 2.59 | Sol | 9 | altı | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 2.67 | 2.68 | Sol | 66 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 2.85 | 2.86 | Sağ | 17 | altı | S viraj 2 | 2.86 sn dönüş başladı (okuma 17), 43° / 272 ms |
| 2.93 | 2.95 | Sağ | 11 | altı | S viraj 2 | Yeni dönüş yok |
| 3.04 | 3.08 | Sağ | 9 | altı | S viraj 2 | Yeni dönüş yok |
| 3.15 | 3.15 | Sol | 62 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.27 | 3.28 | Sağ | 14 | altı | S viraj 2 | 3.28 sn dönüş başladı (okuma 14), 52° / 282 ms |
| 3.32 | 3.35 | Sağ | 30 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.41 | 3.44 | Sağ | 17 | altı | S viraj 1 | Yeni dönüş yok |
| 3.48 | 3.50 | Sağ | 21 | altı | S viraj 1 | Yeni dönüş yok |
| 3.85 | 3.85 | Sağ | 56 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.88 | 3.88 | Sağ | 43 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.21 | 4.22 | Sağ | 11 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.24 | 4.25 | Sağ | 16 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.38 | 4.42 | Sol | 25 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.48 | 4.49 | Sol | 11 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.54 | 4.55 | Sol | 13 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.11 | 5.24 | Sağ | 19 | altı | S viraj 1 | 5.15 sn dönüş başladı (okuma 30), 18° / 164 ms |
| 5.35 | 5.36 | Sol | 20 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 5.82 | 5.83 | Sağ | 45 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.83 | 5.84 | Sol | 41 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.00 | 6.02 | Sağ | 9 | altı | kesikli bölümün alt köşesi | Kavşak |
| 6.00 | 6.02 | Sol | 20 | altı | kesikli bölümün alt köşesi | 6.00 sn dönüş başladı (okuma 33), 0° / 5 ms |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.5, 9 R90C 3.0, 8 R90C 3.7, 7 L90C 5.9

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v2-kosu1_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v2-kosu1_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v2-kosu1_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v2-kosu1_olay1.png
