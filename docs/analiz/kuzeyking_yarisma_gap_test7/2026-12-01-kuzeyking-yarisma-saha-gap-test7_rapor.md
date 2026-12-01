# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test7

Kaynak: YOGUN bellek kaydi (529 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 5.8 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 94, siyah 21.
Hizalama: robot ve rota yonu arasinda ortalama 2.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2096 / 14096 mm ilerledi).
Son durum: DUR. Donus 6 (kose 5, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 2.1 sn. Ani teker komut degisimi 25 (4.3/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (5.31 - 5.76 sn)
Yer: rota 2136 mm: onceki eleman 4 R60S (352 mm geride), sonraki 6 GAP (96 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +78 derece farkli
- olaydan once cizgi: -62 ms robotun SOLUNDA 26 mm, -52 ms robotun SOLUNDA 16 mm, -42 ms robotun SOLUNDA 13 mm, -30 ms robotun SOLUNDA 13 mm, -20 ms robotun SOLUNDA 1 mm
```
    -103 ms SOL      D/C/E/F   0   5 100  94  komut    0/ 880  yon    -64 rota    -73 hata   +9  rota  2128 mm
     -92 ms SOL      D/C/E/F   0   0 100  97  komut    0/ 880  yon    -62 rota    -73 hata  +11  rota  2128 mm
     -82 ms SOL      D/C/E/F   0   0 100  92  komut    0/ 880  yon    -60 rota    -73 hata  +12  rota  2128 mm
     -72 ms SOL      D/C/E/F   0   0 100  91  komut    0/ 880  yon    -59 rota    -73 hata  +15  rota  2128 mm
     -62 ms SOL      D/C/E/F   0   0  86  92  komut    0/ 880  yon    -56 rota    -73 hata  +17  rota  2128 mm
     -52 ms SOL      D/C/E/F   0   0  22  94  komut    0/ 880  yon    -54 rota    -73 hata  +19  rota  2128 mm
     -42 ms SOL      D/C/E/F   0   0   0 100  komut    0/ 880  yon    -52 rota    -74 hata  +22  rota  2130 mm
     -30 ms SOL      D/C/E/F   0   0   0 100  komut    0/ 880  yon    -49 rota    -76 hata  +27  rota  2134 mm
     -20 ms SOL      D/C/E/F   0   0   0  12  komut    0/ 880  yon    -47 rota    -76 hata  +29  rota  2136 mm
     -10 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -45 rota    -73 hata  +29  rota  2136 mm
      +0 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -42  (ROTADAN KOPUK)
     +11 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -40  (ROTADAN KOPUK)
     +21 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -37  (ROTADAN KOPUK)
     +31 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -35  (ROTADAN KOPUK)
     +41 ms SOL      D/C/E/F   1   0   0   0  komut    0/ 880  yon    -32  (ROTADAN KOPUK)
     +51 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -29  (ROTADAN KOPUK)
     +61 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -27  (ROTADAN KOPUK)
     +71 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -24  (ROTADAN KOPUK)
     +81 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -21  (ROTADAN KOPUK)
     +89 ms SOL      D/C/E/F   0   0   0   0  komut    0/ 880  yon    -19  (ROTADAN KOPUK)
     +94 ms SOL_BIT  D/C/E/F   0   0   0   0  komut  940/ 940  yon    -18  (ROTADAN KOPUK)
    +104 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    -15  (ROTADAN KOPUK)
    +114 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    -13  (ROTADAN KOPUK)
    +124 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon    -10  (ROTADAN KOPUK)
    +134 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     -8  (ROTADAN KOPUK)
    +146 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     -6  (ROTADAN KOPUK)
    +156 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     -4  (ROTADAN KOPUK)
    +166 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     -2  (ROTADAN KOPUK)
    +176 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     -1  (ROTADAN KOPUK)
    +187 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +0  (ROTADAN KOPUK)
    +197 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +1  (ROTADAN KOPUK)
    +208 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +2  (ROTADAN KOPUK)
    +218 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +2  (ROTADAN KOPUK)
    +228 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +3  (ROTADAN KOPUK)
    +238 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +4  (ROTADAN KOPUK)
    +249 ms K        D/C/E/F   2   0   0   0  komut  940/ 940  yon     +4  (ROTADAN KOPUK)
    +259 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +4  (ROTADAN KOPUK)
    +269 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +5  (ROTADAN KOPUK)
    +279 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +5  (ROTADAN KOPUK)
    +289 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +5  (ROTADAN KOPUK)
    +299 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +6  (ROTADAN KOPUK)
    +311 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +6  (ROTADAN KOPUK)
    +321 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +6  (ROTADAN KOPUK)
    +332 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +6  (ROTADAN KOPUK)
    +342 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +7  (ROTADAN KOPUK)
    +352 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +7  (ROTADAN KOPUK)
    +363 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +7  (ROTADAN KOPUK)
    +374 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +8  (ROTADAN KOPUK)
    +384 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +8  (ROTADAN KOPUK)
    +395 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon     +8  (ROTADAN KOPUK)
    +407 ms T        D/C/E/F   0   0   0   0  komut  925/ 834  yon     +9  (ROTADAN KOPUK)
    +418 ms T        D/C/E/F   0   0   0   0  komut 1000/ 858  yon     +9  (ROTADAN KOPUK)
    +428 ms T        D/C/E/F   0   0   0   0  komut 1000/ 835  yon    +10  (ROTADAN KOPUK)
    +438 ms T        D/C/E/F   0   0   0   0  komut 1000/ 871  yon    +10  (ROTADAN KOPUK)
    +449 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon    +11  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  627 |  9.7 /  3.0 | 10.4 | 2 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  637 |  9.9 /  3.1 | 11.1 | 3 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.93 | SAG |  -85 |  501 | 1 R90S (+0) | kose | 96/19/70/16
  1.94 | SOL |  +80 |  425 | 2 L90S (-39) | kose | 0/17/0/94
  2.72 | SOL |  +52 |  291 | 3 L60S (-33) | kose | 16/3/100/88
  3.74 | SAG |  -35 |  219 | 4 R60S (+8) | kose | 100/94/34/33
  4.44 | SAG |  -64 |  361 | 5 R90C (-16) | kose | 97/86/84/33
  5.09 | SOL |  +58 |  315 | 6 GAP (-104) | duzeltme | 25/93/100/93

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 3 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.93 | Sağ | 16 | 70 | Yay | üst kenar sonu köşesi |
| 2 | 1.94 | Sol | 0 | 17 | Keskin | iç basamak |
| 3 | 2.72 | Sol | 16 | 3 | Keskin | çapraz başlangıcı |
| 4 | 3.74 | Sağ | 33 | 34 | Keskin | çapraz sonu |
| 5 | 4.44 | Sağ | 33 | 84 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.09 | Sol | 25 | 93 | Yay | kesikli bölüm |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.93 | 0.93 | Sağ | 16 | altı | üst kenar sonu köşesi | 0.93 sn dönüş başladı (okuma 16), 85° / 501 ms, keskin köşe |
| 0.96 | 0.96 | Sağ | 56 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.32 | 1.33 | Sağ | 16 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.37 | 1.38 | Sağ | 20 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.93 | 1.93 | Sol | 54 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 1.96 | 1.96 | Sol | 44 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 2.28 | 2.29 | Sol | 11 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.32 | 2.32 | Sol | 46 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.71 | 2.72 | Sol | 16 | altı | çapraz başlangıcı | 2.72 sn dönüş başladı (okuma 16), 52° / 291 ms, keskin köşe |
| 2.75 | 2.75 | Sol | 42 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 2.92 | 2.94 | Sol | 15 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 2.97 | 2.97 | Sol | 28 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 3.46 | 3.46 | Sağ | 73 | üstü veya eşit | çapraz başlangıcı ile çapraz sonu arası | Yeni dönüş yok |
| 3.73 | 3.75 | Sağ | 14 | altı | çapraz sonu | 3.74 sn dönüş başladı (okuma 33), 35° / 219 ms, keskin köşe |
| 3.89 | 3.92 | Sağ | 14 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 4.05 | 4.05 | Sağ | 71 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 4.09 | 4.10 | Sağ | 71 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 4.44 | 4.46 | Sağ | 11 | altı | sağ üst yuvarlak köşe | 4.44 sn dönüş başladı (okuma 33), 64° / 361 ms |
| 4.50 | 4.52 | Sağ | 14 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 4.69 | 4.71 | Sağ | 24 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 4.71 | 4.78 | Sol | 53 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 4.77 | 4.78 | Sağ | 30 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.07 | 5.09 | Sol | 25 | altı | kesikli bölüm | 5.09 sn dönüş başladı (okuma 25), 58° / 315 ms |
| 5.13 | 5.14 | Sağ | 32 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.19 | 5.20 | Sağ | 30 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.29 | 5.29 | Sağ | 12 | altı | kesikli bölüm | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 0.9, 2 L90S 2.0, 3 L60S 2.8, 4 R60S 3.7, 5 R90C 4.5

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test7/2026-12-01-kuzeyking-yarisma-saha-gap-test7_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test7/2026-12-01-kuzeyking-yarisma-saha-gap-test7_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test7/2026-12-01-kuzeyking-yarisma-saha-gap-test7_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test7/2026-12-01-kuzeyking-yarisma-saha-gap-test7_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test7/2026-12-01-kuzeyking-yarisma-saha-gap-test7_olay1.png
