# Kosu analizi: 2026-11-28-kuzeyking-ccw-kosu2-seyrek

Kaynak: seyrek KZK satirlari (376 satir; donus icleri yok). Yon: saat yonu tersi (CCW). Sure 25.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 88, siyah 27.
Hizalama: robot ve rota yonu arasinda ortalama 3.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: 23.76 sn.
Son durum: DUR_SAHA_DISI. Donus 30 (kose 30, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 8.7 sn. Ani teker komut degisimi 119 (4.6/sn).

## Kritik olaylar

### 1. FAZLA_YOL  (9.49 - 9.85 sn)
Yer: rota 5592 mm: onceki eleman 34 L90S (132 mm geride), sonraki 32 R90S (372 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -758 ms robotun SAGINDA 15 mm, -645 ms robotun SOLUNDA 13 mm, -592 ms robotun SOLUNDA 22 mm, -559 ms robotun SOLUNDA 34 mm, -102 ms robotun SAGINDA 13 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -758 ms T        D/C/E/F  92  85  18  90  komut 1000/ 838  yon    +90 rota    +88 hata   +3  rota  5166 mm
    -707 ms T        D/C/E/F  89  80  87  90  komut  838/1000  yon    +86 rota    +87 hata   -1  rota  5204 mm
    -645 ms T        D/C/E/F  91  39  90  86  komut  743/1000  yon    +85 rota    +87 hata   -2  rota  5237 mm
    -592 ms T        D/C/E/F  84  64  91  89  komut 1000/ 908  yon    +88 rota    +89 hata   -0  rota  5333 mm
    -559 ms SOL_BAS  D/C/E/F   5  68  66  84  komut -800/1000  yon    +91 rota    +89 hata   +3  rota  5385 mm
    -256 ms SOL_BIT  D/C/E/F   -  57  88   -  komut -300/1000  yon   +163 rota   +166 hata   -2  rota  5447 mm
    -206 ms T        D/C/E/F  86  90  89  87  komut 1000/ 738  yon   +178 rota   +178 hata   +0  rota  5466 mm
    -155 ms T        D/C/E/F  86  88  94  85  komut  951/1000  yon   +182 rota   +178 hata   +4  rota  5492 mm
    -102 ms T        D/C/E/F  84  84  88  79  komut 1000/ 964  yon   +182 rota   +176 hata   +6  rota  5528 mm
     -52 ms T        D/C/E/F  94  91  97  90  komut  946/1000  yon   +182 rota   +178 hata   +4  rota  5566 mm
      +0 ms T        D/C/E/F  97  83  92  91  komut  971/1000  yon   +182 rota   +184 hata   -1  rota  5592 mm
     +51 ms T        D/C/E/F  94  78  88  93  komut  962/1000  yon   +182 rota   +184 hata   -1  rota  5592 mm
    +102 ms T        D/C/E/F  95  78  85  89  komut  971/1000  yon   +183 rota   +184 hata   -0  rota  5592 mm
    +155 ms T        D/C/E/F  93  82  85  88  komut 1000/ 963  yon   +184 rota   +184 hata   +1  rota  5592 mm
    +205 ms T        D/C/E/F  95  87  88  92  komut 1000/ 992  yon   +184 rota   +184 hata   +1  rota  5592 mm
    +257 ms T        D/C/E/F  96  94  92  91  komut  993/1000  yon   +184 rota   +184 hata   +1  rota  5592 mm
    +309 ms T        D/C/E/F  96  95  97  91  komut 1000/ 993  yon   +184 rota   +184 hata   +1  rota  5592 mm
    +358 ms SOL_BAS  D/C/E/F  29  91  98  93  komut -800/1000  yon   +184 rota   +185 hata   -0  rota  5595 mm
    +578 ms SOL_BIT  D/C/E/F   -  85  86   -  komut    0/1000  yon   +219 rota   +224 hata   -5  rota  5654 mm
    +780 ms T        D/C/E/F  90  93  99  95  komut  605/1000  yon   +209 rota   +224 hata  -15  rota  5714 mm
    +830 ms T        D/C/E/F  93  92  22  89  komut 1000/ 957  yon   +197 rota   +223 hata  -26  rota  5735 mm
    +884 ms T        D/C/E/F  96  27  97  85  komut  718/1000  yon   +191 rota   +223 hata  -32  rota  5765 mm
```

### 2. FAZLA_YOL + ROTADAN_KOPMA, ROTA_ATLAMA  (11.87 - 12.80 sn)
Yer: rota 6392 mm: onceki eleman 32 R90S (356 mm geride), sonraki 30 R90S (352 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 1040 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan +50 derece farkli
- geri girdigi yer: rota 7544 mm, eleman 28 L90S'den 104 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 32 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -404 ms robotun SOLUNDA 12 mm, -352 ms robotun SOLUNDA 15 mm, -327 ms robotun SOLUNDA 36 mm, -100 ms robotun SOLUNDA 10 mm, -50 ms robotun SOLUNDA 12 mm
- olaydan onceki 3 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -611 ms T        D/C/E/F  71  34  94  86  komut  588/1000  yon   +119 rota   +134 hata  -14  rota  6122 mm
    -561 ms T        D/C/E/F  93  20  94  86  komut  761/1000  yon   +120 rota   +134 hata  -13  rota  6156 mm
    -509 ms T        D/C/E/F  95  61  75  85  komut 1000/ 876  yon   +124 rota   +134 hata  -10  rota  6196 mm
    -456 ms T        D/C/E/F  80  80  49  70  komut 1000/ 737  yon   +126 rota   +134 hata   -8  rota  6234 mm
    -404 ms T        D/C/E/F  68  59  82  76  komut  788/1000  yon   +124 rota   +134 hata   -9  rota  6273 mm
    -352 ms T        D/C/E/F  83  13  78  93  komut  704/1000  yon   +122 rota   +133 hata  -11  rota  6314 mm
    -327 ms SOL_BAS  D/C/E/F  29  44  83  92  komut -800/1000  yon   +123 rota   +132 hata   -9  rota  6334 mm
    -150 ms SOL_BIT  D/C/E/F   -  40  97   -  komut    0/1000  yon   +158 rota   +158 hata   +0  rota  6384 mm
    -100 ms T        D/C/E/F  83  36  87  80  komut  799/1000  yon   +169 rota   +173 hata   -3  rota  6392 mm
     -50 ms T        D/C/E/F  92  65  87  87  komut  870/1000  yon   +170 rota   +172 hata   -2  rota  6392 mm
      +0 ms T        D/C/E/F  95  43  82  83  komut  880/1000  yon   +171 rota   +172 hata   -1  rota  6392 mm
     +50 ms T        D/C/E/F  94  57  80  85  komut  974/1000  yon   +173 rota   +172 hata   +1  rota  6392 mm
    +102 ms T        D/C/E/F  92  71  76  86  komut 1000/ 969  yon   +175 rota   +172 hata   +3  rota  6392 mm
    +153 ms T        D/C/E/F  94  73  74  86  komut  999/1000  yon   +176 rota   +172 hata   +4  rota  6392 mm
    +203 ms T        D/C/E/F  66  77  83  86  komut  779/1000  yon   +176 rota   +172 hata   +4  rota  6392 mm
    +244 ms SOL_BAS  D/C/E/F  11  76  87  88  komut -800/1000  yon   +176 rota   +172 hata   +4  rota  6392 mm
    +604 ms SOL_BIT  D/C/E/F   -  19  86   -  komut  600/1000  yon   +261 rota   +230 hata  +31  rota  6580 mm
    +656 ms T        D/C/E/F  95  79  82  87  komut 1000/ 707  yon   +271  (ROTADAN KOPUK)
    +706 ms T        D/C/E/F  95  91  18  90  komut 1000/ 650  yon   +274  (ROTADAN KOPUK)
    +759 ms T        D/C/E/F  94  91   5  91  komut 1000/ 676  yon   +273 rota   +269 hata   +4  rota  7559 mm
    +810 ms T        D/C/E/F  91  58  33  91  komut  958/1000  yon   +270 rota   +269 hata   +1  rota  7592 mm
    +835 ms K        D/C/E/F   0  66  26   2  komut 1000/1000  yon   +268 rota   +269 hata   -1  rota  7612 mm
    +887 ms T        D/C/E/F  92  75  89  89  komut  893/1000  yon   +266 rota   +269 hata   -2  rota  7649 mm
    +937 ms T        D/C/E/F  98  62  90  91  komut  894/1000  yon   +266 rota   +269 hata   -3  rota  7688 mm
    +989 ms T        D/C/E/F  91  69  85  91  komut  976/1000  yon   +268 rota   +269 hata   -1  rota  7729 mm
   +1039 ms T        D/C/E/F  93  79  82  87  komut 1000/ 984  yon   +269 rota   +269 hata   +0  rota  7770 mm
   +1094 ms T        D/C/E/F  91  78  84  92  komut  991/1000  yon   +269 rota   +269 hata   +0  rota  7815 mm
   +1145 ms T        D/C/E/F  91  82  82  89  komut 1000/ 992  yon   +269 rota   +269 hata   +0  rota  7859 mm
```

### 3. ROTA_ATLAMA + ROTA_ATLAMA  (24.03 - 24.55 sn)
Yer: rota 14269 mm: onceki eleman 11 L90C (285 mm geride), sonraki 10 L90C (787 mm ileride)
- 300 mm robot yolunda rota 568 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -257 ms robotun SAGINDA 9 mm, -206 ms robotun SAGINDA 16 mm, -153 ms robotun SAGINDA 16 mm, -102 ms robotun SAGINDA 16 mm, -51 ms robotun SAGINDA 16 mm
- olaydan onceki 3 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -605 ms T        D/C/E/F  94  50  95  88  komut  895/1000  yon  +1066 rota  +1068 hata   -1  rota 13951 mm
    -554 ms T        D/C/E/F  98  87  97  90  komut 1000/ 981  yon  +1068 rota  +1068 hata   +0  rota 13952 mm
    -504 ms T        D/C/E/F  95  94  98  91  komut 1000/ 995  yon  +1069 rota  +1076 hata   -7  rota 13970 mm
    -454 ms SOL_BAS  D/C/E/F  27  94  98  91  komut -800/1000  yon  +1069 rota  +1082 hata  -12  rota 14011 mm
    -308 ms SOL_BIT  D/C/E/F   -  18  88   -  komut    0/1000  yon  +1090 rota  +1081 hata   +9  rota 14084 mm
    -257 ms T        D/C/E/F  95  81  65  89  komut 1000/ 740  yon  +1102 rota  +1083 hata  +19  rota 14102 mm
    -206 ms T        D/C/E/F  92  88   0  94  komut 1000/ 754  yon  +1102 rota  +1082 hata  +20  rota 14128 mm
    -153 ms T        D/C/E/F  93  95   0  89  komut 1000/ 683  yon  +1097 rota  +1082 hata  +15  rota 14160 mm
    -102 ms T        D/C/E/F  92  95   0  92  komut 1000/ 711  yon  +1093 rota  +1082 hata  +11  rota 14195 mm
     -51 ms T        D/C/E/F  97  95  10  91  komut 1000/ 783  yon  +1088 rota  +1082 hata   +6  rota 14230 mm
      +0 ms T        D/C/E/F  95  88  64  88  komut  975/1000  yon  +1084 rota  +1082 hata   +2  rota 14269 mm
     +52 ms T        D/C/E/F  95  83  88  89  komut  969/1000  yon  +1082 rota  +1082 hata   +0  rota 14307 mm
    +105 ms T        D/C/E/F  93  76  87  88  komut  955/1000  yon  +1082 rota  +1082 hata   +0  rota 14350 mm
    +156 ms T        D/C/E/F  95  79  79  89  komut  999/1000  yon  +1082 rota  +1082 hata   +0  rota 14391 mm
    +209 ms T        D/C/E/F  97  80  76  92  komut  995/1000  yon  +1082 rota  +1082 hata   +1  rota 14435 mm
    +262 ms T        D/C/E/F  96  84  70  88  komut 1000/ 945  yon  +1082 rota  +1082 hata   +1  rota 14479 mm
    +315 ms T        D/C/E/F  94  87  70  91  komut 1000/ 950  yon  +1082 rota  +1082 hata   +0  rota 14523 mm
    +365 ms T        D/C/E/F  90  84  82  89  komut  955/1000  yon  +1081 rota  +1082 hata   -1  rota 14839 mm
    +416 ms T        D/C/E/F  95  74  91  88  komut  921/1000  yon  +1080 rota  +1082 hata   -2  rota 14881 mm
    +468 ms T        D/C/E/F  87  75  92  90  komut  971/1000  yon  +1081 rota  +1082 hata   -0  rota 14924 mm
    +519 ms T        D/C/E/F  89  75  90  89  komut  957/1000  yon  +1082 rota  +1082 hata   +1  rota 14966 mm
    +572 ms T        D/C/E/F  62  23  88  78  komut  456/1000  yon  +1083 rota  +1082 hata   +2  rota 15009 mm
    +624 ms T        D/C/E/F  74  61  72  74  komut  999/1000  yon  +1085 rota  +1084 hata   +2  rota 15051 mm
    +640 ms SOL_BAS  D/C/E/F  20  64  68  81  komut -800/1000  yon  +1086 rota  +1087 hata   -1  rota 15064 mm
    +926 ms SOL_BIT  D/C/E/F   -  22  93   -  komut    0/1000  yon  +1148 rota  +1149 hata   -1  rota 15176 mm
```

## Kavsaklar
- eleman 27 X, 12.9 sn: K algisi yok, donus -, yon degisimi +3 -> duz gecti
- eleman 23 X, 15.0 sn: K algisi VAR, donus -, yon degisimi +0 -> duz gecti
- eleman 17 X, 18.9 sn: K algisi yok, donus -, yon degisimi +12 -> duz gecti
- eleman 13 X, 21.3 sn: K algisi VAR, donus -, yon degisimi -1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  767 |  6.0 /  2.3 |  0.0 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  793 |  4.0 /  1.5 |  7.0 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  769 |  4.0 /  1.4 |  0.0 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  642 |  7.0 /  2.9 | 14.7 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  712 | 14.0 /  4.5 |  6.6 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  467 | 39.0 / 15.4 |  5.6 | 2 |  71% | 1
32 R90S  -> 31 L90S  |  316 |  729 |  7.0 /  2.7 |  6.6 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.34 | SOL |  +54 |  240 | 10 L90C (+14) | kose | 7/75/76/80
  2.46 | SAG |  -78 |  346 | 9 R90C (+3) | kose | 86/83/76/1
  3.10 | SAG |  -66 |  278 | 8 R90C (+11) | kose | 87/85/38/20
  4.18 | SOL |  +66 |  271 | 7 L90C (+0) | kose | 7/84/95/89
  5.22 | SOL |  +66 |  282 | 5 L90C (+13) | kose | 24/41/94/88
  5.77 | SOL |  +55 |  263 | 4 L60S (-52) | kose | 0/29/67/87
  6.52 | SAG |  -53 |  271 | 3 R60S (-4) | kose | 83/73/20/23
  7.17 | SAG |  -93 |  421 | 2 R90S (-8) | kose | 88/77/44/28
  7.86 | SOL |  +50 |  203 | 1 L90S (-1) | kose | 9/45/91/87
  8.93 | SOL |  +72 |  303 | 34 L90S (+1) | kose | 5/68/66/84
  9.85 | SOL |  +35 |  220 | 33 L45S (+15) | kose | 29/91/98/93
 10.41 | SOL |  +25 |  140 | 33 L45S (+208) | kose | 25/90/96/89
 10.74 | SAG |  -94 |  404 | 32 R90S (-11) | kose | 93/57/92/22
 11.54 | SOL |  +35 |  177 | 31 L90S (-18) | kose | 29/44/83/92
 12.11 | SOL |  +85 |  360 | 31 L90S (+40) | kose | 11/76/87/88
 13.21 | SOL |  +69 |  283 | 26 L90C (+10) | kose | 0/81/98/92
 13.80 | SOL |  +63 |  253 | 25 L90C (-1) | kose | 8/35/85/87
 14.42 | SOL |  +79 |  355 | 24 L90C (-4) | kose | 5/85/87/92
 15.54 | SAG |  -66 |  281 | 22 R90C (-6) | kose | 93/92/53/14
 16.09 | SOL |  +56 |  234 | 21 L90C (+16) | kose | 6/80/92/92
 16.56 | SOL |  +58 |  242 | 20 L90C (-39) | kose | 8/84/94/89
 17.55 | SOL |  +83 |  376 | 19 L90S (-13) | kose | 0/47/84/87
 18.31 | SAG |  -90 |  423 | 18 R90S (-5) | kose | 78/75/67/20
 19.39 | SOL |  +93 |  430 | 16 L90S (-3) | kose | 0/32/81/89
 20.06 | SOL |  +71 |  339 | 15 L90S (+4) | kose | 0/21/8/87
 20.65 | SOL |  +81 |  346 | 14 L90S (-12) | kose | 18/80/91/89
 21.86 | SOL |  +85 |  379 | 12 L90S (+0) | kose | 3/25/72/86
 22.98 | SOL |  +44 |  182 | 11 L90C (+13) | kose | 9/81/95/89
 23.58 | SOL |  +21 |  146 | 11 L90C (+203) | kose | 27/94/98/91
 24.67 | SOL |  +62 |  286 | 10 L90C (+8) | kose | 20/64/68/81

## Numaralı dış sensör dönüşleri
İlk tur: 30 tetik, 13 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.34 | Sol | 7 | 75 | Yay | S viraj sonu |
| 2 | 2.46 | Sağ | 1 | 76 | Yay | S viraj 2 |
| 3 | 3.10 | Sağ | 20 | 38 | Keskin | S viraj 1 |
| 4 | 4.18 | Sol | 7 | 84 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.22 | Sol | 24 | 41 | Keskin | sağ üst yuvarlak köşe |
| 6 | 5.77 | Sol | 0 | 29 | Keskin | çapraz sonu |
| 7 | 6.52 | Sağ | 23 | 20 | Keskin | çapraz başlangıcı |
| 8 | 7.17 | Sağ | 28 | 44 | Keskin | iç basamak |
| 9 | 7.86 | Sol | 9 | 45 | Keskin | üst kenar sonu köşesi |
| 10 | 8.93 | Sol | 5 | 68 | Yay | sol üst köşe (bitişten önce) |
| 11 | 9.85 | Sol | 29 | 91 | Yay | zikzak çıkışı |
| 12 | 10.41 | Sol | 25 | 90 | Yay | zikzak çıkışı |
| 13 | 10.74 | Sağ | 22 | 92 | Yay | zikzak 3. köşe |
| 14 | 11.54 | Sol | 29 | 44 | Keskin | zikzak 2. köşe |
| 15 | 12.11 | Sol | 11 | 76 | Yay | zikzak 2. köşe |
| 16 | 13.21 | Sol | 0 | 81 | Yay | yuvarlak kare 3. köşe |
| 17 | 13.80 | Sol | 8 | 35 | Keskin | yuvarlak kare 2. köşe |
| 18 | 14.42 | Sol | 5 | 85 | Yay | yuvarlak kare 1. köşe |
| 19 | 15.54 | Sağ | 14 | 53 | Yay | yuvarlak kare girişi |
| 20 | 16.09 | Sol | 6 | 80 | Yay | sol alt yuvarlak köşe 2 |
| 21 | 16.56 | Sol | 8 | 84 | Yay | sol alt yuvarlak köşe |
| 22 | 17.55 | Sol | 0 | 47 | Keskin | alt basamak |
| 23 | 18.31 | Sağ | 20 | 67 | Yay | kare çıkışı |
| 24 | 18.87 | Sol | 6 | 3 | Keskin | sağ kare kavşağı (2. geçiş) |
| 25 | 19.39 | Sol | 0 | 32 | Keskin | sağ kare 3. köşe |
| 26 | 20.06 | Sol | 0 | 21 | Keskin | sağ kare 2. köşe |
| 27 | 20.65 | Sol | 18 | 80 | Yay | sağ kare 1. köşe |
| 28 | 21.86 | Sol | 3 | 25 | Keskin | sağ kare girişi |
| 29 | 22.98 | Sol | 9 | 81 | Yay | sağ alt yuvarlak köşe |
| 30 | 23.58 | Sol | 27 | 94 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.06 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.06 | 0.06 | Sol | 67 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.25 | 1.25 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.75 | 1.81 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.05 | 3.10 | Sağ | 20 | altı | S viraj 1 | 3.10 sn dönüş başladı (okuma 20), 66° / 278 ms |
| 5.22 | 5.22 | Sol | 24 | altı | sağ üst yuvarlak köşe | 5.22 sn dönüş başladı (okuma 24), 66° / 282 ms |
| 6.52 | 6.52 | Sağ | 23 | altı | çapraz başlangıcı | 6.52 sn dönüş başladı (okuma 23), 53° / 271 ms, keskin köşe |
| 7.17 | 7.17 | Sağ | 28 | altı | iç basamak | 7.17 sn dönüş başladı (okuma 28), 93° / 421 ms, keskin köşe |
| 7.80 | 7.86 | Sol | 9 | altı | üst kenar sonu köşesi | 7.86 sn dönüş başladı (okuma 9), 50° / 203 ms, keskin köşe |
| 9.85 | 9.85 | Sol | 29 | altı | zikzak çıkışı | 9.85 sn dönüş başladı (okuma 29), 35° / 220 ms, keskin köşe |
| 10.41 | 10.41 | Sol | 25 | altı | zikzak çıkışı | 10.41 sn dönüş başladı (okuma 25), 25° / 140 ms, keskin köşe |
| 10.74 | 10.74 | Sağ | 22 | altı | zikzak 3. köşe | 10.74 sn dönüş başladı (okuma 22), 94° / 404 ms, keskin köşe |
| 11.25 | 11.25 | Sol | 71 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 11.41 | 11.41 | Sağ | 70 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.46 | 11.46 | Sol | 68 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.54 | 11.54 | Sol | 29 | altı | zikzak 2. köşe | 11.54 sn dönüş başladı (okuma 29), 35° / 177 ms, keskin köşe |
| 12.07 | 12.11 | Sol | 11 | altı | zikzak 2. köşe | 12.11 sn dönüş başladı (okuma 11), 85° / 360 ms, keskin köşe |
| 13.80 | 13.80 | Sol | 8 | altı | yuvarlak kare 2. köşe | 13.80 sn dönüş başladı (okuma 8), 63° / 253 ms |
| 14.42 | 14.42 | Sol | 47 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.09 | 15.09 | Sağ | 69 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.09 | 15.09 | Sol | 34 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.54 | 15.54 | Sağ | 14 | altı | yuvarlak kare girişi | 15.54 sn dönüş başladı (okuma 14), 66° / 281 ms |
| 16.03 | 16.03 | Sol | 54 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 16.56 | 16.56 | Sol | 8 | altı | sol alt yuvarlak köşe | 16.56 sn dönüş başladı (okuma 8), 58° / 242 ms |
| 17.54 | 17.54 | Sol | 44 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 18.29 | 18.29 | Sol | 69 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 18.31 | 18.31 | Sağ | 20 | altı | kare çıkışı | 18.31 sn dönüş başladı (okuma 20), 90° / 423 ms, keskin köşe |
| 18.90 | 18.90 | Sağ | 23 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.00 | 19.00 | Sağ | 66 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.03 | 20.03 | Sağ | 64 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 20.65 | 20.65 | Sol | 18 | altı | sağ kare 1. köşe | 20.65 sn dönüş başladı (okuma 18), 81° / 346 ms, keskin köşe |
| 21.29 | 21.29 | Sol | 71 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.98 | 22.98 | Sol | 9 | altı | sağ alt yuvarlak köşe | 22.98 sn dönüş başladı (okuma 9), 44° / 182 ms |
| 23.58 | 23.58 | Sol | 27 | altı | sağ alt yuvarlak köşe | 23.58 sn dönüş başladı (okuma 27), 21° / 146 ms |
| 24.60 | 24.67 | Sol | 20 | altı | S viraj sonu | 24.67 sn dönüş başladı (okuma 20), 62° / 286 ms |
| 24.65 | 24.65 | Sağ | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.16 | 25.22 | Sol | 54 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 25.42 | 25.52 | Sağ | 42 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 25.42 | 25.52 | Sol | 44 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 25.63 | 25.63 | Sağ | 65 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 25.63 | 25.78 | Sol | 31 | altı | S viraj 2 | Yeni dönüş yok |
| 25.73 | 25.78 | Sağ | 25 | altı | S viraj 2 | 25.78 sn dönüş başladı (okuma 25) |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.5, 8 R90C 3.0, 7 L90C 4.2, 6 GAP 4.7, 5 L90C 5.2, 4 L60S 6.0, 3 R60S 6.8, 2 R90S 7.6, 1 L90S 8.1, 34 L90S 8.9, 33 L45S 9.5, 32 R90S 11.1, 31 L90S 11.7, 30 R90S 12.6, 29 L45S 12.6, 28 L90S 12.6, 27 X 13.0, 26 L90C 13.2, 25 L90C 14.1, 24 L90C 14.8, 23 X 15.2, 22 R90C 15.8, 21 L90C 16.1, 20 L90C 16.8, 19 L90S 17.9, 18 R90S 18.7, 17 X 19.1, 16 L90S 19.8, 15 L90S 20.1, 14 L90S 21.0, 13 X 21.5, 12 L90S 21.9, 11 L90C 23.0

Gorseller:
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu2-seyrek_kart.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu2-seyrek_donusler.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu2-seyrek_genel.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu2-seyrek_yon.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu2-seyrek_olay1.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu2-seyrek_olay2.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu2-seyrek_olay3.png
