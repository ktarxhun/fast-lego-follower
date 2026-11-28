# Kosu analizi: 2026-11-27-kuzeyking-v22-kosu1

Kaynak: YOGUN bellek kaydi (581 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 6.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 88, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 3.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2731 / 14096 mm ilerledi).
Son durum: DUR. Donus 6 (kose 5, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 1.9 sn. Ani teker komut degisimi 26 (4.1/sn).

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
10 L90C  ->  9 R90C  |  432 |  699 |  3.0 /  0.8 |  0.0 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  690 |  2.3 /  0.7 |  3.3 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.33 | SOL |  +64 |  284 | 10 L90C (-15) | kose | 3/44/77/77
  2.58 | SAG |  -73 |  318 | 9 R90C (+8) | kose | 85/93/59/14
  3.29 | SAG |  -70 |  302 | 8 R90C (+6) | kose | 90/81/46/5
  4.49 | SOL |  +58 |  243 | 7 L90C (-17) | kose | 7/84/94/91
  5.07 | SOL |  +38 |  220 | 7 L90C (+128) | kose | 24/91/96/90
  5.82 | SAG |  -64 |  487 | 6 GAP (-28) | duzeltme | 92/85/83/20

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.33 | Sol | 3 | 44 | Keskin | S viraj sonu |
| 2 | 2.58 | Sağ | 14 | 59 | Yay | S viraj 2 |
| 3 | 3.29 | Sağ | 5 | 46 | Keskin | S viraj 1 |
| 4 | 4.49 | Sol | 7 | 84 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.07 | Sol | 24 | 91 | Yay | kesikli bölümün alt köşesi |
| 6 | 5.82 | Sağ | 20 | 83 | Yay | kesikli bölüm |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.15 | Sağ | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.08 | 0.14 | Sol | 45 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.23 | 1.26 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.28 | 1.29 | Sağ | 49 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.28 | 1.29 | Sol | 44 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.35 | 1.39 | Sağ | 72 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.36 | 1.37 | Sol | 28 | altı | S viraj sonu | Yeni dönüş yok |
| 1.54 | 1.55 | Sol | 32 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.58 | 1.59 | Sol | 22 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.64 | 1.65 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.71 | 1.73 | Sol | 55 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.80 | 1.87 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.50 | 2.53 | Sağ | 65 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.58 | 2.58 | Sağ | 14 | altı | S viraj 2 | 2.58 sn dönüş başladı (okuma 14), 73° / 318 ms |
| 2.60 | 2.62 | Sağ | 19 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.60 | 2.63 | Sol | 60 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.82 | 2.83 | Sağ | 22 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.21 | 3.24 | Sağ | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.27 | 3.27 | Sağ | 43 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.31 | 3.31 | Sağ | 22 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.51 | 3.51 | Sağ | 64 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.54 | 3.55 | Sağ | 28 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.49 | 4.49 | Sol | 41 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.51 | 4.53 | Sol | 24 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.66 | 4.68 | Sol | 10 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.70 | 4.71 | Sol | 8 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.04 | 5.08 | Sol | 10 | altı | kesikli bölümün alt köşesi | 5.07 sn dönüş başladı (okuma 24), 38° / 220 ms |
| 5.10 | 5.10 | Sol | 39 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.32 | 5.32 | Sağ | 50 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.35 | 5.45 | Sağ | 18 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.81 | 5.82 | Sağ | 20 | altı | kesikli bölüm | 5.82 sn dönüş başladı (okuma 20), 64° / 487 ms |
| 5.84 | 5.85 | Sağ | 21 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.89 | 5.89 | Sol | 23 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.91 | 5.91 | Sol | 35 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.28 | 6.33 | Sol | 11 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 6.34 | 6.37 | Sağ | 17 | altı | kesikli bölümün alt köşesi sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.6, 8 R90C 3.3, 7 L90C 4.5, 6 GAP 6.0

Gorseller:
- docs/analiz/kuzeyking_v22_kosu1/2026-11-27-kuzeyking-v22-kosu1_kart.png
- docs/analiz/kuzeyking_v22_kosu1/2026-11-27-kuzeyking-v22-kosu1_donusler.png
- docs/analiz/kuzeyking_v22_kosu1/2026-11-27-kuzeyking-v22-kosu1_genel.png
- docs/analiz/kuzeyking_v22_kosu1/2026-11-27-kuzeyking-v22-kosu1_yon.png
