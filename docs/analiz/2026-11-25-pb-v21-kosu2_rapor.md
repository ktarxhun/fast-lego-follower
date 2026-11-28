# Kosu analizi: 2026-11-25-pb-v21-kosu2

Kaynak: YOGUN bellek kaydi (884 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 9.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 89, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 4624 / 14096 mm ilerledi).
Son durum: DUR. Donus 10 (kose 8, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 2.9 sn. Ani teker komut degisimi 34 (3.5/sn).

## Kritik olaylar

### 1. FAZLA_YOL  (9.16 - 9.68 sn)
Yer: rota 4704 mm: onceki eleman 2 R90S (324 mm geride), sonraki 34 L90S (680 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -115 ms T        D/C/E/F  94  92  93  87  komut  886/ 873  yon    +23 rota     +0 hata  +23  rota  4633 mm
    -103 ms T        D/C/E/F  92  92  94  89  komut  885/ 874  yon    +23 rota     -0 hata  +23  rota  4639 mm
     -91 ms T        D/C/E/F  92  92  93  86  komut  882/ 877  yon    +23 rota     -0 hata  +23  rota  4647 mm
     -80 ms T        D/C/E/F  92  93  95  88  komut  880/ 879  yon    +23 rota     -0 hata  +23  rota  4654 mm
     -68 ms T        D/C/E/F  92  93  94  89  komut  891/ 868  yon    +23 rota     -1 hata  +23  rota  4660 mm
     -56 ms T        D/C/E/F  94  93  93  86  komut  892/ 867  yon    +23 rota     -1 hata  +24  rota  4671 mm
     -43 ms T        D/C/E/F  93  91  94  89  komut  882/ 877  yon    +23 rota     -1 hata  +24  rota  4677 mm
     -32 ms T        D/C/E/F  91  90  93  88  komut  874/ 885  yon    +23 rota     -0 hata  +23  rota  4687 mm
     -21 ms T        D/C/E/F  92  88  93  88  komut  877/ 882  yon    +23 rota     +1 hata  +22  rota  4694 mm
     -11 ms T        D/C/E/F  93  88  93  89  komut  876/ 883  yon    +23 rota     +3 hata  +20  rota  4701 mm
      +0 ms T        D/C/E/F  94  89  92  92  komut  804/ 955  yon    +23 rota     +5 hata  +18  rota  4704 mm
     +11 ms T        D/C/E/F  97  86  86  95  komut  686/1000  yon    +22 rota     +5 hata  +17  rota  4704 mm
     +24 ms T        D/C/E/F  93  78  86 100  komut  463/1000  yon    +20 rota     +5 hata  +15  rota  4704 mm
     +35 ms T        D/C/E/F 100  92 100 100  komut  397/1000  yon    +16 rota     +5 hata  +12  rota  4704 mm
     +45 ms T        D/C/E/F  88  84  93 100  komut  578/1000  yon    +14 rota     +5 hata   +9  rota  4704 mm
     +67 ms T        D/C/E/F  81  71  72  90  komut  771/ 988  yon    +12 rota     +5 hata   +7  rota  4704 mm
     +78 ms T        D/C/E/F  85  73  82  84  komut  772/ 987  yon    +11 rota     +5 hata   +6  rota  4704 mm
     +90 ms T        D/C/E/F  94  81  86 100  komut  852/ 907  yon    +11 rota     +5 hata   +6  rota  4704 mm
    +102 ms T        D/C/E/F  88  73  75  87  komut  811/ 948  yon    +10 rota     +5 hata   +5  rota  4704 mm
    +113 ms T        D/C/E/F  78  65  70  87  komut  814/ 945  yon    +10 rota     +5 hata   +5  rota  4704 mm
    +125 ms T        D/C/E/F  78  65  68  87  komut  746/1000  yon     +9 rota     +5 hata   +4  rota  4704 mm
    +137 ms T        D/C/E/F  89  75  82 100  komut  645/1000  yon     +8 rota     +5 hata   +3  rota  4704 mm
    +148 ms T        D/C/E/F 100  85  89 100  komut  707/1000  yon     +6 rota     +5 hata   +2  rota  4704 mm
    +158 ms T        D/C/E/F  98  85  87 100  komut  771/ 988  yon     +5 rota     +5 hata   +1  rota  4704 mm
    +171 ms T        D/C/E/F 100  77  82 100  komut  741/1000  yon     +5 rota     +5 hata   -0  rota  4704 mm
    +181 ms T        D/C/E/F 100  89  87 100  komut  837/ 922  yon     +4 rota     +5 hata   -1  rota  4704 mm
    +192 ms T        D/C/E/F 100  83  91 100  komut  756/1000  yon     +3 rota     +5 hata   -1  rota  4704 mm
    +203 ms T        D/C/E/F 100  71  70  93  komut  879/ 880  yon     +3 rota     +5 hata   -2  rota  4704 mm
    +215 ms T        D/C/E/F 100  74  79  96  komut  890/ 869  yon     +3 rota     +5 hata   -2  rota  4704 mm
    +227 ms T        D/C/E/F 100  91  89 100  komut  960/ 799  yon     +3 rota     +5 hata   -2  rota  4704 mm
    +238 ms T        D/C/E/F  96  82  86  92  komut  954/ 805  yon     +4 rota     +5 hata   -1  rota  4704 mm
    +248 ms T        D/C/E/F  91  81  81  90  komut  885/ 874  yon     +4 rota     +5 hata   -1  rota  4704 mm
    +258 ms T        D/C/E/F  88  82  78  90  komut  836/ 923  yon     +4 rota     +5 hata   -1  rota  4704 mm
    +270 ms T        D/C/E/F  91  83  82  96  komut  820/ 939  yon     +3 rota     +5 hata   -2  rota  4704 mm
    +280 ms T        D/C/E/F  91  83  80  91  komut  856/ 903  yon     +3 rota     +5 hata   -2  rota  4704 mm
    +291 ms T        D/C/E/F  93  84  81  92  komut  849/ 910  yon     +3 rota     +5 hata   -2  rota  4704 mm
    +302 ms T        D/C/E/F  99  89  89  92  komut  899/ 860  yon     +3 rota     +5 hata   -2  rota  4704 mm
    +314 ms T        D/C/E/F 100  99  99 100  komut  864/ 895  yon     +2 rota     +5 hata   -2  rota  4704 mm
    +326 ms T        D/C/E/F 100  96  93  89  komut  814/ 945  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +337 ms T        D/C/E/F  89  81  78  86  komut  884/ 875  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +348 ms T        D/C/E/F 100  89  89  93  komut  881/ 878  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +360 ms T        D/C/E/F 100  99  98 100  komut  879/ 880  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +372 ms T        D/C/E/F  97  97  93  92  komut  901/ 858  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +384 ms T        D/C/E/F  84  80  80  63  komut  935/ 824  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +395 ms T        D/C/E/F  55  57  55  51  komut  898/ 861  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +407 ms T        D/C/E/F  48  52  51  46  komut  886/ 873  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +418 ms T        D/C/E/F  59  45  46  50  komut  888/ 871  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +430 ms T        D/C/E/F  85  41  43  97  komut  872/ 887  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +442 ms T        D/C/E/F 100  54  56  95  komut  879/ 880  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +454 ms T        D/C/E/F  87  89  93  84  komut  884/ 875  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +465 ms T        D/C/E/F  87  87  92  81  komut  892/ 867  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +475 ms T        D/C/E/F  87  93  96  83  komut  879/ 880  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +487 ms T        D/C/E/F  93 100 100  82  komut  847/ 912  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +499 ms SAG_BAS  D/C/E/F  60  98 100  34  komut  980/-1000  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +503 ms SAG_BIT  D/C/E/F  38  39  62  34  komut  740/ 740  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +513 ms T        D/C/E/F   0   3   8   0  komut  853/ 906  yon     +2 rota     +5 hata   -3  rota  4704 mm
    +525 ms T        D/C/E/F   0   0   2   0  komut  925/ 834  yon     +2 rota     +5 hata   -2  rota  4704 mm
    +537 ms T        D/C/E/F   0   0   0   0  komut  892/ 867  yon     +2 rota     +5 hata   -2  rota  4704 mm
    +549 ms T        D/C/E/F   0   0   0   0  komut  871/ 888  yon     +2 rota     +5 hata   -2  rota  4704 mm
    +557 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon     +3 rota     +5 hata   -2  rota  4704 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  704 |  2.5 /  0.8 |  0.0 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  707 |  2.1 /  0.8 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  637 |  5.8 /  2.0 |  0.0 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  464 | 38.2 / 15.4 |  5.2 | 0 |  56% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.45 | SOL |  +80 |  382 | 10 L90C (+0) | kose | 2/56/84/77
  2.73 | SAG |  -76 |  343 | 9 R90C (-4) | kose | 91/93/71/2
  3.45 | SAG |  -80 |  373 | 8 R90C (+2) | kose | 91/85/26/25
  4.71 | SOL |  +65 |  296 | 7 L90C (-8) | kose | 25/52/85/89
  5.89 | SOL |  +73 |  325 | 5 L90C (-7) | kose | 1/50/94/86
  6.56 | SOL |  +52 |  278 | 4 L60S (-20) | kose | 30/0/72/88
  7.37 | SAG |  -50 |  271 | 3 R60S (-14) | kose | 88/66/21/24
  8.05 | SAG |  -95 |  450 | 2 R90S (-31) | kose | 93/82/60/10
  8.71 | SOL |  +25 |  169 | 2 R90S (+179) | ters_kipirti | 24/87/93/90
  9.66 | SAG |   +0 |    4 | 1 L90S (+8) | ters_kipirti | 60/98/100/34

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 10 tetik, 3 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.45 | Sol | 2 | 56 | Yay | S viraj sonu |
| 2 | 2.73 | Sağ | 2 | 71 | Yay | S viraj 2 |
| 3 | 3.45 | Sağ | 25 | 26 | Keskin | S viraj 1 |
| 4 | 4.71 | Sol | 25 | 52 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.89 | Sol | 1 | 50 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.56 | Sol | 30 | 0 | Keskin | çapraz sonu |
| 7 | 7.37 | Sağ | 24 | 21 | Keskin | çapraz başlangıcı |
| 8 | 8.05 | Sağ | 10 | 60 | Yay | iç basamak |
| 9 | 8.71 | Sol | 24 | 87 | Yay | iç basamak |
| 10 | 9.66 | Sağ | 34 | 100 | Yay | üst kenar sonu köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.34 | 1.37 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.39 | 1.40 | Sağ | 48 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.39 | 1.40 | Sol | 47 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.44 | 1.44 | Sol | 35 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.46 | 1.46 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.47 | 1.48 | Sol | 34 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.74 | 1.75 | Sol | 24 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.77 | 1.78 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.65 | 2.67 | Sağ | 66 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.73 | 2.73 | Sağ | 38 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.75 | 2.75 | Sağ | 36 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.77 | 2.79 | Sol | 61 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.99 | 2.99 | Sağ | 57 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.02 | 3.03 | Sağ | 24 | altı | S viraj 1 | Yeni dönüş yok |
| 3.38 | 3.41 | Sağ | 56 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.44 | 3.45 | Sağ | 25 | altı | S viraj 1 | 3.45 sn dönüş başladı (okuma 25), 80° / 373 ms |
| 3.48 | 3.49 | Sağ | 28 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.75 | 3.75 | Sağ | 43 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.78 | 3.78 | Sağ | 19 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.70 | 4.71 | Sol | 25 | altı | kesikli bölümün alt köşesi | 4.71 sn dönüş başladı (okuma 25), 65° / 296 ms |
| 4.74 | 4.75 | Sol | 36 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.89 | 4.92 | Sol | 20 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.95 | 4.96 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.91 | 5.91 | Sol | 39 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.13 | 6.15 | Sol | 11 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.17 | 6.18 | Sol | 14 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.55 | 6.56 | Sol | 30 | altı | çapraz sonu | 6.56 sn dönüş başladı (okuma 30), 52° / 278 ms, keskin köşe |
| 6.59 | 6.60 | Sol | 16 | altı | çapraz sonu | Yeni dönüş yok |
| 6.73 | 6.74 | Sol | 22 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.78 | 6.79 | Sol | 36 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.37 | 7.37 | Sağ | 24 | altı | çapraz başlangıcı | 7.37 sn dönüş başladı (okuma 24), 50° / 271 ms, keskin köşe |
| 7.40 | 7.42 | Sağ | 11 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.54 | 7.56 | Sağ | 14 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.59 | 7.60 | Sağ | 11 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.04 | 8.05 | Sağ | 10 | altı | iç basamak | 8.05 sn dönüş başladı (okuma 10), 95° / 450 ms, keskin köşe |
| 8.08 | 8.08 | Sağ | 42 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.43 | 8.43 | Sağ | 69 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.45 | 8.46 | Sağ | 23 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.69 | 8.72 | Sol | 9 | altı | iç basamak | 8.71 sn dönüş başladı (okuma 24), 25° / 169 ms, keskin köşe |
| 8.80 | 8.86 | Sol | 17 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.95 | 8.97 | Sol | 23 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.54 | 9.58 | Sağ | 46 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.55 | 9.58 | Sol | 48 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.66 | 9.66 | Sağ | 34 | altı | üst kenar sonu köşesi | 9.66 sn dönüş başladı (okuma 34), 0° / 4 ms, keskin köşe |
| 9.66 | 9.66 | Sol | 38 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.7, 8 R90C 3.5, 7 L90C 4.7, 6 GAP 5.3, 5 L90C 5.9, 4 L60S 6.6, 3 R60S 7.4, 2 R90S 8.1, 1 L90S 9.1

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v21-kosu2_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v21-kosu2_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v21-kosu2_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v21-kosu2_olay1.png
