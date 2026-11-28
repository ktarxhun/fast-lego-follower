# Kosu analizi: 2026-11-27-kuzeyking-r3-cw-kosu1

Kaynak: YOGUN bellek kaydi (337 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 3.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 5.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 1260 / 14096 mm ilerledi).
Son durum: DUR. Donus 5 (kose 5, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 1.5 sn. Ani teker komut degisimi 19 (5.3/sn).

## Kritik olaylar

### 1. FAZLA_YOL  (1.05 - 1.43 sn)
Yer: rota 568 mm: onceki eleman 20 R90C (8 mm geride), sonraki 21 R90C (56 mm ileride)
- 300 mm robot yolunda rota 8 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -121 ms robotun SAGINDA 16 mm, -109 ms robotun SAGINDA 16 mm, -99 ms robotun SAGINDA 16 mm, -89 ms robotun SAGINDA 16 mm, -77 ms robotun SAGINDA 15 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -109 ms T        D/C/E/F  95  93  10  92  komut 1000/ 779  yon    -86 rota    -86 hata   +0  rota   551 mm
     -99 ms T        D/C/E/F  95  92  23  91  komut 1000/ 877  yon    -87 rota    -87 hata   -0  rota   552 mm
     -89 ms T        D/C/E/F  93  92  36  92  komut 1000/ 906  yon    -88 rota    -88 hata   -0  rota   557 mm
     -77 ms T        D/C/E/F  95  89  53  91  komut  978/ 981  yon    -89 rota    -89 hata   -0  rota   560 mm
     -66 ms T        D/C/E/F  95  88  83  89  komut  841/1000  yon    -90 rota    -90 hata   -0  rota   565 mm
     -55 ms T        D/C/E/F  96  85  91  89  komut  852/1000  yon    -91 rota    -90 hata   -1  rota   568 mm
     -44 ms T        D/C/E/F  97  84  93  89  komut  887/1000  yon    -91 rota    -90 hata   -1  rota   568 mm
     -33 ms T        D/C/E/F  95  80  93  89  komut  891/1000  yon    -91 rota    -90 hata   -1  rota   568 mm
     -22 ms T        D/C/E/F  95  79  93  88  komut  897/1000  yon    -91 rota    -90 hata   -1  rota   568 mm
     -10 ms T        D/C/E/F  93  76  92  89  komut  908/1000  yon    -92 rota    -90 hata   -1  rota   568 mm
      +0 ms T        D/C/E/F  94  76  89  89  komut  938/1000  yon    -91 rota    -90 hata   -1  rota   568 mm
     +10 ms T        D/C/E/F  93  75  89  88  komut  948/1000  yon    -91 rota    -90 hata   -1  rota   568 mm
     +20 ms T        D/C/E/F  93  74  88  88  komut  952/1000  yon    -91 rota    -90 hata   -1  rota   568 mm
     +31 ms T        D/C/E/F  93  75  87  88  komut  967/ 992  yon    -91 rota    -90 hata   -1  rota   568 mm
     +42 ms T        D/C/E/F  93  76  86  89  komut  979/ 980  yon    -91 rota    -90 hata   -1  rota   568 mm
     +53 ms T        D/C/E/F  92  80  85  90  komut 1000/ 941  yon    -90 rota    -90 hata   -0  rota   568 mm
     +65 ms T        D/C/E/F  94  80  85  91  komut 1000/ 931  yon    -90 rota    -90 hata   -0  rota   568 mm
     +75 ms T        D/C/E/F  93  80  83  89  komut  999/ 960  yon    -90 rota    -90 hata   +0  rota   568 mm
     +85 ms T        D/C/E/F  91  80  82  91  komut  985/ 974  yon    -90 rota    -90 hata   +0  rota   568 mm
     +96 ms T        D/C/E/F  91  81  79  90  komut  978/ 981  yon    -90 rota    -90 hata   +0  rota   568 mm
    +106 ms T        D/C/E/F  92  82  76  91  komut 1000/ 948  yon    -90 rota    -90 hata   +0  rota   568 mm
    +116 ms T        D/C/E/F  92  82  75  93  komut 1000/ 932  yon    -90 rota    -90 hata   +0  rota   568 mm
    +126 ms T        D/C/E/F  92  82  74  91  komut 1000/ 947  yon    -90 rota    -90 hata   +0  rota   568 mm
    +138 ms T        D/C/E/F  91  81  73  91  komut  997/ 962  yon    -90 rota    -90 hata   +0  rota   568 mm
    +150 ms T        D/C/E/F  94  83  74  92  komut  999/ 960  yon    -90 rota    -90 hata   +0  rota   568 mm
    +162 ms T        D/C/E/F  96  85  74  90  komut 1000/ 955  yon    -90 rota    -90 hata   -0  rota   568 mm
    +173 ms T        D/C/E/F  93  86  79  90  komut  983/ 976  yon    -90 rota    -90 hata   -0  rota   570 mm
    +183 ms T        D/C/E/F  94  85  80  90  komut  946/1000  yon    -91 rota    -91 hata   +0  rota   576 mm
    +193 ms T        D/C/E/F  94  86  81  91  komut  955/1000  yon    -91 rota    -91 hata   +0  rota   576 mm
    +205 ms T        D/C/E/F  97  88  83  88  komut  971/ 988  yon    -91 rota    -91 hata   -0  rota   576 mm
    +215 ms T        D/C/E/F  96  87  83  90  komut  967/ 992  yon    -91 rota    -91 hata   -0  rota   576 mm
    +227 ms T        D/C/E/F  94  87  84  87  komut  978/ 981  yon    -91 rota    -91 hata   -0  rota   576 mm
    +237 ms T        D/C/E/F  97  88  85  89  komut  983/ 976  yon    -91 rota    -91 hata   -0  rota   576 mm
    +247 ms T        D/C/E/F  98  88  87  89  komut  988/ 971  yon    -91 rota    -91 hata   -0  rota   576 mm
    +259 ms T        D/C/E/F  94  91  87  90  komut  988/ 971  yon    -91 rota    -91 hata   -0  rota   576 mm
    +271 ms T        D/C/E/F  97  91  85  89  komut 1000/ 947  yon    -91 rota    -91 hata   +0  rota   576 mm
    +282 ms T        D/C/E/F  92  89  84  87  komut  986/ 973  yon    -91 rota    -91 hata   +0  rota   576 mm
    +292 ms T        D/C/E/F  94  89  86  88  komut  979/ 980  yon    -91 rota    -91 hata   +0  rota   576 mm
    +304 ms T        D/C/E/F  93  88  86  89  komut  982/ 977  yon    -91 rota    -91 hata   +0  rota   576 mm
    +314 ms T        D/C/E/F  92  88  86  91  komut  978/ 981  yon    -91 rota    -91 hata   +0  rota   576 mm
    +324 ms T        D/C/E/F  94  88  87  88  komut  974/ 985  yon    -91 rota    -91 hata   +0  rota   576 mm
    +336 ms T        D/C/E/F  92  89  89  89  komut  976/ 983  yon    -91 rota    -91 hata   +0  rota   576 mm
    +346 ms T        D/C/E/F  93  90  88  89  komut  977/ 982  yon    -91 rota    -91 hata   +0  rota   576 mm
    +356 ms T        D/C/E/F  93  90  90  88  komut  979/ 980  yon    -91 rota    -91 hata   +0  rota   576 mm
    +367 ms T        D/C/E/F  92  89  90  88  komut  984/ 975  yon    -91 rota    -91 hata   +0  rota   576 mm
    +378 ms T        D/C/E/F  92  86  91  86  komut  983/ 976  yon    -91 rota    -91 hata   +0  rota   576 mm
    +388 ms T        D/C/E/F  91  85  89  84  komut  981/ 978  yon    -91 rota    -91 hata   +0  rota   576 mm
    +398 ms T        D/C/E/F  92  85  90  77  komut 1000/ 943  yon    -91 rota    -91 hata   +0  rota   576 mm
    +409 ms T        D/C/E/F  92  86  90  78  komut 1000/ 946  yon    -91 rota    -91 hata   +0  rota   576 mm
    +420 ms T        D/C/E/F  91  85  90  80  komut 1000/ 952  yon    -91 rota    -91 hata   +0  rota   576 mm
```

## Kavsaklar
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
22 L90C  -> 23 X     |  452 |  348 | 45.3 / 16.8 |  4.7 | 1 |   5% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.37 | SAG |  -63 |  272 | 20 R90C (-6) | kose | 97/93/97/11
  1.51 | SAG |  -93 |  429 | 21 R90C (-37) | kose | 91/83/50/16
  2.24 | SOL |  +47 |  251 | 22 L90C (-43) | kose | 27/93/91/89
  2.63 | SOL |  +34 |  180 | 22 L90C (+104) | kose | 13/83/86/87
  2.98 | SOL |  +50 |  327 | 22 L90C (+243) | kose | 10/78/55/88

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 5 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.37 | Sağ | 11 | 97 | Yay | sol alt yuvarlak köşe |
| 2 | 1.51 | Sağ | 16 | 50 | Yay | sol alt yuvarlak köşe 2 |
| 3 | 2.24 | Sol | 27 | 93 | Yay | yuvarlak kare girişi |
| 4 | 2.63 | Sol | 13 | 83 | Yay | yuvarlak kare girişi |
| 5 | 2.98 | Sol | 10 | 78 | Yay | yuvarlak kare girişi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.16 | Sağ | 34 | altı | alt basamak ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.06 | 0.16 | Sol | 34 | altı | alt basamak ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.29 | 0.33 | Sağ | 54 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 0.36 | 0.37 | Sağ | 11 | altı | sol alt yuvarlak köşe | 0.37 sn dönüş başladı (okuma 11), 63° / 272 ms |
| 0.39 | 0.40 | Sağ | 11 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 0.56 | 0.57 | Sağ | 34 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 0.60 | 0.60 | Sağ | 8 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 1.51 | 1.51 | Sağ | 16 | altı | sol alt yuvarlak köşe 2 | 1.51 sn dönüş başladı (okuma 16), 93° / 429 ms |
| 1.53 | 1.53 | Sağ | 44 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 1.86 | 1.86 | Sağ | 35 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.90 | 1.90 | Sağ | 62 | üstü veya eşit | sol alt yuvarlak köşe ile yuvarlak kare girişi arası | Yeni dönüş yok |
| 2.09 | 2.09 | Sağ | 74 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 2.21 | 2.25 | Sol | 16 | altı | yuvarlak kare girişi | 2.24 sn dönüş başladı (okuma 27), 47° / 251 ms |
| 2.32 | 2.37 | Sol | 8 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 2.36 | 2.37 | Sağ | 24 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 2.39 | 2.39 | Sağ | 31 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.46 | 2.49 | Sol | 15 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.48 | 2.49 | Sağ | 11 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.63 | 2.63 | Sol | 13 | altı | yuvarlak kare girişi | 2.63 sn dönüş başladı (okuma 13), 34° / 180 ms |
| 2.67 | 2.73 | Sol | 13 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.76 | 2.77 | Sol | 41 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.97 | 2.98 | Sol | 10 | altı | yuvarlak kare girişi | 2.98 sn dönüş başladı (okuma 10), 50° / 327 ms |
| 3.00 | 3.00 | Sol | 44 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 3.27 | 3.49 | Sol | 10 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Kavşak |
| 3.28 | 3.53 | Sağ | 8 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
20 R90C 0.4, 21 R90C 1.6, 22 L90C 2.3

Gorseller:
- docs/analiz/kuzeyking_r3_cw_kosu1/2026-11-27-kuzeyking-r3-cw-kosu1_kart.png
- docs/analiz/kuzeyking_r3_cw_kosu1/2026-11-27-kuzeyking-r3-cw-kosu1_donusler.png
- docs/analiz/kuzeyking_r3_cw_kosu1/2026-11-27-kuzeyking-r3-cw-kosu1_genel.png
- docs/analiz/kuzeyking_r3_cw_kosu1/2026-11-27-kuzeyking-r3-cw-kosu1_yon.png
- docs/analiz/kuzeyking_r3_cw_kosu1/2026-11-27-kuzeyking-r3-cw-kosu1_olay1.png
