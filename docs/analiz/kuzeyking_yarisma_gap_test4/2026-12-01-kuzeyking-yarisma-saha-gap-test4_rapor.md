# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test4

Kaynak: YOGUN bellek kaydi (393 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 4.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 92, siyah 28.
Hizalama: robot ve rota yonu arasinda ortalama 3.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 1274 / 14096 mm ilerledi).
Son durum: DUR. Donus 5 (kose 3, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 1.4 sn. Ani teker komut degisimi 21 (4.9/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (3.00 - 4.11 sn)
Yer: rota 1252 mm: onceki eleman 2 L90S (208 mm geride), sonraki 3 L60S (8 mm ileride)
- 300 mm robot yolunda rota 16 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -113 ms T        D/C/E/F  95  95 100 100  komut 1000/ 963  yon     -2 rota     -0 hata   -2  rota  1180 mm
    -101 ms T        D/C/E/F  94  94 100 100  komut 1000/ 994  yon     -2 rota     -0 hata   -1  rota  1189 mm
     -90 ms T        D/C/E/F  91  93 100 100  komut  979/1000  yon     -1 rota     -0 hata   -1  rota  1196 mm
     -80 ms T        D/C/E/F  88  96 100  97  komut 1000/ 977  yon     -1 rota     -0 hata   -1  rota  1205 mm
     -69 ms T        D/C/E/F  92  97 100  97  komut 1000/ 951  yon     -1 rota     -0 hata   -1  rota  1213 mm
     -58 ms T        D/C/E/F  89  95 100  98  komut 1000/ 957  yon     -1 rota     -0 hata   -0  rota  1222 mm
     -47 ms T        D/C/E/F  88  94 100  98  komut  992/1000  yon     -0 rota     -0 hata   -0  rota  1229 mm
     -35 ms T        D/C/E/F  86  91 100  99  komut  986/1000  yon     -0 rota     -0 hata   +0  rota  1241 mm
     -25 ms T        D/C/E/F  84  91  96  98  komut 1000/ 976  yon     +0 rota     -0 hata   +0  rota  1248 mm
     -13 ms T        D/C/E/F  87  89  95  93  komut 1000/ 972  yon     +0 rota     -0 hata   +0  rota  1248 mm
      +0 ms T        D/C/E/F  93  91  98  89  komut 1000/ 989  yon     +1 rota     +1 hata   +0  rota  1252 mm
     +12 ms T        D/C/E/F  98  94  99  88  komut 1000/ 951  yon     +1 rota     +1 hata   -0  rota  1256 mm
     +22 ms T        D/C/E/F 100 100 100  88  komut 1000/ 970  yon     +1 rota     +1 hata   -0  rota  1256 mm
     +34 ms T        D/C/E/F 100 100 100  87  komut 1000/ 965  yon     +1 rota     +1 hata   +0  rota  1256 mm
     +44 ms T        D/C/E/F 100 100 100  89  komut 1000/ 967  yon     +2 rota     +1 hata   +0  rota  1256 mm
     +54 ms T        D/C/E/F 100  96  98  84  komut 1000/ 967  yon     +2 rota     +1 hata   +1  rota  1256 mm
     +66 ms T        D/C/E/F 100  93  93  80  komut 1000/ 929  yon     +2 rota     +1 hata   +1  rota  1256 mm
     +77 ms T        D/C/E/F 100  92  91  80  komut 1000/ 936  yon     +2 rota     +1 hata   +1  rota  1256 mm
     +89 ms T        D/C/E/F 100  90  93  82  komut 1000/ 992  yon     +2 rota     +1 hata   +1  rota  1256 mm
     +99 ms T        D/C/E/F 100  93  94  80  komut 1000/ 944  yon     +2 rota     +1 hata   +1  rota  1256 mm
    +111 ms T        D/C/E/F 100  94  94  82  komut 1000/ 977  yon     +2 rota     +1 hata   +1  rota  1256 mm
    +123 ms T        D/C/E/F  98  94  96  83  komut 1000/ 976  yon     +3 rota     +1 hata   +2  rota  1256 mm
    +135 ms T        D/C/E/F  97  93  96  84  komut 1000/ 982  yon     +3 rota     +1 hata   +2  rota  1256 mm
    +146 ms T        D/C/E/F 100  97  97  86  komut 1000/ 987  yon     +3 rota     +3 hata   -0  rota  1260 mm
    +156 ms T        D/C/E/F 100 100  98  88  komut 1000/ 977  yon     +3 rota     +5 hata   -2  rota  1264 mm
    +168 ms T        D/C/E/F 100 100  95  91  komut 1000/ 967  yon     +3 rota     +5 hata   -2  rota  1264 mm
    +179 ms T        D/C/E/F  99  93  91  91  komut 1000/ 966  yon     +3 rota     +5 hata   -1  rota  1264 mm
    +193 ms T        D/C/E/F  96  90  89  89  komut 1000/ 976  yon     +4 rota     +5 hata   -1  rota  1264 mm
    +203 ms T        D/C/E/F  98  90  84  90  komut 1000/ 934  yon     +4 rota     +5 hata   -1  rota  1264 mm
    +215 ms T        D/C/E/F  99  87  83  91  komut 1000/ 990  yon     +4 rota     +5 hata   -1  rota  1264 mm
    +227 ms T        D/C/E/F 100  83  81  92  komut 1000/ 971  yon     +4 rota     +5 hata   -0  rota  1264 mm
    +239 ms T        D/C/E/F 100  85  83  92  komut 1000/ 969  yon     +5 rota     +5 hata   -0  rota  1264 mm
    +250 ms T        D/C/E/F 100  87  86  93  komut 1000/ 965  yon     +5 rota     +5 hata   +0  rota  1264 mm
    +262 ms T        D/C/E/F 100  88  90  97  komut 1000/ 967  yon     +5 rota     +5 hata   +0  rota  1264 mm
    +274 ms T        D/C/E/F 100  91  92 100  komut 1000/ 966  yon     +5 rota     +5 hata   +1  rota  1264 mm
    +287 ms T        D/C/E/F  99  90  91  98  komut 1000/ 968  yon     +6 rota     +5 hata   +1  rota  1264 mm
    +298 ms T        D/C/E/F  94  87  90  94  komut 1000/ 969  yon     +6 rota     +5 hata   +1  rota  1264 mm
    +320 ms T        D/C/E/F  90  87  88  94  komut 1000/ 969  yon     +6 rota     +5 hata   +1  rota  1264 mm
    +330 ms T        D/C/E/F  95  85  86  85  komut 1000/ 974  yon     +6 rota     +5 hata   +2  rota  1264 mm
    +342 ms T        D/C/E/F  94  85  87  86  komut 1000/ 961  yon     +7 rota     +5 hata   +2  rota  1264 mm
    +352 ms T        D/C/E/F  95  87  90  87  komut 1000/ 964  yon     +7 rota     +5 hata   +2  rota  1264 mm
    +364 ms T        D/C/E/F  95  88  91  86  komut 1000/ 970  yon     +7 rota     +5 hata   +2  rota  1264 mm
    +377 ms T        D/C/E/F  94  92  90  84  komut 1000/ 974  yon     +7 rota     +5 hata   +3  rota  1264 mm
    +387 ms T        D/C/E/F  90  92  85  83  komut 1000/ 948  yon     +8 rota     +5 hata   +3  rota  1264 mm
    +399 ms T        D/C/E/F  89  92  86  81  komut 1000/ 927  yon     +8 rota     +5 hata   +3  rota  1264 mm
    +410 ms T        D/C/E/F  88  89  88  78  komut 1000/ 971  yon     +8 rota    +10 hata   -2  rota  1271 mm
    +423 ms T        D/C/E/F  87  89  88  79  komut 1000/ 968  yon     +8 rota    +11 hata   -3  rota  1272 mm
    +434 ms T        D/C/E/F  88  94  90  81  komut 1000/ 967  yon     +8 rota    +11 hata   -3  rota  1272 mm
    +445 ms T        D/C/E/F  89  96  96  83  komut 1000/ 976  yon     +8 rota    +11 hata   -3  rota  1272 mm
    +456 ms T        D/C/E/F  89  97  97  84  komut 1000/ 980  yon     +8 rota    +11 hata   -3  rota  1272 mm
    +468 ms T        D/C/E/F  92  97  99  83  komut 1000/ 984  yon     +9 rota    +11 hata   -2  rota  1272 mm
    +478 ms T        D/C/E/F  96  98 100  83  komut 1000/ 984  yon     +9 rota    +11 hata   -2  rota  1272 mm
    +488 ms T        D/C/E/F  98  97  99  84  komut 1000/ 982  yon     +9 rota    +11 hata   -2  rota  1272 mm
    +500 ms T        D/C/E/F  99  98 100  84  komut 1000/ 975  yon     +9 rota    +11 hata   -2  rota  1272 mm
    +510 ms T        D/C/E/F  96  95  99  85  komut 1000/ 976  yon     +9 rota    +11 hata   -2  rota  1272 mm
    +521 ms T        D/C/E/F  97  96  98  88  komut 1000/ 980  yon     +9 rota    +11 hata   -2  rota  1272 mm
    +532 ms T        D/C/E/F  97  94  97  90  komut 1000/ 976  yon     +9 rota    +11 hata   -2  rota  1272 mm
    +542 ms T        D/C/E/F  98  94  97  91  komut 1000/ 962  yon    +10 rota    +11 hata   -1  rota  1272 mm
    +554 ms T        D/C/E/F  96  91  97  92  komut  998/1000  yon    +10 rota    +11 hata   -1  rota  1272 mm
    +565 ms T        D/C/E/F  93  88  96  87  komut  988/1000  yon    +10 rota    +11 hata   -1  rota  1272 mm
    +577 ms T        D/C/E/F  92  86  93  85  komut  991/1000  yon    +10 rota    +11 hata   -1  rota  1272 mm
    +587 ms T        D/C/E/F 100  86  95  87  komut  982/1000  yon    +11 rota    +11 hata   -0  rota  1272 mm
    +598 ms T        D/C/E/F  99  88  94  89  komut 1000/ 978  yon    +11 rota    +11 hata   -0  rota  1272 mm
    +609 ms T        D/C/E/F  97  85  91  86  komut 1000/ 981  yon    +11 rota    +11 hata   +0  rota  1272 mm
    +619 ms T        D/C/E/F  96  83  87  84  komut 1000/ 943  yon    +11 rota    +11 hata   +0  rota  1272 mm
    +629 ms T        D/C/E/F  92  66  36  84  komut 1000/ 766  yon    +12 rota    +11 hata   +1  rota  1272 mm
    +641 ms T        D/C/E/F  46  11   0  84  komut  967/1000  yon    +12 rota    +11 hata   +1  rota  1272 mm
    +645 ms SOL_BAS  D/C/E/F   1  11   4  81  komut -1000/1000  yon    +12 rota    +11 hata   +1  rota  1272 mm
    +656 ms SOL      D/C/E/F   0   0  58  78  komut -1000/1000  yon    +12 rota    +11 hata   +1  rota  1272 mm
    +666 ms SOL      D/C/E/F  41  24  83  78  komut -1000/1000  yon    +13 rota    +11 hata   +2  rota  1272 mm
    +676 ms SOL      D/C/E/F  84  75  87  83  komut -1000/1000  yon    +13 rota    +11 hata   +2  rota  1272 mm
    +686 ms SOL      D/C/E/F  90  84  90  93  komut -1000/1000  yon    +13 rota    +11 hata   +2  rota  1272 mm
    +696 ms SOL      D/C/E/F  94  89  87 100  komut    0/1000  yon    +14 rota    +11 hata   +3  rota  1272 mm
    +706 ms SOL      D/C/E/F  86  86  82  99  komut    0/1000  yon    +14 rota    +13 hata   +1  rota  1274 mm
    +717 ms SOL      D/C/E/F  82  79  82  90  komut    0/1000  yon    +15 rota    +16 hata   -1  rota  1277 mm
    +730 ms SOL      D/C/E/F  91  87  94   8  komut    0/1000  yon    +17 rota    +19 hata   -2  rota  1280 mm
    +740 ms SOL      D/C/E/F  86  84 100   0  komut    0/1000  yon    +19 rota    +19 hata   -0  rota  1280 mm
    +750 ms SOL      D/C/E/F  90  85 100   0  komut    0/1000  yon    +20 rota    +19 hata   +1  rota  1280 mm
    +760 ms SOL      D/C/E/F  92  92  53   0  komut    0/1000  yon    +22 rota    +21 hata   +1  rota  1282 mm
    +772 ms SOL      D/C/E/F  90  94   2   0  komut    0/1000  yon    +25 rota    +28 hata   -4  rota  1288 mm
    +783 ms SOL      D/C/E/F  89  87   0   0  komut    0/1000  yon    +27 rota    +28 hata   -1  rota  1288 mm
    +793 ms SOL      D/C/E/F  89  74   0   0  komut    0/1000  yon    +29 rota    +29 hata   +1  rota  1288 mm
    +803 ms SOL      D/C/E/F  91  60   0   0  komut    0/1000  yon    +31 rota    +33 hata   -2  rota  1292 mm
    +813 ms SOL      D/C/E/F  94  49   0   0  komut    0/1000  yon    +34 rota    +38 hata   -4  rota  1296 mm
    +818 ms SOL      D/C/E/F  94  36   0   0  komut    0/1000  yon    +35 rota    +39 hata   -4  rota  1296 mm
    +828 ms SOL_BIT  D/C/E/F  90  29   0   0  komut 1000/   0  yon    +37 rota    +38 hata   -0  rota  1296 mm
    +840 ms T        D/C/E/F  90  25   0   0  komut 1000/   0  yon    +40 rota    +38 hata   +2  rota  1296 mm
    +850 ms T        D/C/E/F  94  23   0   0  komut 1000/   0  yon    +43 rota    +38 hata   +4  rota  1296 mm
    +861 ms T        D/C/E/F  96  21   0   0  komut 1000/   0  yon    +45 rota    +38 hata   +7  rota  1296 mm
    +873 ms T        D/C/E/F  95  20   0   0  komut 1000/   0  yon    +47 rota    +38 hata   +9  rota  1296 mm
    +883 ms T        D/C/E/F  98  16   0   0  komut 1000/   0  yon    +48 rota    +39 hata   +9  rota  1296 mm
    +893 ms T        D/C/E/F 100  16   0   0  komut 1000/ 560  yon    +48 rota    +38 hata  +10  rota  1296 mm
    +904 ms T        D/C/E/F  98   0   0   0  komut 1000/ 791  yon    +48 rota    +38 hata  +10  rota  1296 mm
    +916 ms T        D/C/E/F 100   0   0   0  komut 1000/ 916  yon    +48 rota    +38 hata  +10  rota  1296 mm
    +921 ms SAG_BAS  D/C/E/F 100   0   0   0  komut 1000/-1000  yon    +47 rota    +38 hata   +9  rota  1296 mm
    +931 ms SAG      D/C/E/F 100   0   0   0  komut 1000/-1000  yon    +46 rota    +38 hata   +8  rota  1296 mm
    +941 ms SAG      D/C/E/F 100   0   0   0  komut 1000/   0  yon    +45 rota    +38 hata   +7  rota  1296 mm
    +951 ms SAG_BIT  D/C/E/F  37   0   0   0  komut 1000/1000  yon    +44 rota    +38 hata   +6  rota  1296 mm
    +961 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +43 rota    +38 hata   +5  rota  1296 mm
    +971 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +41 rota    +38 hata   +3  rota  1296 mm
    +981 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +39 rota    +38 hata   +2  rota  1296 mm
    +991 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +38 rota    +38 hata   -0  rota  1296 mm
   +1001 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +36 rota    +38 hata   -1  rota  1296 mm
   +1012 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +35 rota    +38 hata   -3  rota  1296 mm
   +1022 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +34 rota    +38 hata   -4  rota  1296 mm
   +1034 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +33 rota    +38 hata   -5  rota  1296 mm
   +1044 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +32 rota    +38 hata   -6  rota  1296 mm
   +1054 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +32 rota    +38 hata   -6  rota  1296 mm
   +1064 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +31 rota    +38 hata   -7  rota  1296 mm
   +1074 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +31 rota    +38 hata   -7  rota  1296 mm
   +1085 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +31 rota    +38 hata   -7  rota  1296 mm
   +1097 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +31 rota    +38 hata   -7  rota  1296 mm
   +1109 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +31 rota    +38 hata   -7  rota  1296 mm
   +1120 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +31 rota    +38 hata   -7  rota  1296 mm
   +1130 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +32 rota    +38 hata   -5  rota  1296 mm
   +1140 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +35 rota    +38 hata   -3  rota  1296 mm
   +1150 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +38 rota    +38 hata   -1  rota  1296 mm
```

## Kavsaklar
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  649 | 16.1 /  5.0 | 10.7 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.88 | SAG |  -96 |  481 | 1 R90S (+0) | kose | 92/38/3/0
  1.81 | SOL | +105 |  462 | 2 L90S (-51) | kose | 0/33/80/84
  2.42 | SAG |  -23 |  196 | 2 L90S (+92) | ters_kipirti | 70/78/82/30
  3.65 | SOL |  +25 |  183 | 3 L60S (+12) | kose | 1/11/4/81
  3.92 | SAG |   -3 |   30 | 3 L60S (+36) | ters_kipirti | 100/0/0/0

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 5 tetik, 4 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.88 | Sağ | 0 | 3 | Keskin | üst kenar sonu köşesi |
| 2 | 1.81 | Sol | 0 | 33 | Keskin | iç basamak |
| 3 | 2.42 | Sağ | 30 | 82 | Yay | iç basamak |
| 4 | 3.65 | Sol | 1 | 11 | Keskin | çapraz başlangıcı |
| 5 | 3.92 | Sağ | 0 | 0 | Keskin | çapraz başlangıcı |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.10 | Sağ | 69 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.87 | 0.87 | Sağ | 35 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 0.90 | 0.90 | Sağ | 63 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.29 | 1.32 | Sağ | 9 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.80 | 1.80 | Sol | 45 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 1.83 | 1.83 | Sol | 40 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 2.22 | 2.23 | Sol | 11 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.36 | 2.46 | Sağ | 8 | altı | iç basamak | 2.42 sn dönüş başladı (okuma 30), 23° / 196 ms, keskin köşe |
| 2.42 | 2.43 | Sol | 70 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 2.54 | 2.56 | Sağ | 16 | altı | iç basamak sonrası | Yeni dönüş yok |
| 2.63 | 2.63 | Sol | 44 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 2.66 | 2.66 | Sol | 40 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 3.64 | 3.64 | Sol | 46 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 3.67 | 3.67 | Sol | 41 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 3.73 | 3.73 | Sağ | 8 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 3.95 | 3.95 | Sol | 37 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 0.9, 2 L90S 1.9, 3 L60S 3.1

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test4/2026-12-01-kuzeyking-yarisma-saha-gap-test4_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test4/2026-12-01-kuzeyking-yarisma-saha-gap-test4_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test4/2026-12-01-kuzeyking-yarisma-saha-gap-test4_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test4/2026-12-01-kuzeyking-yarisma-saha-gap-test4_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test4/2026-12-01-kuzeyking-yarisma-saha-gap-test4_olay1.png
