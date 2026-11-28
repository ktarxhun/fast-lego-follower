# Kosu analizi: 2026-11-25-pb-v1-kosu2

Kaynak: YOGUN bellek kaydi (1112 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 12.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 91, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 5308 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 11 (kose 10, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 3.0 sn. Ani teker komut degisimi 29 (2.4/sn).

## Kritik olaylar

### 1. FAZLA_YOL  (11.36 - 11.91 sn)
Yer: rota 5328 mm: onceki eleman 1 L90S (560 mm geride), sonraki 34 L90S (56 mm ileride)
- 300 mm robot yolunda rota 40 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -133 ms robotun SOLUNDA 22 mm, -129 ms robotun SOLUNDA 22 mm, -119 ms robotun SOLUNDA 19 mm, -109 ms robotun SOLUNDA 12 mm, -98 ms robotun SOLUNDA 12 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -119 ms SOL_BIT  D/C/E/F  51   1  88  91  komut  180/1000  yon    +92 rota    +93 hata   -1  rota  5328 mm
    -109 ms T        D/C/E/F  86  27  91  89  komut  437/ 834  yon    +92 rota    +93 hata   -1  rota  5328 mm
     -98 ms T        D/C/E/F  96  71  97  98  komut  669/ 634  yon    +93 rota    +93 hata   -0  rota  5328 mm
     -87 ms T        D/C/E/F  94  89  93  92  komut  796/ 539  yon    +94 rota    +93 hata   +0  rota  5328 mm
     -76 ms T        D/C/E/F 100  94  94  93  komut  764/ 603  yon    +95 rota    +93 hata   +1  rota  5328 mm
     -66 ms T        D/C/E/F  95  90  94  90  komut  778/ 621  yon    +96 rota    +93 hata   +2  rota  5328 mm
     -45 ms T        D/C/E/F  95  90  94  90  komut  787/ 644  yon    +96 rota    +93 hata   +3  rota  5328 mm
     -34 ms T        D/C/E/F  92  93  95  93  komut  757/ 706  yon    +97 rota    +93 hata   +4  rota  5328 mm
     -22 ms T        D/C/E/F  95  92  96  94  komut  763/ 732  yon    +98 rota    +93 hata   +4  rota  5328 mm
     -12 ms T        D/C/E/F  98  91  96  94  komut  776/ 743  yon    +98 rota    +93 hata   +5  rota  5328 mm
      +0 ms T        D/C/E/F  91  90  96  97  komut  731/ 788  yon    +98 rota    +93 hata   +5  rota  5328 mm
     +10 ms T        D/C/E/F  96  91  96  95  komut  775/ 744  yon    +98 rota    +93 hata   +5  rota  5328 mm
     +22 ms T        D/C/E/F  92  88  95  93  komut  723/ 796  yon    +98 rota    +93 hata   +5  rota  5328 mm
     +32 ms T        D/C/E/F  96  87  94  92  komut  730/ 789  yon    +98 rota    +93 hata   +5  rota  5328 mm
     +43 ms T        D/C/E/F  93  86  93  93  komut  739/ 780  yon    +98 rota    +93 hata   +5  rota  5328 mm
     +54 ms T        D/C/E/F  95  86  93  95  komut  742/ 777  yon    +98 rota    +93 hata   +5  rota  5328 mm
     +64 ms T        D/C/E/F  93  85  91  92  komut  745/ 774  yon    +98 rota    +93 hata   +5  rota  5328 mm
     +74 ms T        D/C/E/F  94  85  92  93  komut  739/ 780  yon    +99 rota    +93 hata   +5  rota  5328 mm
     +84 ms T        D/C/E/F  92  84  90  93  komut  746/ 773  yon    +99 rota    +93 hata   +5  rota  5328 mm
     +94 ms T        D/C/E/F  93  83  88  94  komut  782/ 737  yon    +99 rota    +93 hata   +5  rota  5328 mm
    +106 ms T        D/C/E/F  94  84  88  92  komut  773/ 746  yon    +99 rota    +93 hata   +6  rota  5328 mm
    +116 ms T        D/C/E/F  93  85  85  93  komut  765/ 754  yon    +99 rota    +93 hata   +6  rota  5328 mm
    +126 ms T        D/C/E/F  93  84  85  94  komut  760/ 759  yon    +99 rota    +93 hata   +6  rota  5328 mm
    +138 ms T        D/C/E/F  92  83  85  92  komut  759/ 760  yon    +99 rota    +93 hata   +6  rota  5328 mm
    +149 ms T        D/C/E/F  91  83  85  94  komut  758/ 761  yon    +99 rota    +93 hata   +6  rota  5328 mm
    +161 ms T        D/C/E/F  95  84  86  94  komut  772/ 747  yon    +99 rota    +93 hata   +6  rota  5331 mm
    +173 ms T        D/C/E/F  99  86  84 100  komut  601/ 918  yon    +99 rota    +93 hata   +5  rota  5337 mm
    +185 ms T        D/C/E/F 100  88  87 100  komut  462/1000  yon    +96 rota    +94 hata   +2  rota  5347 mm
    +196 ms T        D/C/E/F 100  88  91 100  komut  544/ 975  yon    +92 rota    +92 hata   -0  rota  5351 mm
    +207 ms T        D/C/E/F 100  97  95 100  komut  576/ 943  yon    +90 rota    +92 hata   -2  rota  5358 mm
    +217 ms T        D/C/E/F 100  95  99 100  komut  608/ 911  yon    +88 rota    +92 hata   -4  rota  5367 mm
    +227 ms T        D/C/E/F 100  86  92 100  komut  674/ 845  yon    +87 rota    +92 hata   -5  rota  5368 mm
    +240 ms T        D/C/E/F 100  84  87  97  komut  787/ 732  yon    +86 rota    +92 hata   -5  rota  5368 mm
    +250 ms T        D/C/E/F  91  76  73  82  komut  779/ 740  yon    +87 rota    +92 hata   -5  rota  5368 mm
    +262 ms T        D/C/E/F  77  65  61  62  komut  775/ 744  yon    +87 rota    +92 hata   -5  rota  5368 mm
    +272 ms T        D/C/E/F  73  65  65  70  komut  831/ 688  yon    +87 rota    +92 hata   -5  rota  5368 mm
    +283 ms T        D/C/E/F  77  70  67  68  komut  830/ 689  yon    +88 rota    +92 hata   -4  rota  5368 mm
    +293 ms T        D/C/E/F  73  65  65  67  komut  808/ 711  yon    +88 rota    +92 hata   -4  rota  5368 mm
    +305 ms T        D/C/E/F  84  70  70  70  komut  820/ 699  yon    +89 rota    +92 hata   -3  rota  5368 mm
    +315 ms T        D/C/E/F  85  73  72  75  komut  817/ 702  yon    +89 rota    +92 hata   -3  rota  5368 mm
    +325 ms T        D/C/E/F  72  87  75  75  komut  831/ 688  yon    +89 rota    +92 hata   -3  rota  5368 mm
    +337 ms T        D/C/E/F  37  91  86  85  komut  671/ 848  yon    +90 rota    +92 hata   -2  rota  5368 mm
    +349 ms T        D/C/E/F  74  84  89  76  komut  748/ 771  yon    +89 rota    +92 hata   -2  rota  5368 mm
    +359 ms T        D/C/E/F 100 100  90 100  komut  819/ 700  yon    +89 rota    +92 hata   -2  rota  5368 mm
    +371 ms T        D/C/E/F 100 100 100 100  komut  736/ 783  yon    +89 rota    +92 hata   -3  rota  5368 mm
    +378 ms K        D/C/E/F  33  27  13  29  komut  620/ 620  yon    +89 rota    +92 hata   -3  rota  5368 mm
    +388 ms T        D/C/E/F  60  44  18  25  komut  959/ 560  yon    +89 rota    +92 hata   -3  rota  5368 mm
    +399 ms T        D/C/E/F  28  30  14  42  komut  781/ 738  yon    +89 rota    +92 hata   -3  rota  5368 mm
    +410 ms K        D/C/E/F   6  35  16  31  komut  620/ 620  yon    +89 rota    +92 hata   -3  rota  5368 mm
    +422 ms K        D/C/E/F   0  18  17  25  komut  620/ 620  yon    +89 rota    +92 hata   -3  rota  5368 mm
    +433 ms T        D/C/E/F   0  16  15  23  komut  658/ 861  yon    +88 rota    +92 hata   -4  rota  5368 mm
    +443 ms T        D/C/E/F   0  19  18  18  komut  657/ 862  yon    +88 rota    +92 hata   -4  rota  5368 mm
    +455 ms T        D/C/E/F   0  18  28   7  komut  629/ 890  yon    +87 rota    +92 hata   -5  rota  5368 mm
    +466 ms T        D/C/E/F   0   0  63   8  komut  380/1000  yon    +86 rota    +92 hata   -6  rota  5368 mm
    +477 ms T        D/C/E/F   0   0  11   0  komut  564/ 955  yon    +85 rota    +92 hata   -7  rota  5368 mm
    +488 ms T        D/C/E/F   0   0   0   0  komut  851/ 668  yon    +84 rota    +92 hata   -7  rota  5368 mm
    +499 ms T        D/C/E/F   0   0   0   0  komut  751/ 768  yon    +84 rota    +92 hata   -8  rota  5368 mm
    +509 ms T        D/C/E/F   0   0   0   0  komut  777/ 742  yon    +84 rota    +92 hata   -7  rota  5368 mm
    +520 ms T        D/C/E/F   0   0   0   0  komut  786/ 733  yon    +85 rota    +92 hata   -7  rota  5368 mm
    +523 ms SAG_BAS  D/C/E/F   0   0   0   0  komut  880/-380  yon    +85 rota    +92 hata   -7  rota  5368 mm
    +535 ms SAG      D/C/E/F   0   0   0   0  komut  880/-380  yon    +85 rota    +92 hata   -7  rota  5368 mm
    +546 ms SAG      D/C/E/F   0   0   9   0  komut  880/-380  yon    +85 rota    +92 hata   -6  rota  5368 mm
    +556 ms SAG      D/C/E/F   0   0   0   0  komut  880/-380  yon    +86 rota    +92 hata   -7  rota  5369 mm
    +566 ms SAG      D/C/E/F   0   0   0   0  komut  880/-380  yon    +85 rota    +93 hata   -7  rota  5371 mm
    +576 ms SAG      D/C/E/F   0   0   0   0  komut  880/-220  yon    +85 rota    +92 hata   -7  rota  5371 mm
    +586 ms SAG      D/C/E/F   0   0   0   0  komut  880/-220  yon    +84 rota    +92 hata   -9  rota  5375 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  586 | 12.8 /  4.3 |  9.5 | 4 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  587 | 11.8 /  3.6 | 13.7 | 3 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  587 | 14.1 /  4.2 | 10.9 | 3 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  554 | 16.1 /  5.9 |  6.0 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  594 | 14.2 /  4.0 | 10.2 | 6 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.67 | SOL |  +60 |  283 | 10 L90C (+8) | kose | 19/40/83/79
  3.12 | SAG |  -65 |  317 | 9 R90C (+21) | kose | 93/93/17/10
  3.87 | SAG |  -62 |  306 | 8 R90C (+22) | kose | 94/85/0/34
  5.22 | SOL |  +51 |  254 | 7 L90C (-15) | kose | 15/86/92/91
  6.54 | SOL |  +59 |  283 | 5 L90C (+7) | kose | 10/43/92/87
  7.23 | SOL |  +46 |  280 | 4 L60S (-29) | kose | 23/21/82/89
  8.16 | SAG |  -50 |  298 | 3 R60S (-29) | kose | 90/78/58/14
  8.94 | SAG |  -76 |  422 | 2 R90S (-4) | kose | 98/10/64/13
  9.77 | SOL |  +77 |  419 | 1 L90S (-50) | kose | 0/33/61/90
 11.21 | SOL |   -2 |   36 | 34 L90S (-56) | kose | 31/88/79/92
 11.89 | SAG |  -13 |  136 | 34 L90S (-16) | ters_kipirti | 0/0/0/0

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 11 tetik, 7 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.67 | Sol | 19 | 40 | Keskin | S viraj sonu |
| 2 | 3.12 | Sağ | 10 | 17 | Keskin | S viraj 2 |
| 3 | 3.87 | Sağ | 34 | 0 | Keskin | S viraj 1 |
| 4 | 5.22 | Sol | 15 | 86 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.54 | Sol | 10 | 43 | Keskin | sağ üst yuvarlak köşe |
| 6 | 7.23 | Sol | 23 | 21 | Keskin | çapraz sonu |
| 7 | 8.16 | Sağ | 14 | 58 | Yay | çapraz başlangıcı |
| 8 | 8.94 | Sağ | 13 | 64 | Yay | iç basamak |
| 9 | 9.77 | Sol | 0 | 33 | Keskin | üst kenar sonu köşesi |
| 10 | 11.21 | Sol | 31 | 88 | Yay | sol üst köşe (bitişten önce) |
| 11 | 11.89 | Sağ | 0 | 0 | Keskin | sol üst köşe (bitişten önce) |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.56 | 1.58 | Sol | 61 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.60 | 1.61 | Sağ | 49 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.60 | 1.61 | Sol | 52 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.67 | 1.67 | Sol | 19 | altı | S viraj sonu | 1.67 sn dönüş başladı (okuma 19), 60° / 283 ms |
| 1.69 | 1.69 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.70 | 1.71 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.86 | 1.88 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.91 | 1.91 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.98 | 1.99 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.12 | 2.16 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.19 | 2.24 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.47 | 2.55 | Sol | 62 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.79 | 2.79 | Sol | 69 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.99 | 3.03 | Sağ | 70 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.06 | 3.09 | Sol | 61 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.12 | 3.12 | Sağ | 10 | altı | S viraj 2 | 3.12 sn dönüş başladı (okuma 10), 65° / 317 ms |
| 3.15 | 3.15 | Sağ | 45 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.35 | 3.35 | Sağ | 38 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.38 | 3.38 | Sağ | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.75 | 3.81 | Sağ | 59 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.86 | 3.88 | Sağ | 12 | altı | S viraj 1 | 3.87 sn dönüş başladı (okuma 34), 62° / 306 ms |
| 3.92 | 3.92 | Sağ | 34 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.07 | 4.08 | Sağ | 30 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.11 | 4.12 | Sağ | 19 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.21 | 5.22 | Sol | 15 | altı | kesikli bölümün alt köşesi | 5.22 sn dönüş başladı (okuma 15), 51° / 254 ms |
| 5.25 | 5.26 | Sol | 23 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.36 | 5.39 | Sol | 15 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.44 | 5.47 | Sol | 18 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.46 | 6.49 | Sol | 63 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.52 | 6.54 | Sol | 10 | altı | sağ üst yuvarlak köşe | 6.54 sn dönüş başladı (okuma 10), 59° / 283 ms |
| 6.56 | 6.57 | Sol | 17 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.72 | 6.75 | Sol | 10 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.78 | 6.79 | Sol | 30 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.22 | 7.23 | Sol | 23 | altı | çapraz sonu | 7.23 sn dönüş başladı (okuma 23), 46° / 280 ms, keskin köşe |
| 7.26 | 7.27 | Sol | 29 | altı | çapraz sonu | Yeni dönüş yok |
| 7.39 | 7.41 | Sol | 27 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.45 | 7.46 | Sol | 11 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.16 | 8.16 | Sağ | 14 | altı | çapraz başlangıcı | 8.16 sn dönüş başladı (okuma 14), 50° / 298 ms, keskin köşe |
| 8.20 | 8.21 | Sağ | 31 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.35 | 8.36 | Sağ | 40 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.40 | 8.42 | Sağ | 22 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.94 | 8.94 | Sağ | 13 | altı | iç basamak | 8.94 sn dönüş başladı (okuma 13), 76° / 422 ms, keskin köşe |
| 8.96 | 8.96 | Sağ | 37 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.29 | 9.29 | Sağ | 45 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.32 | 9.32 | Sağ | 37 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.75 | 9.75 | Sol | 36 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.78 | 9.79 | Sol | 10 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.15 | 10.15 | Sol | 40 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.14 | 11.16 | Sol | 63 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.21 | 11.21 | Sol | 31 | altı | sol üst köşe (bitişten önce) | 11.21 sn dönüş başladı (okuma 31), 2° / 36 ms, keskin köşe |
| 11.23 | 11.24 | Sol | 9 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.63 | 11.67 | Sağ | 62 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.64 | 11.64 | Sol | 73 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.66 | 11.66 | Sol | 73 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.69 | 11.71 | Sol | 37 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.74 | 11.76 | Sol | 28 | altı | sol üst köşe (bitişten önce) | Kavşak |
| 11.74 | 11.81 | Sağ | 18 | altı | sol üst köşe (bitişten önce) | Kavşak |
| 11.83 | 11.83 | Sağ | 8 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.98 | 12.00 | Sağ | 31 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.6, 9 R90C 3.1, 8 R90C 3.8, 7 L90C 5.3, 6 GAP 6.1, 5 L90C 6.5, 4 L60S 7.3, 3 R60S 8.2, 2 R90S 9.1, 1 L90S 9.9, 34 L90S 12.0

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-kosu2_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-kosu2_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-kosu2_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-kosu2_olay1.png
