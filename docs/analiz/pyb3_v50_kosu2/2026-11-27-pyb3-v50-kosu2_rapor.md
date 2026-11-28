# Kosu analizi: 2026-11-27-pyb3-v50-kosu2

Kaynak: YOGUN bellek kaydi (757 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 2.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2720 / 14096 mm ilerledi).
Son durum: DUR. Donus 6 (kose 4, duzlukte duzeltme 2, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 2.0 sn. Ani teker komut degisimi 16 (1.9/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (7.37 - 8.51 sn)
Yer: rota 2792 mm: onceki eleman 7 L90C (180 mm geride), sonraki 5 L90C (392 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -82 derece farkli
- olaydan once cizgi: -138 ms robotun SOLUNDA 25 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -118 ms SAG      D/C/E/F  98  95  95  97  komut  512/  53  yon    -19 rota     -7 hata  -13  rota  2770 mm
    -108 ms SAG      D/C/E/F  97  96  96  97  komut  512/  53  yon    -22 rota     -7 hata  -15  rota  2772 mm
     -98 ms SAG      D/C/E/F  97  96  96  97  komut  512/  53  yon    -24 rota     -6 hata  -18  rota  2775 mm
     -75 ms SAG      D/C/E/F  96  96  97  97  komut  512/  53  yon    -26 rota     -7 hata  -20  rota  2777 mm
     -64 ms SAG      D/C/E/F  96  96  98  97  komut  512/  53  yon    -32 rota     -6 hata  -25  rota  2784 mm
     -53 ms SAG      D/C/E/F  96  96  98  97  komut  512/  53  yon    -34 rota     -6 hata  -28  rota  2787 mm
     -42 ms SAG      D/C/E/F  96  96  98  97  komut  512/  53  yon    -36 rota     -6 hata  -31  rota  2790 mm
     -31 ms SAG      D/C/E/F  96  97  98  97  komut  512/  53  yon    -39 rota     -7 hata  -32  rota  2792 mm
     -21 ms SAG      D/C/E/F  96  97  98  97  komut  512/  53  yon    -41 rota     -9 hata  -32  rota  2792 mm
     -10 ms SAG      D/C/E/F  96  97  98  98  komut  512/  53  yon    -43 rota    -11 hata  -32  rota  2792 mm
      +0 ms SAG      D/C/E/F  96  96  98  98  komut  512/  53  yon    -46  (ROTADAN KOPUK)
     +10 ms SAG      D/C/E/F  97  96  97  98  komut  512/  53  yon    -48  (ROTADAN KOPUK)
     +20 ms SAG      D/C/E/F  97  96  97  98  komut  512/  53  yon    -50  (ROTADAN KOPUK)
     +31 ms SAG      D/C/E/F  97  97  97  98  komut  512/  53  yon    -53  (ROTADAN KOPUK)
     +41 ms SAG      D/C/E/F  98  97  96  98  komut  512/  53  yon    -55  (ROTADAN KOPUK)
     +53 ms SAG      D/C/E/F  98  97  96  98  komut  512/  53  yon    -57  (ROTADAN KOPUK)
     +65 ms SAG      D/C/E/F  99  97  96  98  komut  512/  53  yon    -60  (ROTADAN KOPUK)
     +75 ms SAG      D/C/E/F  99  97  96  98  komut  512/  53  yon    -62  (ROTADAN KOPUK)
     +85 ms SAG      D/C/E/F  99  98  96  98  komut  512/  53  yon    -65  (ROTADAN KOPUK)
     +95 ms SAG      D/C/E/F 100  98  97  98  komut  512/  53  yon    -66  (ROTADAN KOPUK)
    +105 ms SAG      D/C/E/F 100  98  98  98  komut  512/  53  yon    -67  (ROTADAN KOPUK)
    +115 ms SAG      D/C/E/F  99  99  98  98  komut  512/  53  yon    -69  (ROTADAN KOPUK)
    +125 ms SAG      D/C/E/F  99  99  98  98  komut  512/  53  yon    -70  (ROTADAN KOPUK)
    +135 ms SAG_BIT  D/C/E/F  99  99  99  98  komut  424/ 424  yon    -72  (ROTADAN KOPUK)
    +146 ms T        D/C/E/F 100  99 100  98  komut  424/ 424  yon    -74  (ROTADAN KOPUK)
    +157 ms T        D/C/E/F 100 100 100  99  komut  424/ 424  yon    -77  (ROTADAN KOPUK)
    +167 ms T        D/C/E/F 100  99 100  99  komut  424/ 424  yon    -79  (ROTADAN KOPUK)
    +177 ms T        D/C/E/F 100  99 100  99  komut  424/ 424  yon    -81  (ROTADAN KOPUK)
    +188 ms T        D/C/E/F 100  98 100  99  komut  424/ 424  yon    -83  (ROTADAN KOPUK)
    +198 ms T        D/C/E/F 100  96 100  99  komut  424/ 424  yon    -84  (ROTADAN KOPUK)
    +208 ms T        D/C/E/F  99  94  99  99  komut  424/ 424  yon    -86  (ROTADAN KOPUK)
    +218 ms T        D/C/E/F  99  93  98  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +228 ms T        D/C/E/F  98  92  98 100  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +238 ms T        D/C/E/F  98  92  97 100  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +248 ms T        D/C/E/F  97  89  97 100  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +258 ms T        D/C/E/F  95  87  94  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +271 ms T        D/C/E/F  95  89  95  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +281 ms T        D/C/E/F  95  89  96  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +294 ms T        D/C/E/F  95  91  96  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +306 ms T        D/C/E/F  94  92  95  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +316 ms T        D/C/E/F  94  93  96  99  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +326 ms T        D/C/E/F  94  94  97  99  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +338 ms T        D/C/E/F  94  95  98 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +348 ms T        D/C/E/F  94  95  99 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +359 ms T        D/C/E/F  94  96 100 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +369 ms T        D/C/E/F  94  96  99 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +379 ms T        D/C/E/F  94  97  99 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +389 ms T        D/C/E/F  95  97  99 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +399 ms T        D/C/E/F  96  97  99 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +409 ms T        D/C/E/F  96  97  99 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +419 ms T        D/C/E/F  97  97  99 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +429 ms T        D/C/E/F  97  96  98 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +441 ms T        D/C/E/F  98  96  98  99  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +451 ms T        D/C/E/F  99  95  97  99  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +464 ms T        D/C/E/F  99  95  95  99  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +474 ms T        D/C/E/F  99  95  95  99  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +485 ms T        D/C/E/F 100  95  95  99  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +498 ms T        D/C/E/F 100  95  95  99  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +508 ms T        D/C/E/F 100  96  95  99  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +518 ms T        D/C/E/F 100  97  95 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +530 ms T        D/C/E/F 100  98  96 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +540 ms T        D/C/E/F 100  99  96 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +550 ms T        D/C/E/F 100  99  97 100  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +560 ms T        D/C/E/F 100  98  98 100  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +570 ms T        D/C/E/F 100  98  98 100  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +581 ms T        D/C/E/F 100  97  98 100  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +594 ms T        D/C/E/F  99  96  98 100  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +606 ms T        D/C/E/F  98  95  98  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +616 ms T        D/C/E/F  98  94  98  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +628 ms T        D/C/E/F  97  92  97  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +638 ms T        D/C/E/F  97  91  97  99  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +648 ms T        D/C/E/F  96  90  96  98  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +659 ms T        D/C/E/F  95  90  95  98  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +669 ms T        D/C/E/F  95  90  93  98  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +682 ms T        D/C/E/F  95  90  92  98  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +695 ms T        D/C/E/F  95  90  92  98  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +706 ms T        D/C/E/F  95  90  92  98  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +719 ms T        D/C/E/F  95  91  92  98  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +730 ms T        D/C/E/F  95  92  92  98  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +741 ms T        D/C/E/F  95  94  92  98  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +751 ms T        D/C/E/F  94  95  93  97  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +764 ms T        D/C/E/F  95  97  94  97  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +774 ms T        D/C/E/F  95  98  95  97  komut  424/ 424  yon    -88  (ROTADAN KOPUK)
    +784 ms T        D/C/E/F  96  98  95  97  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +797 ms T        D/C/E/F  97  99  95  97  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +810 ms T        D/C/E/F  98  99  95  96  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +821 ms T        D/C/E/F  98  99  95  96  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +831 ms T        D/C/E/F  99  99  95  96  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +841 ms T        D/C/E/F  99  98  95  96  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +851 ms T        D/C/E/F 100  97  94  96  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
    +863 ms T        D/C/E/F 100  96  93  96  komut  424/ 424  yon    -86  (ROTADAN KOPUK)
    +874 ms T        D/C/E/F 100  95  93  95  komut  424/ 424  yon    -86  (ROTADAN KOPUK)
    +884 ms T        D/C/E/F 100  95  91  95  komut  424/ 424  yon    -86  (ROTADAN KOPUK)
    +895 ms T        D/C/E/F 100  95  90  95  komut  424/ 424  yon    -86  (ROTADAN KOPUK)
    +905 ms T        D/C/E/F  99  95  90  95  komut  424/ 424  yon    -85  (ROTADAN KOPUK)
    +917 ms T        D/C/E/F  99  95  90  95  komut  424/ 424  yon    -84  (ROTADAN KOPUK)
    +928 ms T        D/C/E/F  99  94  89  90  komut  424/ 424  yon    -84  (ROTADAN KOPUK)
    +938 ms T        D/C/E/F  99  95  90  91  komut  424/ 424  yon    -83  (ROTADAN KOPUK)
    +948 ms T        D/C/E/F 100  97  93  95  komut  424/ 424  yon    -83  (ROTADAN KOPUK)
    +958 ms T        D/C/E/F 100  98  97  99  komut  424/ 424  yon    -83  (ROTADAN KOPUK)
    +968 ms T        D/C/E/F  89 100  99  81  komut  424/ 424  yon    -83  (ROTADAN KOPUK)
    +979 ms T        D/C/E/F  98  97  85  97  komut  424/ 424  yon    -83  (ROTADAN KOPUK)
    +989 ms T        D/C/E/F 100 100 100 100  komut  424/ 424  yon    -84  (ROTADAN KOPUK)
    +999 ms T        D/C/E/F 100 100 100 100  komut  424/ 424  yon    -85  (ROTADAN KOPUK)
   +1011 ms T        D/C/E/F 100 100 100 100  komut  424/ 424  yon    -86  (ROTADAN KOPUK)
   +1034 ms T        D/C/E/F 100 100 100 100  komut  424/ 424  yon    -87  (ROTADAN KOPUK)
   +1044 ms T        D/C/E/F  65  96  97  88  komut  424/ 424  yon    -89  (ROTADAN KOPUK)
   +1056 ms T        D/C/E/F  30  55  67  45  komut  424/ 424  yon    -90  (ROTADAN KOPUK)
   +1061 ms K        D/C/E/F  30  22  34  18  komut  548/ 548  yon    -91  (ROTADAN KOPUK)
   +1072 ms K        D/C/E/F  10   1  11   5  komut  548/ 548  yon    -91  (ROTADAN KOPUK)
   +1082 ms K        D/C/E/F   0   0   0   0  komut  548/ 548  yon    -92  (ROTADAN KOPUK)
   +1092 ms K        D/C/E/F   0   0   0   0  komut  548/ 548  yon    -92  (ROTADAN KOPUK)
   +1102 ms K        D/C/E/F   0   0   0   0  komut  548/ 548  yon    -92  (ROTADAN KOPUK)
   +1113 ms K        D/C/E/F   0   0   0   0  komut  548/ 548  yon    -92  (ROTADAN KOPUK)
   +1126 ms T        D/C/E/F   0   0   0   0  komut  468/ 546  yon    -93  (ROTADAN KOPUK)
   +1135 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon    -93  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  583 |  3.1 /  1.0 |  3.3 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  565 |  5.1 /  1.2 |  5.6 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.82 | SOL |  +59 |  326 | 10 L90C (+16) | kose | 2/100/99/100
  3.34 | SAG |  -64 |  294 | 9 R90C (-4) | kose | 100/98/98/11
  4.17 | SAG |  -66 |  327 | 8 R90C (-7) | kose | 99/97/100/0
  5.72 | SOL |  +56 |  298 | 7 L90C (-12) | kose | 7/97/95/98
  6.67 | SOL |  +20 |  181 | 6 GAP (-118) | duzeltme | 18/99/99/100
  6.95 | SAG | -107 |  561 | 6 GAP (-28) | duzeltme | 96/94/98/5

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.82 | Sol | 2 | 100 | Yay | S viraj sonu |
| 2 | 3.34 | Sağ | 11 | 98 | Yay | S viraj 2 |
| 3 | 4.17 | Sağ | 0 | 100 | Yay | S viraj 1 |
| 4 | 5.72 | Sol | 7 | 97 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.67 | Sol | 18 | 99 | Yay | kesikli bölüm |
| 6 | 6.95 | Sağ | 5 | 98 | Yay | kesikli bölüm |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.74 | 1.74 | Sağ | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.76 | 1.76 | Sol | 66 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.81 | 1.81 | Sol | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.06 | 2.07 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.11 | 2.11 | Sol | 26 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.34 | 3.34 | Sağ | 11 | altı | S viraj 2 | 3.34 sn dönüş başladı (okuma 11), 64° / 294 ms |
| 3.38 | 3.38 | Sağ | 50 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.56 | 3.57 | Sağ | 8 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.61 | 3.61 | Sağ | 52 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.21 | 4.21 | Sağ | 22 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.40 | 4.41 | Sağ | 24 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.45 | 4.45 | Sağ | 32 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.71 | 5.71 | Sol | 50 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.75 | 5.75 | Sol | 27 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.95 | 5.96 | Sol | 20 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.99 | 6.00 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.51 | 6.56 | Sol | 40 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.67 | 6.67 | Sol | 18 | altı | kesikli bölüm | 6.67 sn dönüş başladı (okuma 18), 20° / 181 ms |
| 6.74 | 6.77 | Sol | 14 | altı | kesikli bölüm | Yeni dönüş yok |
| 6.81 | 6.81 | Sol | 41 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.93 | 6.93 | Sağ | 34 | altı | kesikli bölüm | Yeni dönüş yok |
| 6.96 | 6.97 | Sağ | 22 | altı | kesikli bölüm | Yeni dönüş yok |
| 8.42 | 8.44 | Sol | 10 | altı | Konum belirsiz | Kavşak |
| 8.43 | 8.43 | Sağ | 18 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.7, 9 R90C 3.4, 8 R90C 4.2, 7 L90C 5.8, 6 GAP 7.2

Gorseller:
- docs/analiz/pyb3_v50_kosu2/2026-11-27-pyb3-v50-kosu2_kart.png
- docs/analiz/pyb3_v50_kosu2/2026-11-27-pyb3-v50-kosu2_donusler.png
- docs/analiz/pyb3_v50_kosu2/2026-11-27-pyb3-v50-kosu2_genel.png
- docs/analiz/pyb3_v50_kosu2/2026-11-27-pyb3-v50-kosu2_yon.png
- docs/analiz/pyb3_v50_kosu2/2026-11-27-pyb3-v50-kosu2_olay1.png
