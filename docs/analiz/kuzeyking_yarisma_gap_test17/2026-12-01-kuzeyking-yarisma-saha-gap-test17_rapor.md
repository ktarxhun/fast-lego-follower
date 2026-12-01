# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test17

Kaynak: YOGUN bellek kaydi (535 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 6.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 97, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 3.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2688 / 14096 mm ilerledi).
Son durum: DUR. Donus 5 (kose 4, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 2.2 sn. Ani teker komut degisimi 21 (3.5/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (5.64 - 6.05 sn)
Yer: rota 2728 mm: onceki eleman 7 L90C (188 mm geride), sonraki 5 L90C (384 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -101 derece farkli
- olaydan once cizgi: -67 ms robotun SOLUNDA 29 mm, -56 ms robotun SOLUNDA 35 mm, -45 ms robotun SOLUNDA 36 mm, -34 ms robotun SOLUNDA 35 mm, -23 ms robotun SOLUNDA 25 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -108 ms SAG      D/C/E/F  96  78 100  94  komut  880/   0  yon    -19 rota     -7 hata  -13  rota  2706 mm
     -98 ms SAG      D/C/E/F  96  65  99  92  komut  880/   0  yon    -22 rota     -6 hata  -15  rota  2709 mm
     -88 ms SAG      D/C/E/F  96  58  98  93  komut  880/   0  yon    -24 rota     -7 hata  -17  rota  2711 mm
     -77 ms SAG      D/C/E/F  94  74  99  92  komut  880/   0  yon    -26 rota     -5 hata  -21  rota  2716 mm
     -67 ms SAG      D/C/E/F  66  92  98  93  komut  880/   0  yon    -29 rota     -6 hata  -23  rota  2718 mm
     -56 ms SAG      D/C/E/F  12  93  98  92  komut  880/   0  yon    -32 rota     -6 hata  -25  rota  2721 mm
     -45 ms SAG      D/C/E/F   2  93  98  93  komut  880/   0  yon    -34 rota     -5 hata  -29  rota  2725 mm
     -34 ms SAG      D/C/E/F  30  95  98  93  komut  880/   0  yon    -37 rota     -5 hata  -31  rota  2728 mm
     -23 ms SAG      D/C/E/F  83  96  98  94  komut  880/   0  yon    -39 rota     -8 hata  -31  rota  2728 mm
     -13 ms SAG      D/C/E/F  96  97  99  94  komut  880/   0  yon    -41 rota    -10 hata  -31  rota  2728 mm
      +0 ms SAG      D/C/E/F  98 100  99  94  komut  880/   0  yon    -44  (ROTADAN KOPUK)
     +11 ms SAG      D/C/E/F  97 100  99  94  komut  880/   0  yon    -47  (ROTADAN KOPUK)
     +22 ms SAG      D/C/E/F  98 100 100  92  komut  880/   0  yon    -49  (ROTADAN KOPUK)
     +33 ms SAG      D/C/E/F  97 100 100  92  komut  880/   0  yon    -52  (ROTADAN KOPUK)
     +43 ms SAG      D/C/E/F  98 100 100  92  komut  880/   0  yon    -54  (ROTADAN KOPUK)
     +53 ms SAG      D/C/E/F  97 100 100  92  komut  880/   0  yon    -56  (ROTADAN KOPUK)
     +65 ms SAG      D/C/E/F  97 100 100  92  komut  880/   0  yon    -59  (ROTADAN KOPUK)
     +76 ms SAG      D/C/E/F  97 100 100  91  komut  880/   0  yon    -62  (ROTADAN KOPUK)
     +87 ms SAG      D/C/E/F  96 100 100  92  komut  880/   0  yon    -64  (ROTADAN KOPUK)
     +97 ms SAG      D/C/E/F  96 100 100  92  komut  880/   0  yon    -67  (ROTADAN KOPUK)
    +107 ms SAG      D/C/E/F  96 100 100  92  komut  880/   0  yon    -69  (ROTADAN KOPUK)
    +117 ms SAG      D/C/E/F  96 100 100  91  komut  880/   0  yon    -71  (ROTADAN KOPUK)
    +128 ms SAG      D/C/E/F  96 100 100  91  komut  880/   0  yon    -74  (ROTADAN KOPUK)
    +139 ms SAG      D/C/E/F  97 100 100  91  komut  880/   0  yon    -77  (ROTADAN KOPUK)
    +150 ms SAG      D/C/E/F  96 100 100  92  komut  880/   0  yon    -79  (ROTADAN KOPUK)
    +161 ms SAG      D/C/E/F  95 100 100  91  komut  880/   0  yon    -82  (ROTADAN KOPUK)
    +171 ms SAG      D/C/E/F  96 100 100  91  komut  880/   0  yon    -84  (ROTADAN KOPUK)
    +183 ms SAG      D/C/E/F  95 100 100  90  komut  880/   0  yon    -87  (ROTADAN KOPUK)
    +193 ms SAG      D/C/E/F  94 100 100  89  komut  880/   0  yon    -89  (ROTADAN KOPUK)
    +204 ms SAG      D/C/E/F  94 100 100  89  komut  880/   0  yon    -92  (ROTADAN KOPUK)
    +215 ms SAG      D/C/E/F  94 100 100  87  komut  880/   0  yon    -94  (ROTADAN KOPUK)
    +226 ms SAG      D/C/E/F  92 100 100  87  komut  880/   0  yon    -97  (ROTADAN KOPUK)
    +236 ms SAG      D/C/E/F  90 100 100  87  komut  880/   0  yon    -99  (ROTADAN KOPUK)
    +246 ms SAG      D/C/E/F  81 100 100  88  komut  880/   0  yon   -102  (ROTADAN KOPUK)
    +256 ms SAG      D/C/E/F  48  97 100  86  komut  880/   0  yon   -104  (ROTADAN KOPUK)
    +267 ms SAG      D/C/E/F  16  97 100  86  komut  880/   0  yon   -107  (ROTADAN KOPUK)
    +269 ms SAG      D/C/E/F  16  97 100  86  komut  880/   0  yon   -107  (ROTADAN KOPUK)
    +279 ms SAG_BIT  D/C/E/F   0  94  99  82  komut -850/1000  yon   -109  (ROTADAN KOPUK)
    +289 ms T        D/C/E/F   0  87  97  80  komut -850/1000  yon   -112  (ROTADAN KOPUK)
    +301 ms T        D/C/E/F   0  86  97  81  komut -850/1000  yon   -114  (ROTADAN KOPUK)
    +314 ms T        D/C/E/F   0  84  96  81  komut -850/1000  yon   -117  (ROTADAN KOPUK)
    +324 ms T        D/C/E/F   0  87  97  85  komut -850/1000  yon   -118  (ROTADAN KOPUK)
    +334 ms T        D/C/E/F   0  85  93  77  komut -850/1000  yon   -119  (ROTADAN KOPUK)
    +344 ms T        D/C/E/F   0  80  98  81  komut -850/1000  yon   -119  (ROTADAN KOPUK)
    +354 ms T        D/C/E/F   0  69  93  81  komut -850/1000  yon   -119  (ROTADAN KOPUK)
    +364 ms T        D/C/E/F   0  53  98  93  komut    0/1000  yon   -119  (ROTADAN KOPUK)
    +374 ms T        D/C/E/F   0  36  94  82  komut  536/1000  yon   -118  (ROTADAN KOPUK)
    +387 ms T        D/C/E/F   0  17  93  85  komut  470/1000  yon   -117  (ROTADAN KOPUK)
    +408 ms T        D/C/E/F   0   5  93  85  komut  436/1000  yon   -116  (ROTADAN KOPUK)
    +414 ms DUR      D/C/E/F   0   0  60  80  komut    0/   0  yon   -114  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  614 | 13.5 /  4.0 |  9.8 | 4 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  648 |  7.5 /  2.5 |  8.2 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.66 | SOL |  +66 |  310 | 10 L90C (+24) | kose | 2/72/100/88
  2.73 | SAG |  -69 |  384 | 9 R90C (-35) | kose | 96/93/91/31
  3.37 | SAG |  -76 |  407 | 8 R90C (-58) | kose | 96/100/91/20
  4.61 | SOL |  +81 |  412 | 7 L90C (+0) | kose | 9/41/96/86
  5.25 | SAG | -124 |  674 | 6 GAP (-28) | duzeltme | 100/100/100/33

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 5 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.66 | Sol | 2 | 72 | Yay | S viraj sonu |
| 2 | 2.73 | Sağ | 31 | 91 | Yay | S viraj 2 |
| 3 | 3.37 | Sağ | 20 | 91 | Yay | S viraj 1 |
| 4 | 4.61 | Sol | 9 | 41 | Keskin | kesikli bölümün alt köşesi |
| 5 | 5.25 | Sağ | 33 | 100 | Yay | kesikli bölüm |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.63 | 1.65 | Sol | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.68 | 1.69 | Sol | 18 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.87 | 1.89 | Sol | 34 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.92 | 1.93 | Sol | 32 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.72 | 2.74 | Sağ | 11 | altı | S viraj 2 | 2.73 sn dönüş başladı (okuma 31), 69° / 384 ms |
| 2.78 | 2.79 | Sağ | 27 | altı | S viraj 2 | Yeni dönüş yok |
| 3.00 | 3.01 | Sağ | 44 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.05 | 3.06 | Sağ | 20 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.35 | 3.37 | Sağ | 20 | altı | S viraj 1 | 3.37 sn dönüş başladı (okuma 20), 76° / 407 ms |
| 3.41 | 3.43 | Sağ | 11 | altı | S viraj 1 | Yeni dönüş yok |
| 3.66 | 3.68 | Sağ | 24 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.73 | 3.74 | Sağ | 28 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.61 | 4.61 | Sol | 9 | altı | kesikli bölümün alt köşesi | 4.61 sn dönüş başladı (okuma 9), 81° / 412 ms |
| 4.63 | 4.64 | Sol | 14 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.94 | 4.94 | Sol | 42 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.97 | 4.98 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.23 | 5.27 | Sağ | 8 | altı | kesikli bölüm | 5.25 sn dönüş başladı (okuma 33), 124° / 674 ms |
| 5.34 | 5.35 | Sağ | 18 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.57 | 5.58 | Sol | 12 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.61 | 5.61 | Sol | 30 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.90 | 5.91 | Sol | 16 | altı | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.6, 9 R90C 2.8, 8 R90C 3.5, 7 L90C 4.6, 6 GAP 5.4

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test17/2026-12-01-kuzeyking-yarisma-saha-gap-test17_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test17/2026-12-01-kuzeyking-yarisma-saha-gap-test17_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test17/2026-12-01-kuzeyking-yarisma-saha-gap-test17_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test17/2026-12-01-kuzeyking-yarisma-saha-gap-test17_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test17/2026-12-01-kuzeyking-yarisma-saha-gap-test17_olay1.png
