# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test1

Kaynak: YOGUN bellek kaydi (453 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 4.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 81, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 5.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 1970 / 14096 mm ilerledi).
Son durum: DUR. Donus 6 (kose 5, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 1.8 sn. Ani teker komut degisimi 26 (5.3/sn).

## Kritik olaylar

### 1. FAZLA_YOL  (4.38 - 4.87 sn)
Yer: rota 2008 mm: onceki eleman 4 R60S (224 mm geride), sonraki 6 GAP (224 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -55 ms robotun SOLUNDA 29 mm, -43 ms robotun SOLUNDA 30 mm, -33 ms robotun SOLUNDA 34 mm, -23 ms robotun SOLUNDA 33 mm, -13 ms robotun SOLUNDA 32 mm
- olaydan onceki 5 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -105 ms SAG      D/C/E/F  92  70  72  78  komut 1000/   0  yon    -20 rota     -6 hata  -14  rota  2008 mm
     -95 ms SAG      D/C/E/F  81  68  69  76  komut 1000/   0  yon    -22 rota     -6 hata  -16  rota  2008 mm
     -83 ms SAG      D/C/E/F  66  74  70  80  komut 1000/   0  yon    -25 rota     -6 hata  -19  rota  2008 mm
     -73 ms SAG      D/C/E/F  40  80  72  84  komut 1000/   0  yon    -27 rota     -6 hata  -21  rota  2008 mm
     -65 ms SAG      D/C/E/F  14  80  72  81  komut 1000/   0  yon    -29 rota     -6 hata  -23  rota  2008 mm
     -55 ms SAG_BIT  D/C/E/F   0  84  71  75  komut -850/1000  yon    -32 rota     -6 hata  -25  rota  2008 mm
     -43 ms T        D/C/E/F   0  80  69  77  komut -850/1000  yon    -35 rota     -6 hata  -29  rota  2008 mm
     -33 ms T        D/C/E/F   0  77  73  85  komut -850/1000  yon    -37 rota     -6 hata  -31  rota  2008 mm
     -23 ms T        D/C/E/F   0  71  72  88  komut -850/1000  yon    -39 rota     -7 hata  -32  rota  2008 mm
     -13 ms T        D/C/E/F   0  71  71  88  komut -850/1000  yon    -41 rota     -6 hata  -35  rota  2008 mm
      +0 ms T        D/C/E/F   0  66  69  86  komut -850/1000  yon    -42 rota     -7 hata  -35  rota  2008 mm
     +12 ms T        D/C/E/F   0  70  76  89  komut -850/1000  yon    -43 rota     -7 hata  -35  rota  2008 mm
     +22 ms T        D/C/E/F   0  66  75  82  komut -850/1000  yon    -43 rota     -7 hata  -35  rota  2008 mm
     +32 ms T        D/C/E/F   0  65  71  70  komut -850/1000  yon    -42 rota     -7 hata  -35  rota  2008 mm
     +42 ms T        D/C/E/F   0  68  82  93  komut    0/1000  yon    -41 rota     -6 hata  -35  rota  2008 mm
     +52 ms T        D/C/E/F   0  52  76  85  komut    0/1000  yon    -40 rota     -5 hata  -34  rota  2008 mm
     +62 ms T        D/C/E/F   0  28  70  73  komut    0/1000  yon    -39 rota     -6 hata  -33  rota  2008 mm
     +73 ms T        D/C/E/F   0   6  69  64  komut  732/1000  yon    -37 rota     -6 hata  -31  rota  2008 mm
     +83 ms T        D/C/E/F   0   0  71  69  komut  740/1000  yon    -35 rota     -6 hata  -29  rota  2008 mm
     +95 ms T        D/C/E/F   0   0  61  68  komut  867/1000  yon    -33 rota     -6 hata  -27  rota  2008 mm
    +104 ms SOL_BAS  D/C/E/F   0   0  23  71  komut -1000/1000  yon    -31 rota     -6 hata  -25  rota  2008 mm
    +114 ms SOL      D/C/E/F   0   0   0  73  komut    0/1000  yon    -29 rota     -6 hata  -23  rota  2008 mm
    +124 ms SOL      D/C/E/F   0   0   0  56  komut    0/1000  yon    -27 rota     -6 hata  -21  rota  2008 mm
    +128 ms SOL_BIT  D/C/E/F   0   0   0   4  komut 1000/1000  yon    -26 rota     -6 hata  -20  rota  2008 mm
    +140 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -23 rota     -6 hata  -17  rota  2008 mm
    +151 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -21 rota     -6 hata  -15  rota  2008 mm
    +161 ms K        D/C/E/F   1   0   0   0  komut 1000/1000  yon    -19 rota     -6 hata  -12  rota  2008 mm
    +173 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -16 rota     -6 hata  -11  rota  2008 mm
    +183 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -15 rota     -6 hata   -8  rota  2008 mm
    +193 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -13 rota     -6 hata   -7  rota  2008 mm
    +203 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -12 rota     -6 hata   -6  rota  2008 mm
    +213 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -11 rota     -6 hata   -5  rota  2008 mm
    +224 ms K        D/C/E/F   0   1   1   1  komut 1000/1000  yon    -10 rota     -6 hata   -4  rota  2008 mm
    +234 ms K        D/C/E/F   0   1   0   0  komut 1000/1000  yon     -9 rota     -6 hata   -3  rota  2008 mm
    +245 ms K        D/C/E/F   1   0   0   0  komut 1000/1000  yon     -9 rota     -6 hata   -2  rota  2008 mm
    +255 ms K        D/C/E/F   1   0   0   0  komut 1000/1000  yon     -8 rota     -6 hata   -2  rota  2008 mm
    +265 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -7 rota     -6 hata   -1  rota  2008 mm
    +275 ms K        D/C/E/F   1   0   0   0  komut 1000/1000  yon     -7 rota     -6 hata   -1  rota  2008 mm
    +285 ms K        D/C/E/F   1   0   0   0  komut 1000/1000  yon     -7 rota     -6 hata   -0  rota  2008 mm
    +295 ms K        D/C/E/F   0   0   1   0  komut 1000/1000  yon     -6 rota     -6 hata   +0  rota  2008 mm
    +305 ms K        D/C/E/F   1   0   1   0  komut 1000/1000  yon     -5 rota     -6 hata   +1  rota  2008 mm
    +315 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -5 rota     -6 hata   +1  rota  2008 mm
    +325 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -4 rota     -6 hata   +2  rota  2008 mm
    +335 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -4 rota     -6 hata   +2  rota  2008 mm
    +345 ms K        D/C/E/F   0   0   1   0  komut 1000/1000  yon     -4 rota     -6 hata   +2  rota  2008 mm
    +355 ms K        D/C/E/F   0   0   0   1  komut 1000/1000  yon     -3 rota     -6 hata   +3  rota  2008 mm
    +366 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -3 rota     -6 hata   +3  rota  2008 mm
    +378 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -3 rota     -6 hata   +3  rota  2008 mm
    +388 ms K        D/C/E/F   0   0   0   1  komut 1000/1000  yon     -2 rota     -6 hata   +4  rota  2008 mm
    +398 ms K        D/C/E/F   0   0   0   1  komut 1000/1000  yon     -2 rota     -6 hata   +4  rota  2008 mm
    +408 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -2 rota     -6 hata   +4  rota  2008 mm
    +419 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -2 rota     -6 hata   +5  rota  2008 mm
    +429 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -1 rota     -6 hata   +5  rota  2008 mm
    +440 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -1 rota     -6 hata   +5  rota  2008 mm
    +451 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -0 rota     -6 hata   +6  rota  2008 mm
    +462 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     -0 rota     -6 hata   +6  rota  2008 mm
    +472 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     +0 rota     -6 hata   +7  rota  2008 mm
    +482 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon     +1 rota     -6 hata   +7  rota  2008 mm
    +494 ms T        D/C/E/F   0   0   0   0  komut 1000/ 941  yon     +1 rota     -6 hata   +7  rota  2008 mm
    +504 ms T        D/C/E/F   0   0   0   0  komut 1000/ 943  yon     +2 rota     -6 hata   +8  rota  2008 mm
    +516 ms T        D/C/E/F   0   0   0   0  komut 1000/ 955  yon     +2 rota     -6 hata   +8  rota  2008 mm
    +527 ms T        D/C/E/F   0   0   0   0  komut 1000/ 966  yon     +2 rota     -6 hata   +8  rota  2008 mm
    +531 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon     +2 rota     -7 hata   +9  rota  2010 mm
```

## Kavsaklar
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  662 | 21.8 /  7.0 |  5.4 | 1 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  630 | 14.9 /  5.0 |  3.9 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.80 | SAG | -101 |  498 | 1 R90S (-39) | kose | 87/77/54/25
  1.73 | SOL |  +89 |  417 | 2 L90S (-40) | kose | 32/73/6/80
  2.54 | SOL |  +48 |  256 | 3 L60S (+12) | kose | 6/78/86/80
  3.38 | SAG |  -59 |  336 | 4 R60S (-37) | kose | 99/73/41/5
  4.10 | SAG |  -34 |  223 | 5 R90C (-28) | kose | 92/72/64/24
  4.48 | SOL |   +5 |   24 | 5 R90C (+16) | ters_kipirti | 0/0/23/71

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.80 | Sağ | 25 | 54 | Yay | üst kenar sonu köşesi |
| 2 | 1.73 | Sol | 32 | 73 | Yay | iç basamak |
| 3 | 2.54 | Sol | 6 | 78 | Yay | çapraz başlangıcı |
| 4 | 3.38 | Sağ | 5 | 41 | Keskin | çapraz sonu |
| 5 | 4.10 | Sağ | 24 | 64 | Yay | sağ üst yuvarlak köşe |
| 6 | 4.48 | Sol | 0 | 0 | Keskin | sağ üst yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.13 | Sol | 65 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.09 | 0.12 | Sağ | 68 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.21 | 0.21 | Sol | 74 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.80 | 0.80 | Sağ | 25 | altı | üst kenar sonu köşesi | 0.80 sn dönüş başladı (okuma 25), 101° / 498 ms, keskin köşe |
| 0.83 | 0.83 | Sağ | 57 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.21 | 1.22 | Sağ | 16 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.24 | 1.25 | Sağ | 11 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.43 | 1.45 | Sağ | 69 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 1.44 | 1.46 | Sol | 72 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 1.73 | 1.73 | Sol | 32 | altı | iç basamak | 1.73 sn dönüş başladı (okuma 32), 89° / 417 ms, keskin köşe |
| 1.76 | 1.76 | Sol | 54 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 2.08 | 2.08 | Sol | 19 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.10 | 2.12 | Sol | 8 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.27 | 2.32 | Sol | 69 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 2.38 | 2.39 | Sağ | 72 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 2.38 | 2.39 | Sol | 71 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 2.53 | 2.53 | Sol | 37 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 2.58 | 2.58 | Sol | 33 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 2.70 | 2.72 | Sol | 20 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 2.75 | 2.75 | Sol | 37 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 2.82 | 2.83 | Sağ | 72 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 2.88 | 2.89 | Sağ | 73 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 2.91 | 2.97 | Sağ | 69 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 2.96 | 2.97 | Sol | 71 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 3.05 | 3.08 | Sağ | 73 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 3.14 | 3.14 | Sağ | 73 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 3.24 | 3.31 | Sağ | 72 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 3.40 | 3.41 | Sağ | 15 | altı | çapraz sonu | Yeni dönüş yok |
| 3.63 | 3.64 | Sağ | 26 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 3.67 | 3.70 | Sağ | 15 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 3.72 | 3.75 | Sol | 70 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 3.78 | 3.79 | Sol | 74 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 3.79 | 3.81 | Sağ | 70 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 3.84 | 3.84 | Sağ | 72 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 3.84 | 3.85 | Sol | 69 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 3.87 | 3.90 | Sağ | 65 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 3.87 | 3.90 | Sol | 66 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 4.09 | 4.10 | Sağ | 24 | altı | sağ üst yuvarlak köşe | 4.10 sn dönüş başladı (okuma 24), 34° / 223 ms |
| 4.14 | 4.16 | Sağ | 28 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 4.29 | 4.31 | Sol | 14 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 4.41 | 4.41 | Sağ | 70 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 4.44 | 4.50 | Sağ | 56 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 0.9, 2 L90S 1.8, 3 L60S 2.5, 4 R60S 3.5, 5 R90C 4.2

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test1/2026-12-01-kuzeyking-yarisma-saha-gap-test1_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test1/2026-12-01-kuzeyking-yarisma-saha-gap-test1_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test1/2026-12-01-kuzeyking-yarisma-saha-gap-test1_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test1/2026-12-01-kuzeyking-yarisma-saha-gap-test1_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test1/2026-12-01-kuzeyking-yarisma-saha-gap-test1_olay1.png
