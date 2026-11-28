# Kosu analizi: 2026-11-26-pb-v25-kosu1

Kaynak: YOGUN bellek kaydi (618 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 6.8 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 88, siyah 27.
Hizalama: robot ve rota yonu arasinda ortalama 4.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3131 / 14096 mm ilerledi).
Son durum: DUR. Donus 6 (kose 5, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 2.0 sn. Ani teker komut degisimi 25 (3.7/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  530 | 45.7 / 18.0 |  3.1 | 3 |  62% | 2
 8 R90C  ->  7 L90C  |  428 |  744 |  6.3 /  1.6 |  4.3 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.39 | SOL |  +89 |  400 | 10 L90C (+0) | kose | 38/68/76/75
  2.03 | SAG |  -30 |  198 | 10 L90C (+192) | ters_kipirti | 88/94/87/1
  2.44 | SOL |  +31 |  206 | 10 L90C (+330) | kose | 0/91/86/87
  2.87 | SAG |  -99 |  461 | 9 R90C (-64) | kose | 97/66/85/0
  3.74 | SAG |  -85 |  368 | 8 R90C (-12) | kose | 97/85/82/28
  4.98 | SOL |  +80 |  322 | 7 L90C (-11) | kose | 17/85/96/87

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.39 | Sol | 38 | 68 | Yay | S viraj sonu |
| 2 | 2.03 | Sağ | 1 | 87 | Yay | S viraj sonu |
| 3 | 2.44 | Sol | 0 | 91 | Yay | S viraj sonu |
| 4 | 2.87 | Sağ | 0 | 85 | Yay | S viraj 2 |
| 5 | 3.74 | Sağ | 28 | 82 | Yay | S viraj 1 |
| 6 | 4.98 | Sol | 17 | 85 | Yay | kesikli bölümün alt köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.28 | 1.29 | Sol | 61 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.32 | 1.33 | Sağ | 50 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.32 | 1.33 | Sol | 50 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.36 | 1.36 | Sol | 46 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.37 | 1.38 | Sağ | 72 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.39 | 1.40 | Sol | 38 | üstü veya eşit | S viraj sonu | 1.39 sn dönüş başladı (okuma 38), 89° / 400 ms |
| 1.40 | 1.40 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.72 | 1.72 | Sol | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.74 | 1.75 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.80 | 1.80 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.99 | 2.02 | Sağ | 19 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 2.15 | 2.16 | Sağ | 35 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.26 | 2.27 | Sol | 61 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.41 | 2.43 | Sol | 14 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 2.46 | 2.54 | Sol | 9 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 2.58 | 2.59 | Sol | 29 | altı | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 2.66 | 2.67 | Sol | 66 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 2.85 | 2.85 | Sağ | 33 | altı | S viraj 2 | Yeni dönüş yok |
| 2.88 | 2.89 | Sağ | 34 | altı | S viraj 2 | Yeni dönüş yok |
| 3.09 | 3.09 | Sol | 66 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.28 | 3.29 | Sağ | 22 | altı | S viraj 1 | Yeni dönüş yok |
| 3.31 | 3.32 | Sağ | 14 | altı | S viraj 1 | Yeni dönüş yok |
| 3.65 | 3.68 | Sağ | 55 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.71 | 3.72 | Sağ | 16 | altı | S viraj 1 | Yeni dönüş yok |
| 3.74 | 3.75 | Sağ | 28 | altı | S viraj 1 | 3.74 sn dönüş başladı (okuma 28), 85° / 368 ms |
| 4.04 | 4.04 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.07 | 4.07 | Sağ | 30 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.95 | 4.99 | Sol | 17 | altı | kesikli bölümün alt köşesi | 4.98 sn dönüş başladı (okuma 17), 80° / 322 ms |
| 5.24 | 5.24 | Sol | 31 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.59 | 5.61 | Sol | 64 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 6.11 | 6.11 | Sol | 36 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.39 | 6.53 | Sağ | 39 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.41 | 6.47 | Sol | 55 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.55 | 6.58 | Sol | 38 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.56 | 6.56 | Sağ | 42 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.58 | 6.61 | Sağ | 28 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.61 | 6.61 | Sol | 35 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.66 | 6.71 | Sağ | 15 | altı | sağ üst yuvarlak köşe | Kavşak |
| 6.67 | 6.69 | Sol | 21 | altı | sağ üst yuvarlak köşe | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 3.0, 8 R90C 3.8, 7 L90C 5.0, 6 GAP 5.6, 5 L90C 6.8

Gorseller:
- docs/analiz/pb_v25_kosu1/2026-11-26-pb-v25-kosu1_kart.png
- docs/analiz/pb_v25_kosu1/2026-11-26-pb-v25-kosu1_donusler.png
- docs/analiz/pb_v25_kosu1/2026-11-26-pb-v25-kosu1_genel.png
- docs/analiz/pb_v25_kosu1/2026-11-26-pb-v25-kosu1_yon.png
