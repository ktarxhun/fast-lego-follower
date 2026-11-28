# Kosu analizi: 2026-11-27-kuzeyking-v26-pil-kosu2

Kaynak: YOGUN bellek kaydi (564 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 6.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3184 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 9 (kose 5, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 3, TERS 0), donuslerde toplam 1.5 sn. Ani teker komut degisimi 32 (5.1/sn).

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
10 L90C  ->  9 R90C  |  432 |  778 |  1.5 /  0.3 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  695 |  9.0 /  3.0 | 10.3 | 3 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.10 | SAG |   +0 |    5 | 11 L90C (+366) | ters_kipirti | 34/21/21/30
  1.35 | SOL |  +66 |  269 | 10 L90C (+0) | kose | 1/58/89/79
  2.51 | SAG |  -75 |  311 | 9 R90C (-12) | kose | 93/88/76/4
  3.18 | SAG |  -65 |  270 | 8 R90C (-13) | kose | 92/93/28/21
  4.34 | SOL |  +51 |  212 | 7 L90C (-25) | kose | 10/74/93/90
  4.83 | SOL |  +27 |  163 | 7 L90C (+128) | kose | 24/87/93/94
  5.36 | SAG |  -25 |  167 | 6 GAP (-28) | duzeltme | 99/87/90/0
  6.16 | SAG |   -1 |   14 | 5 L90C (-17) | ters_kipirti | 100/100/46/27
  6.28 | SAG |   +8 |   52 | 5 L90C (+40) | ters_kipirti | 100/100/100/2

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 9 tetik, 3 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.10 | Sağ | 30 | 21 | Keskin | sağ alt yuvarlak köşe |
| 2 | 1.35 | Sol | 1 | 58 | Yay | S viraj sonu |
| 3 | 2.51 | Sağ | 4 | 76 | Yay | S viraj 2 |
| 4 | 3.18 | Sağ | 21 | 28 | Keskin | S viraj 1 |
| 5 | 4.34 | Sol | 10 | 74 | Yay | kesikli bölümün alt köşesi |
| 6 | 4.83 | Sol | 24 | 87 | Yay | kesikli bölümün alt köşesi |
| 7 | 5.36 | Sağ | 0 | 90 | Yay | kesikli bölüm |
| 8 | 6.16 | Sağ | 27 | 46 | Keskin | sağ üst yuvarlak köşe |
| 9 | 6.28 | Sağ | 2 | 100 | Yay | sağ üst yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.17 | Sol | 29 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |
| 0.09 | 0.18 | Sağ | 26 | altı | sağ alt yuvarlak köşe | 0.10 sn dönüş başladı (okuma 30), 0° / 5 ms |
| 1.26 | 1.28 | Sol | 58 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.29 | 1.30 | Sağ | 51 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.30 | 1.30 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.35 | 1.35 | Sol | 38 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.36 | 1.36 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.37 | 1.38 | Sol | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.55 | 1.55 | Sol | 39 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.58 | 1.59 | Sol | 16 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.63 | 1.65 | Sol | 55 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.71 | 1.74 | Sol | 63 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.87 | 1.91 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.44 | 2.46 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.49 | 2.49 | Sağ | 50 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.53 | 2.53 | Sağ | 50 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.56 | 2.57 | Sol | 62 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.74 | 2.74 | Sağ | 54 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.76 | 2.77 | Sağ | 18 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.10 | 3.14 | Sağ | 58 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.17 | 3.18 | Sağ | 21 | altı | S viraj 1 | 3.18 sn dönüş başladı (okuma 21), 65° / 270 ms |
| 3.21 | 3.22 | Sağ | 42 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.38 | 3.39 | Sağ | 24 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.34 | 4.34 | Sol | 10 | altı | kesikli bölümün alt köşesi | 4.34 sn dönüş başladı (okuma 10), 51° / 212 ms |
| 4.36 | 4.38 | Sol | 13 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.48 | 4.51 | Sol | 8 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.53 | 4.54 | Sol | 15 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.82 | 4.83 | Sol | 24 | altı | kesikli bölümün alt köşesi | 4.83 sn dönüş başladı (okuma 24), 27° / 163 ms |
| 4.94 | 4.94 | Sol | 67 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.03 | 5.08 | Sol | 53 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.35 | 5.35 | Sağ | 39 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.39 | 5.44 | Sağ | 11 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.46 | 5.47 | Sağ | 10 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.53 | 5.54 | Sol | 55 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.57 | 5.57 | Sol | 50 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.60 | 5.60 | Sol | 46 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 6.01 | 6.01 | Sol | 64 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.07 | 6.07 | Sağ | 63 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.07 | 6.12 | Sol | 41 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.16 | 6.16 | Sağ | 27 | altı | sağ üst yuvarlak köşe | 6.16 sn dönüş başladı (okuma 27), 1° / 14 ms |
| 6.17 | 6.18 | Sol | 30 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.5, 8 R90C 3.2, 7 L90C 4.4, 6 GAP 5.5, 5 L90C 6.2

Gorseller:
- docs/analiz/kuzeyking_v26_pil_kosu2/2026-11-27-kuzeyking-v26-pil-kosu2_kart.png
- docs/analiz/kuzeyking_v26_pil_kosu2/2026-11-27-kuzeyking-v26-pil-kosu2_donusler.png
- docs/analiz/kuzeyking_v26_pil_kosu2/2026-11-27-kuzeyking-v26-pil-kosu2_genel.png
- docs/analiz/kuzeyking_v26_pil_kosu2/2026-11-27-kuzeyking-v26-pil-kosu2_yon.png
