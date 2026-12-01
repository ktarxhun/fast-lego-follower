# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test5

Kaynak: YOGUN bellek kaydi (499 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 5.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 89, siyah 31.
Hizalama: robot ve rota yonu arasinda ortalama 3.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2072 / 14096 mm ilerledi).
Son durum: DUR. Donus 7 (kose 5, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 1), donuslerde toplam 2.2 sn. Ani teker komut degisimi 28 (5.2/sn).

## Kritik olaylar

### 1. TERS_DONUS + ROTADAN_KOPMA  (4.81 - 5.38 sn)
Yer: rota 2104 mm: onceki eleman 4 R60S (320 mm geride), sonraki 6 GAP (128 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +81 derece farkli
- robot SOL dondu (+59 derece, 262 ms); burada beklenen eleman 5 R90C (-87 derece)
- donusu tetikleyen okuma D/C/E/F = 0/43/98/94
- olaydan once cizgi: -50 ms robotun SOLUNDA 18 mm, -39 ms robotun SOLUNDA 17 mm, -29 ms robotun SOLUNDA 25 mm, -17 ms robotun SOLUNDA 30 mm, -5 ms robotun SOLUNDA 35 mm
```
    -108 ms SAG_BIT  D/C/E/F   0  47 100  90  komut -500/1000  yon    -54 rota    -54 hata   -0  rota  2093 mm
     -97 ms T        D/C/E/F   0  56  94  79  komut  280/1000  yon    -56 rota    -56 hata   -0  rota  2097 mm
     -85 ms T        D/C/E/F   0  69  93  80  komut  403/1000  yon    -59 rota    -59 hata   -0  rota  2102 mm
     -73 ms T        D/C/E/F   0  81  94  95  komut  546/1000  yon    -61 rota    -60 hata   -1  rota  2104 mm
     -61 ms T        D/C/E/F   0  78  93  77  komut  639/1000  yon    -63 rota    -60 hata   -2  rota  2104 mm
     -50 ms T        D/C/E/F   0  72  84  58  komut  716/1000  yon    -64 rota    -60 hata   -4  rota  2104 mm
     -39 ms T        D/C/E/F   0  71  83  57  komut  826/1000  yon    -64 rota    -60 hata   -4  rota  2104 mm
     -29 ms T        D/C/E/F   0  78  91  70  komut  813/1000  yon    -64 rota    -60 hata   -4  rota  2104 mm
     -17 ms T        D/C/E/F   0  77  96  78  komut  825/1000  yon    -64 rota    -60 hata   -4  rota  2104 mm
      -5 ms T        D/C/E/F   0  64  98  94  komut  721/1000  yon    -63 rota    -60 hata   -3  rota  2104 mm
      +0 ms SOL_BAS  D/C/E/F   0  43  98  94  komut -1000/1000  yon    -63 rota    -60 hata   -3  rota  2104 mm
     +13 ms SOL      D/C/E/F   0  13  93  79  komut    0/1000  yon    -62 rota    -60 hata   -2  rota  2104 mm
     +24 ms SOL      D/C/E/F   0   0  96  74  komut    0/1000  yon    -61 rota    -60 hata   -1  rota  2104 mm
     +34 ms SOL      D/C/E/F   0   0 100  80  komut    0/1000  yon    -60 rota    -60 hata   +0  rota  2104 mm
     +46 ms SOL      D/C/E/F   0   0 100  89  komut    0/1000  yon    -58 rota    -60 hata   +2  rota  2104 mm
     +56 ms SOL      D/C/E/F   0   0 100  79  komut    0/1000  yon    -57 rota    -60 hata   +3  rota  2104 mm
     +66 ms SOL      D/C/E/F   0   0  39  78  komut    0/1000  yon    -55 rota    -60 hata   +5  rota  2104 mm
     +76 ms SOL      D/C/E/F   0   0   0  78  komut    0/1000  yon    -53 rota    -60 hata   +7  rota  2104 mm
     +86 ms SOL      D/C/E/F   0   0   0  83  komut    0/1000  yon    -51 rota    -60 hata   +9  rota  2104 mm
     +96 ms SOL      D/C/E/F   0   0   0  87  komut    0/1000  yon    -49 rota    -60 hata  +11  rota  2104 mm
    +106 ms SOL      D/C/E/F   0   0   0  37  komut    0/1000  yon    -47 rota    -60 hata  +13  rota  2104 mm
    +116 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -45 rota    -60 hata  +16  rota  2104 mm
    +126 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -42 rota    -60 hata  +18  rota  2104 mm
    +136 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -40 rota    -60 hata  +20  rota  2104 mm
    +146 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -37 rota    -63 hata  +26  rota  2108 mm
    +156 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -35 rota    -65 hata  +30  rota  2112 mm
    +167 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -31 rota    -62 hata  +30  rota  2112 mm
    +177 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -29 rota    -59 hata  +30  rota  2112 mm
    +187 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -26  (ROTADAN KOPUK)
    +206 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -25  (ROTADAN KOPUK)
    +218 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -17  (ROTADAN KOPUK)
    +229 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -14  (ROTADAN KOPUK)
    +239 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon    -11  (ROTADAN KOPUK)
    +249 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon     -8  (ROTADAN KOPUK)
    +256 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon     -6  (ROTADAN KOPUK)
    +262 ms SOL_BIT  D/C/E/F   0   0   0   0  komut 1000/1000  yon     -4  (ROTADAN KOPUK)
    +272 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -1  (ROTADAN KOPUK)
    +282 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     +2  (ROTADAN KOPUK)
    +292 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     +5  (ROTADAN KOPUK)
    +302 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     +7  (ROTADAN KOPUK)
    +313 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +10  (ROTADAN KOPUK)
    +323 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +12  (ROTADAN KOPUK)
    +333 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +13  (ROTADAN KOPUK)
    +343 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +15  (ROTADAN KOPUK)
    +353 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +16  (ROTADAN KOPUK)
    +363 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +17  (ROTADAN KOPUK)
    +373 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +18  (ROTADAN KOPUK)
    +383 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +19  (ROTADAN KOPUK)
    +393 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +19  (ROTADAN KOPUK)
    +403 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +20  (ROTADAN KOPUK)
    +413 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +21  (ROTADAN KOPUK)
    +425 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +21  (ROTADAN KOPUK)
    +435 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +21  (ROTADAN KOPUK)
    +445 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +22  (ROTADAN KOPUK)
    +455 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +22  (ROTADAN KOPUK)
    +465 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +22  (ROTADAN KOPUK)
    +475 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +23  (ROTADAN KOPUK)
    +485 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +23  (ROTADAN KOPUK)
    +497 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +24  (ROTADAN KOPUK)
    +507 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +24  (ROTADAN KOPUK)
    +517 ms T        D/C/E/F   0   0   0   0  komut  986/ 893  yon    +24  (ROTADAN KOPUK)
    +527 ms T        D/C/E/F   0   0   0   0  komut 1000/ 952  yon    +24  (ROTADAN KOPUK)
    +538 ms T        D/C/E/F   0   0   0   0  komut 1000/ 952  yon    +25  (ROTADAN KOPUK)
    +548 ms T        D/C/E/F   0   0   0   0  komut 1000/ 958  yon    +25  (ROTADAN KOPUK)
    +558 ms T        D/C/E/F   0   0   0   0  komut 1000/ 963  yon    +25  (ROTADAN KOPUK)
    +562 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon    +25  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  505 | 40.3 / 11.5 |  6.0 | 1 |  42% | 1
 3 L60S  ->  4 R60S  |  396 |  719 |  4.8 /  1.7 |  3.7 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.94 | SAG | -108 |  532 | 1 R90S (-45) | kose | 87/91/58/0
  1.70 | SOL |  +25 |  170 | 1 R90S (+212) | ters_kipirti | 32/94/100/95
  2.00 | SOL |  +70 |  351 | 2 L90S (-18) | kose | 17/17/0/89
  2.73 | SOL |  +56 |  284 | 3 L60S (-12) | kose | 20/19/95/79
  3.63 | SAG |  -61 |  345 | 4 R60S (-33) | kose | 92/89/0/25
  4.41 | SAG |  -49 |  293 | 5 R90C (+15) | kose | 90/77/55/20
  4.81 | SOL |  +59 |  262 | 5 R90C (+112) | TERS | 0/43/98/94

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 7 tetik, 4 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.94 | Sağ | 0 | 58 | Yay | üst kenar sonu köşesi |
| 2 | 1.70 | Sol | 32 | 94 | Yay | üst kenar sonu köşesi |
| 3 | 2.00 | Sol | 17 | 17 | Keskin | iç basamak |
| 4 | 2.73 | Sol | 20 | 19 | Keskin | çapraz başlangıcı |
| 5 | 3.63 | Sağ | 25 | 0 | Keskin | çapraz sonu |
| 6 | 4.41 | Sağ | 20 | 55 | Yay | sağ üst yuvarlak köşe |
| 7 | 4.81 | Sol | 0 | 43 | Keskin | sağ üst yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.05 | 0.05 | Sağ | 74 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.07 | 0.17 | Sağ | 60 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.08 | 0.08 | Sol | 74 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.13 | 0.14 | Sol | 70 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.93 | 0.93 | Sağ | 35 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 0.96 | 0.96 | Sağ | 55 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.39 | 1.39 | Sağ | 32 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.42 | 1.42 | Sağ | 40 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 1.61 | 1.64 | Sol | 70 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 1.62 | 1.64 | Sağ | 70 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 1.67 | 1.72 | Sol | 10 | altı | üst kenar sonu köşesi | 1.70 sn dönüş başladı (okuma 32), 25° / 170 ms, keskin köşe |
| 1.77 | 1.80 | Sol | 10 | altı | iç basamak | Yeni dönüş yok |
| 1.99 | 2.00 | Sol | 17 | altı | iç basamak | 2.00 sn dönüş başladı (okuma 17), 70° / 351 ms, keskin köşe |
| 2.03 | 2.03 | Sol | 46 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 2.28 | 2.28 | Sol | 38 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.31 | 2.31 | Sol | 62 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.52 | 2.55 | Sağ | 71 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 2.73 | 2.73 | Sol | 20 | altı | çapraz başlangıcı | 2.73 sn dönüş başladı (okuma 20), 56° / 284 ms, keskin köşe |
| 2.76 | 2.77 | Sol | 24 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 2.92 | 2.94 | Sol | 8 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 2.96 | 2.97 | Sol | 25 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 3.15 | 3.22 | Sağ | 70 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 3.38 | 3.39 | Sağ | 74 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 3.62 | 3.63 | Sağ | 25 | altı | çapraz sonu | 3.63 sn dönüş başladı (okuma 25), 61° / 345 ms, keskin köşe |
| 3.66 | 3.67 | Sağ | 22 | altı | çapraz sonu | Yeni dönüş yok |
| 3.89 | 3.89 | Sağ | 71 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 3.93 | 3.94 | Sağ | 32 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 4.08 | 4.09 | Sağ | 72 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 4.13 | 4.17 | Sağ | 73 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 4.40 | 4.41 | Sağ | 20 | altı | sağ üst yuvarlak köşe | 4.41 sn dönüş başladı (okuma 20), 49° / 293 ms |
| 4.46 | 4.46 | Sağ | 38 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 4.56 | 4.57 | Sol | 15 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 4.76 | 4.78 | Sağ | 57 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 4.84 | 4.84 | Sağ | 74 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 4.92 | 4.92 | Sağ | 37 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 1.0, 2 L90S 2.0, 3 L60S 2.8, 4 R60S 3.7, 5 R90C 4.4

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test5/2026-12-01-kuzeyking-yarisma-saha-gap-test5_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test5/2026-12-01-kuzeyking-yarisma-saha-gap-test5_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test5/2026-12-01-kuzeyking-yarisma-saha-gap-test5_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test5/2026-12-01-kuzeyking-yarisma-saha-gap-test5_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test5/2026-12-01-kuzeyking-yarisma-saha-gap-test5_olay1.png
