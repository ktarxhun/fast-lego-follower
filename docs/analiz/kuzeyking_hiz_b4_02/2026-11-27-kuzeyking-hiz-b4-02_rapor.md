# Kosu analizi: 2026-11-27-kuzeyking-hiz-b4-02

Kaynak: YOGUN bellek kaydi (495 ornek, eksik parca 10). Yon: saat yonu tersi (CCW). Sure 6.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 92, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3037 / 14096 mm ilerledi).
Son durum: DUR. Donus 7 (kose 4, duzlukte duzeltme 3, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 1.7 sn. Ani teker komut degisimi 36 (5.8/sn).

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
10 L90C  ->  9 R90C  |  432 |  729 |  8.5 /  2.6 |  6.6 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  804 |  2.1 /  0.4 |  0.0 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.40 | SOL |  +70 |  318 | 10 L90C (+19) | kose | 5/66/63/79
  2.60 | SAG |  -80 |  373 | 9 R90C (+0) | kose | 92/96/75/0
  3.23 | SAG |  -76 |  332 | 8 R90C (+12) | kose | 100/89/52/3
  4.30 | SOL |  +74 |  341 | 7 L90C (-22) | kose | 1/85/84/95
  4.96 | SOL |  +26 |  178 | 6 GAP (-131) | duzeltme | 4/99/96/91
  5.31 | SAG |  -28 |  185 | 6 GAP (-28) | duzeltme | 99/88/87/16
  6.10 | SAG |   -0 |    4 | 6 GAP (+281) | duzeltme | 27/59/67/7

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 7 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.40 | Sol | 5 | 66 | Yay | S viraj sonu |
| 2 | 2.60 | Sağ | 0 | 75 | Yay | S viraj 2 |
| 3 | 3.23 | Sağ | 3 | 52 | Yay | S viraj 1 |
| 4 | 4.30 | Sol | 1 | 85 | Yay | kesikli bölümün alt köşesi |
| 5 | 4.96 | Sol | 4 | 99 | Yay | kesikli bölüm |
| 6 | 5.31 | Sağ | 16 | 87 | Yay | kesikli bölüm |
| 7 | 6.10 | Sağ | 7 | 67 | Yay | kesikli bölüm |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.08 | 0.15 | Sağ | 45 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.08 | 0.15 | Sol | 50 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.31 | 1.32 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.33 | 1.33 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.36 | 1.36 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.38 | 1.39 | Sol | 24 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.61 | 1.62 | Sol | 28 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.66 | 1.75 | Sol | 20 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.89 | 1.96 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.52 | 2.54 | Sağ | 66 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.62 | 2.62 | Sağ | 49 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.62 | 2.63 | Sol | 63 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.88 | 2.89 | Sağ | 13 | altı | S viraj 1 | Yeni dönüş yok |
| 2.91 | 2.91 | Sağ | 11 | altı | S viraj 1 | Yeni dönüş yok |
| 3.17 | 3.19 | Sağ | 58 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.22 | 3.22 | Sağ | 42 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.25 | 3.25 | Sağ | 39 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.52 | 3.52 | Sağ | 8 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.29 | 4.29 | Sol | 25 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.31 | 4.32 | Sol | 28 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.86 | 4.88 | Sol | 52 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.95 | 4.95 | Sol | 57 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.05 | 5.07 | Sol | 26 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.30 | 5.31 | Sağ | 16 | altı | kesikli bölüm | 5.31 sn dönüş başladı (okuma 16), 28° / 185 ms |
| 5.36 | 5.44 | Sağ | 10 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.52 | 5.55 | Sol | 15 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.93 | 5.94 | Sağ | 50 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.93 | 5.96 | Sol | 44 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 6.04 | 6.04 | Sağ | 73 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 6.10 | 6.10 | Sağ | 60 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.10 | 6.13 | Sol | 12 | altı | sağ üst yuvarlak köşe | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.6, 8 R90C 3.1, 7 L90C 4.3, 6 GAP 5.5

Gorseller:
- docs/analiz/kuzeyking_hiz_b4_02/2026-11-27-kuzeyking-hiz-b4-02_kart.png
- docs/analiz/kuzeyking_hiz_b4_02/2026-11-27-kuzeyking-hiz-b4-02_donusler.png
- docs/analiz/kuzeyking_hiz_b4_02/2026-11-27-kuzeyking-hiz-b4-02_genel.png
- docs/analiz/kuzeyking_hiz_b4_02/2026-11-27-kuzeyking-hiz-b4-02_yon.png
