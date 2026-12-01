# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test8

Kaynak: YOGUN bellek kaydi (561 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 6.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 93, siyah 27.
Hizalama: robot ve rota yonu arasinda ortalama 2.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2096 / 14096 mm ilerledi).
Son durum: DUR. Donus 6 (kose 5, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 2.3 sn. Ani teker komut degisimi 22 (3.6/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (5.44 - 6.08 sn)
Yer: rota 2136 mm: onceki eleman 4 R60S (352 mm geride), sonraki 6 GAP (96 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +78 derece farkli
- olaydan once cizgi: -61 ms robotun SOLUNDA 16 mm, -51 ms robotun SOLUNDA 13 mm, -41 ms robotun SOLUNDA 13 mm, -31 ms robotun SOLUNDA 13 mm, -21 ms robotun SOLUNDA 2 mm
```
    -103 ms SOL      D/C/E/F   0   0  92  94  komut    0/ 880  yon    -61 rota    -71 hata  +10  rota  2128 mm
     -93 ms SOL      D/C/E/F   0   0  92 100  komut    0/ 880  yon    -59 rota    -71 hata  +12  rota  2128 mm
     -83 ms SOL      D/C/E/F   0   0 100  99  komut    0/ 880  yon    -57 rota    -71 hata  +14  rota  2128 mm
     -73 ms SOL      D/C/E/F   0   0  89  99  komut    0/ 880  yon    -55 rota    -72 hata  +17  rota  2128 mm
     -61 ms SOL      D/C/E/F   0   0  26 100  komut    0/ 880  yon    -52 rota    -71 hata  +19  rota  2128 mm
     -51 ms SOL      D/C/E/F   0   0   0 100  komut    0/ 880  yon    -50 rota    -72 hata  +22  rota  2130 mm
     -41 ms SOL      D/C/E/F   0   0   0 100  komut    0/ 880  yon    -48 rota    -74 hata  +26  rota  2134 mm
     -31 ms SOL      D/C/E/F   0   0   0 100  komut    0/ 880  yon    -46 rota    -74 hata  +28  rota  2136 mm
     -21 ms SOL      D/C/E/F   0   0   0  17  komut    0/ 880  yon    -43 rota    -71 hata  +28  rota  2136 mm
     -10 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -41 rota    -69 hata  +28  rota  2136 mm
      +0 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -38  (ROTADAN KOPUK)
     +10 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -36  (ROTADAN KOPUK)
     +20 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -33  (ROTADAN KOPUK)
     +31 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -31  (ROTADAN KOPUK)
     +41 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -28  (ROTADAN KOPUK)
     +51 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -25  (ROTADAN KOPUK)
     +61 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -23  (ROTADAN KOPUK)
     +71 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -20  (ROTADAN KOPUK)
     +82 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -17  (ROTADAN KOPUK)
     +86 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -16  (ROTADAN KOPUK)
     +93 ms SOL_BIT  D/C/E/F   0   0   0   0  komut  940/ 940  yon    -15  (ROTADAN KOPUK)
    +103 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    -12  (ROTADAN KOPUK)
    +113 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    -10  (ROTADAN KOPUK)
    +124 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     -7  (ROTADAN KOPUK)
    +135 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     -5  (ROTADAN KOPUK)
    +146 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     -3  (ROTADAN KOPUK)
    +156 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     -1  (ROTADAN KOPUK)
    +166 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +1  (ROTADAN KOPUK)
    +176 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +2  (ROTADAN KOPUK)
    +186 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +3  (ROTADAN KOPUK)
    +196 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +4  (ROTADAN KOPUK)
    +207 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +4  (ROTADAN KOPUK)
    +217 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +5  (ROTADAN KOPUK)
    +227 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +6  (ROTADAN KOPUK)
    +238 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +6  (ROTADAN KOPUK)
    +248 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +7  (ROTADAN KOPUK)
    +258 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +7  (ROTADAN KOPUK)
    +268 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +7  (ROTADAN KOPUK)
    +278 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +8  (ROTADAN KOPUK)
    +288 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +8  (ROTADAN KOPUK)
    +300 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +9  (ROTADAN KOPUK)
    +310 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +9  (ROTADAN KOPUK)
    +320 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +9  (ROTADAN KOPUK)
    +330 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +10  (ROTADAN KOPUK)
    +341 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +10  (ROTADAN KOPUK)
    +351 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +10  (ROTADAN KOPUK)
    +362 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +11  (ROTADAN KOPUK)
    +373 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +11  (ROTADAN KOPUK)
    +384 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +12  (ROTADAN KOPUK)
    +394 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +12  (ROTADAN KOPUK)
    +404 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +12  (ROTADAN KOPUK)
    +414 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +13  (ROTADAN KOPUK)
    +424 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +13  (ROTADAN KOPUK)
    +435 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +13  (ROTADAN KOPUK)
    +445 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +455 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +465 ms K        D/C/E/F   0   1   0   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +485 ms K        D/C/E/F   1   1   2   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +495 ms K        D/C/E/F   1   0   0   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +505 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +15  (ROTADAN KOPUK)
    +515 ms K        D/C/E/F   1   1   0   0  komut  940/ 940  yon    +15  (ROTADAN KOPUK)
    +525 ms K        D/C/E/F   0   1   0   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +535 ms K        D/C/E/F   2   0   0   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +545 ms K        D/C/E/F   1   0   0   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +555 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +565 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +14  (ROTADAN KOPUK)
    +575 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +13  (ROTADAN KOPUK)
    +585 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +13  (ROTADAN KOPUK)
    +595 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    +12  (ROTADAN KOPUK)
    +607 ms T        D/C/E/F   0   0   0   0  komut  896/ 863  yon    +12  (ROTADAN KOPUK)
    +619 ms T        D/C/E/F   0   0   0   0  komut 1000/ 861  yon    +13  (ROTADAN KOPUK)
    +629 ms T        D/C/E/F   0   0   0   0  komut 1000/ 823  yon    +13  (ROTADAN KOPUK)
    +641 ms T        D/C/E/F   0   0   0   0  komut 1000/ 778  yon    +14  (ROTADAN KOPUK)
    +645 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon    +15  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  641 |  5.8 /  1.9 |  5.6 | 2 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  698 |  2.1 /  0.6 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.96 | SAG |  -91 |  532 | 1 R90S (-49) | kose | 92/92/30/0
  1.98 | SOL |  +83 |  432 | 2 L90S (-40) | kose | 11/70/22/88
  2.78 | SOL |  +56 |  319 | 3 L60S (-26) | kose | 9/36/95/85
  3.75 | SAG |  -48 |  296 | 4 R60S (-18) | kose | 89/85/32/21
  4.52 | SAG |  -63 |  355 | 5 R90C (-11) | kose | 97/96/77/30
  5.18 | SOL |  +59 |  346 | 6 GAP (-104) | duzeltme | 7/87/43/90

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 3 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.96 | Sağ | 0 | 30 | Keskin | üst kenar sonu köşesi |
| 2 | 1.98 | Sol | 11 | 70 | Yay | iç basamak |
| 3 | 2.78 | Sol | 9 | 36 | Keskin | çapraz başlangıcı |
| 4 | 3.75 | Sağ | 21 | 32 | Keskin | çapraz sonu |
| 5 | 4.52 | Sağ | 30 | 77 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.18 | Sol | 7 | 87 | Yay | kesikli bölüm |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.09 | 0.11 | Sol | 71 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.09 | 0.12 | Sağ | 65 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.30 | 0.31 | Sağ | 73 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.95 | 0.95 | Sağ | 52 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 0.98 | 0.98 | Sağ | 31 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.38 | 1.39 | Sağ | 27 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.42 | 1.42 | Sağ | 39 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.62 | 1.65 | Sağ | 69 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 1.98 | 1.98 | Sol | 11 | altı | iç basamak | 1.98 sn dönüş başladı (okuma 11), 83° / 432 ms, keskin köşe |
| 2.00 | 2.00 | Sol | 15 | altı | iç basamak | Yeni dönüş yok |
| 2.33 | 2.33 | Sol | 60 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.36 | 2.36 | Sol | 39 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.55 | 2.58 | Sağ | 69 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 2.78 | 2.78 | Sol | 9 | altı | çapraz başlangıcı | 2.78 sn dönüş başladı (okuma 9), 56° / 319 ms, keskin köşe |
| 2.81 | 2.81 | Sol | 46 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 3.00 | 3.00 | Sol | 24 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 3.04 | 3.05 | Sol | 21 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 3.22 | 3.29 | Sağ | 60 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 3.24 | 3.26 | Sol | 71 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 3.31 | 3.31 | Sağ | 74 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 3.38 | 3.38 | Sağ | 74 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 3.67 | 3.75 | Sağ | 21 | altı | çapraz sonu | 3.75 sn dönüş başladı (okuma 21), 48° / 296 ms, keskin köşe |
| 3.79 | 3.81 | Sağ | 18 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 3.93 | 3.95 | Sağ | 19 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 3.99 | 4.00 | Sağ | 20 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 4.13 | 4.13 | Sağ | 73 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 4.51 | 4.52 | Sağ | 30 | altı | sağ üst yuvarlak köşe | 4.52 sn dönüş başladı (okuma 30), 63° / 355 ms |
| 4.56 | 4.58 | Sağ | 9 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 4.77 | 4.78 | Sağ | 47 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 4.83 | 4.84 | Sağ | 23 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.18 | 5.18 | Sol | 44 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.25 | 5.27 | Sağ | 33 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.31 | 5.31 | Sağ | 30 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.42 | 5.42 | Sağ | 17 | altı | kesikli bölüm | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 1.1, 2 L90S 2.1, 3 L60S 2.8, 4 R60S 3.8, 5 R90C 4.6

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test8/2026-12-01-kuzeyking-yarisma-saha-gap-test8_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test8/2026-12-01-kuzeyking-yarisma-saha-gap-test8_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test8/2026-12-01-kuzeyking-yarisma-saha-gap-test8_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test8/2026-12-01-kuzeyking-yarisma-saha-gap-test8_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test8/2026-12-01-kuzeyking-yarisma-saha-gap-test8_olay1.png
