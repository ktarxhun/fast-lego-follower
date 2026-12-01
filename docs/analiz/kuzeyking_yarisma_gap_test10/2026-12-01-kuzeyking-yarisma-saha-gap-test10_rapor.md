# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test10

Kaynak: YOGUN bellek kaydi (2808 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 32.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 88, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 2.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +4 derece (duzeltildi).
TUR SURESI: 31.63 sn.
Son durum: DUR. Donus 32 (kose 30, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 0, TERS 1), donuslerde toplam 11.2 sn. Ani teker komut degisimi 132 (4.1/sn).

## Kritik olaylar

### 1. TERS_DONUS  (14.86 - 15.42 sn)
Yer: rota 6494 mm: onceki eleman 31 L90S (138 mm geride), sonraki 30 R90S (178 mm ileride)
- robot SAG dondu (-97 derece, 562 ms); burada beklenen eleman 31 L90S (+91 derece)
- donusu tetikleyen okuma D/C/E/F = 84/82/67/3
- olaydan once cizgi: -55 ms robotun SAGINDA 4 mm, -43 ms robotun SAGINDA 6 mm, -30 ms robotun SAGINDA 8 mm, -17 ms robotun SAGINDA 14 mm, -5 ms robotun SAGINDA 28 mm
- olaydan onceki 3 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -114 ms T        D/C/E/F  73  76  42  69  komut  965/ 914  yon   +231 rota   +227 hata   +4  rota  6425 mm
    -102 ms T        D/C/E/F  71  73  49  68  komut  951/ 928  yon   +230 rota   +227 hata   +3  rota  6431 mm
     -89 ms T        D/C/E/F  71  76  54  67  komut  999/ 880  yon   +230 rota   +227 hata   +3  rota  6438 mm
     -79 ms T        D/C/E/F  74  81  56  73  komut 1000/ 838  yon   +229 rota   +227 hata   +3  rota  6443 mm
     -67 ms T        D/C/E/F  83  83  59  87  komut 1000/ 838  yon   +229 rota   +227 hata   +3  rota  6452 mm
     -55 ms T        D/C/E/F  80  81  59  84  komut 1000/ 854  yon   +229 rota   +227 hata   +3  rota  6458 mm
     -43 ms T        D/C/E/F  82  78  61  81  komut  992/ 887  yon   +229 rota   +227 hata   +3  rota  6465 mm
     -30 ms T        D/C/E/F  84  80  68  82  komut  963/ 916  yon   +229 rota   +227 hata   +2  rota  6474 mm
     -17 ms T        D/C/E/F  90  82  71  82  komut  973/ 906  yon   +229 rota   +227 hata   +2  rota  6483 mm
      -5 ms T        D/C/E/F  88  82  72  53  komut 1000/ 806  yon   +229 rota   +227 hata   +2  rota  6491 mm
      +0 ms SAG_BAS  D/C/E/F  84  82  67   3  komut  880/-1000  yon   +229 rota   +227 hata   +2  rota  6494 mm
     +11 ms SAG      D/C/E/F  80  77  39   0  komut  880/-1000  yon   +229 rota   +227 hata   +2  rota  6501 mm
     +21 ms SAG      D/C/E/F  84  80   2  18  komut  880/-1000  yon   +229 rota   +226 hata   +3  rota  6507 mm
     +31 ms SAG      D/C/E/F  87  87   0  63  komut  880/-1000  yon   +229 rota   +226 hata   +2  rota  6513 mm
     +41 ms SAG      D/C/E/F  85  87  19  74  komut  880/-1000  yon   +229 rota   +227 hata   +2  rota  6517 mm
     +52 ms SAG      D/C/E/F  94  92  71  79  komut  880/   0  yon   +229 rota   +226 hata   +2  rota  6519 mm
     +63 ms SAG      D/C/E/F  91  96  95  77  komut  880/   0  yon   +228 rota   +227 hata   +1  rota  6556 mm
     +74 ms SAG      D/C/E/F  90  96  98  78  komut  880/   0  yon   +227 rota   +227 hata   +1  rota  6583 mm
     +84 ms SAG      D/C/E/F 100 100 100  86  komut  880/   0  yon   +227 rota   +227 hata   -0  rota  6610 mm
     +95 ms SAG      D/C/E/F  95  93  98  77  komut  880/   0  yon   +226 rota   +227 hata   -1  rota  6628 mm
    +106 ms SAG      D/C/E/F  88  91  91  77  komut  880/   0  yon   +225 rota   +227 hata   -2  rota  6655 mm
    +118 ms SAG      D/C/E/F  95  93  92  83  komut  880/   0  yon   +224 rota   +227 hata   -3  rota  6668 mm
    +129 ms SAG      D/C/E/F 100 100  92  85  komut  880/   0  yon   +223 rota   +226 hata   -3  rota  6670 mm
    +139 ms SAG      D/C/E/F  97  94  85  77  komut  880/   0  yon   +222 rota   +226 hata   -4  rota  6674 mm
    +151 ms SAG      D/C/E/F  92  86  86  77  komut  880/   0  yon   +221 rota   +225 hata   -4  rota  6677 mm
    +162 ms SAG      D/C/E/F 100  91  89  85  komut  880/   0  yon   +219 rota   +223 hata   -4  rota  6680 mm
    +174 ms SAG      D/C/E/F  94  83  86  79  komut  880/   0  yon   +218 rota   +221 hata   -3  rota  6684 mm
    +184 ms SAG      D/C/E/F  90  83  82  82  komut  880/   0  yon   +216 rota   +219 hata   -3  rota  6687 mm
    +195 ms SAG      D/C/E/F 100  89  89  90  komut  880/   0  yon   +215 rota   +217 hata   -2  rota  6689 mm
    +206 ms SAG      D/C/E/F  94  87  89  91  komut  880/   0  yon   +212 rota   +213 hata   -0  rota  6693 mm
    +216 ms SAG      D/C/E/F  89  84  89  87  komut  880/   0  yon   +211 rota   +210 hata   +1  rota  6696 mm
    +226 ms SAG      D/C/E/F  91  87  92  90  komut  880/   0  yon   +209 rota   +209 hata   -0  rota  6696 mm
    +236 ms SAG      D/C/E/F  92  87  93  96  komut  880/   0  yon   +207 rota   +209 hata   -3  rota  6696 mm
    +247 ms SAG      D/C/E/F  88  87  91  98  komut  880/   0  yon   +205 rota   +210 hata   -5  rota  6696 mm
    +257 ms SAG      D/C/E/F  90  89  92 100  komut  880/   0  yon   +203 rota   +205 hata   -2  rota  6699 mm
    +269 ms SAG      D/C/E/F  94  90  94 100  komut  880/   0  yon   +200 rota   +199 hata   +2  rota  6703 mm
    +280 ms SAG      D/C/E/F  93  89  98 100  komut  880/   0  yon   +198 rota   +197 hata   +1  rota  6704 mm
    +290 ms SAG      D/C/E/F  89  87  97 100  komut  880/   0  yon   +195 rota   +197 hata   -1  rota  6704 mm
    +300 ms SAG      D/C/E/F  91  87  98 100  komut  880/   0  yon   +193 rota   +197 hata   -4  rota  6704 mm
    +310 ms SAG      D/C/E/F  92  92 100 100  komut  880/   0  yon   +191 rota   +192 hata   -1  rota  6707 mm
    +320 ms SAG      D/C/E/F  94  89 100 100  komut  880/   0  yon   +189 rota   +188 hata   +1  rota  6709 mm
    +330 ms SAG      D/C/E/F  94  90 100 100  komut  880/   0  yon   +186 rota   +183 hata   +4  rota  6712 mm
    +340 ms SAG      D/C/E/F  93  94 100 100  komut  880/   0  yon   +184 rota   +183 hata   +1  rota  6712 mm
    +350 ms SAG      D/C/E/F  94  97 100 100  komut  880/   0  yon   +182 rota   +183 hata   -1  rota  6712 mm
    +362 ms SAG      D/C/E/F  87 100 100 100  komut  880/   0  yon   +179 rota   +181 hata   -2  rota  6713 mm
    +373 ms SAG      D/C/E/F  85 100 100 100  komut  880/   0  yon   +177 rota   +175 hata   +2  rota  6716 mm
    +384 ms SAG      D/C/E/F  86 100 100  98  komut  880/   0  yon   +174 rota   +169 hata   +5  rota  6720 mm
    +394 ms SAG      D/C/E/F  87 100 100  95  komut  880/   0  yon   +171 rota   +168 hata   +3  rota  6720 mm
    +406 ms SAG      D/C/E/F  89  98  94  93  komut  880/   0  yon   +169 rota   +168 hata   +1  rota  6720 mm
    +419 ms SAG      D/C/E/F  99  95  93  92  komut  880/   0  yon   +165 rota   +168 hata   -2  rota  6720 mm
    +429 ms SAG      D/C/E/F 100  92  94  93  komut  880/   0  yon   +163 rota   +168 hata   -5  rota  6720 mm
    +439 ms SAG      D/C/E/F 100  89  96  91  komut  880/   0  yon   +161 rota   +165 hata   -4  rota  6722 mm
    +449 ms SAG      D/C/E/F 100  89  98  89  komut  880/   0  yon   +159 rota   +161 hata   -2  rota  6725 mm
    +460 ms SAG      D/C/E/F 100  87  98  91  komut  880/   0  yon   +156 rota   +156 hata   +1  rota  6728 mm
    +471 ms SAG      D/C/E/F 100  87  98  46  komut  880/   0  yon   +154 rota   +152 hata   +2  rota  6731 mm
    +481 ms SAG      D/C/E/F 100  88  99  10  komut  880/   0  yon   +151 rota   +148 hata   +3  rota  6734 mm
    +492 ms SAG      D/C/E/F 100  88 100   0  komut  880/   0  yon   +149 rota   +145 hata   +4  rota  6738 mm
    +502 ms SAG      D/C/E/F  98  89 100   1  komut  880/   0  yon   +146 rota   +143 hata   +4  rota  6740 mm
    +512 ms SAG      D/C/E/F  99  89 100  29  komut  880/   0  yon   +144 rota   +141 hata   +3  rota  6743 mm
    +524 ms SAG      D/C/E/F  95  86  99  66  komut  880/   0  yon   +141 rota   +139 hata   +2  rota  6756 mm
    +534 ms SAG      D/C/E/F  92  87 100  81  komut  880/   0  yon   +139 rota   +138 hata   +1  rota  6774 mm
    +544 ms SAG      D/C/E/F  92  85  86  84  komut  880/   0  yon   +137 rota   +137 hata   -0  rota  6792 mm
    +552 ms SAG      D/C/E/F  89  85  43  86  komut  880/   0  yon   +135 rota   +137 hata   -2  rota  6806 mm
    +562 ms SAG_BIT  D/C/E/F  85  83   6  86  komut    0/1000  yon   +132 rota   +137 hata   -5  rota  6834 mm
    +573 ms T        D/C/E/F  84  84   1  87  komut    0/1000  yon   +130 rota   +137 hata   -7  rota  6848 mm
    +583 ms T        D/C/E/F  84  86   1  87  komut    0/1000  yon   +128 rota   +136 hata   -8  rota  6851 mm
    +593 ms T        D/C/E/F  83  84  31  87  komut    0/1000  yon   +126 rota   +136 hata  -10  rota  6854 mm
    +604 ms T        D/C/E/F  82  79  67  84  komut    0/1000  yon   +125 rota   +136 hata  -12  rota  6857 mm
```

## Kavsaklar
- eleman 27 X, 17.5 sn: K algisi VAR, donus [('SOL', 0)], yon degisimi -0 -> ZIKZAKLA gecti (1 donus)
- eleman 23 X, 20.3 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 17 X, 25.6 sn: K algisi VAR, donus -, yon degisimi +1 -> duz gecti
- eleman 13 X, 28.6 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  634 |  8.6 /  2.9 |  9.8 | 3 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  621 |  8.7 /  2.8 | 10.1 | 3 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  640 |  8.4 /  2.7 |  7.4 | 3 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  654 |  7.2 /  2.0 |  5.3 | 2 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  643 |  8.9 /  2.6 | 10.0 | 4 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  632 |  8.0 /  2.9 |  8.5 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  534 |  4.8 /  1.5 | 19.4 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  531 |  4.9 /  1.0 |  8.9 | 0 |  55% | 1
30 R90S  -> 29 L45S  |  324 |  511 | 11.7 /  3.2 | 12.2 | 3 |  93% | 0
28 L90S  -> 27 X     |  344 |  620 |  6.7 /  2.1 | 14.4 | 3 | 100% | 0
24 L90C  -> 23 X     |  280 |  616 |  9.9 /  3.5 | 10.9 | 2 | 100% | 0
23 X     -> 22 R90C  |  452 |  622 | 10.0 /  3.3 |  9.4 | 4 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  617 | 13.4 /  4.1 |  9.8 | 4 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  660 |  3.8 /  1.3 |  4.9 | 2 | 100% | 0
17 X     -> 16 L90S  |  292 |  722 |  3.6 /  1.2 | 12.4 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  609 | 10.5 /  3.4 |  6.4 | 2 |  88% | 0
13 X     -> 12 L90S  |  388 |  641 |  7.6 /  2.6 | 11.6 | 3 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  650 |  6.8 /  1.7 |  7.9 | 5 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  609 | 25.6 /  7.2 |  8.0 | 2 |  91% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  2.10 | SOL |  +59 |  280 | 10 L90C (+16) | kose | 19/36/87/80
  3.43 | SAG |  -59 |  331 | 9 R90C (+16) | kose | 85/80/51/18
  3.92 | SAG |  -55 |  299 | 8 R90C (-86) | kose | 88/88/37/24
  4.41 | SAG |  -32 |  241 | 8 R90C (+108) | kose | 88/95/90/19
  5.51 | SOL |  +67 |  327 | 7 L90C (-1) | kose | 5/73/93/91
  7.00 | SOL |  +70 |  345 | 5 L90C (-20) | kose | 27/40/75/76
  7.86 | SOL |  +39 |  196 | 4 L60S (-23) | kose | 22/0/100/100
  8.85 | SAG |  -55 |  369 | 3 R60S (-42) | kose | 88/82/16/3
  9.57 | SAG |  -92 |  551 | 2 R90S (-40) | kose | 82/66/85/25
 10.59 | SOL |  +95 |  471 | 1 L90S (-39) | kose | 5/65/65/80
 12.19 | SOL |  +88 |  458 | 34 L90S (-21) | kose | 12/76/62/75
 12.83 | SOL |  +29 |  173 | 33 L45S (-21) | kose | 33/57/91/88
 13.40 | SAG |  -79 |  436 | 32 R90S (-27) | kose | 92/78/39/14
 14.14 | SOL |  +88 |  452 | 31 L90S (-56) | kose | 31/74/66/78
 14.86 | SAG |  -97 |  562 | 31 L90S (+214) | TERS | 84/82/67/3
 15.80 | SOL |  +31 |  181 | 29 L45S (-15) | kose | 31/80/100/78
 16.58 | SOL |  +85 |  454 | 28 L90S (+8) | kose | 8/59/0/100
 17.56 | SOL |   +0 |    5 | 27 X (-48) | kavsakta | 15/30/93/49
 18.06 | SOL |  +62 |  309 | 26 L90C (+8) | kose | 29/56/97/79
 18.54 | SOL |  +57 |  299 | 26 L90C (+197) | kose | 31/45/100/81
 19.12 | SOL |  +71 |  334 | 24 L90C (-131) | kose | 20/50/93/85
 19.70 | SOL |   +1 |   22 | 24 L90C (+158) | kose | 25/74/84/93
 21.07 | SAG |  -67 |  395 | 22 R90C (-26) | kose | 90/91/75/33
 22.03 | SOL |  +63 |  303 | 21 L90C (+13) | kose | 22/77/97/86
 22.47 | SOL |  +56 |  272 | 20 L90C (-51) | kose | 15/9/88/71
 23.92 | SOL |  +85 |  388 | 19 L90S (-14) | kose | 3/37/91/82
 24.83 | SAG |  -91 |  524 | 18 R90S (-46) | kose | 91/73/81/4
 26.16 | SOL |  +89 |  462 | 16 L90S (+8) | kose | 0/23/25/83
 26.92 | SOL |  +93 |  476 | 15 L90S (-57) | kose | 6/68/80/91
 27.72 | SOL |  +92 |  470 | 14 L90S (-68) | kose | 26/70/71/79
 29.27 | SOL |  +84 |  458 | 12 L90S (-23) | kose | 7/64/0/88
 30.74 | SOL |  +67 |  351 | 11 L90C (+8) | kose | 9/70/84/79

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 2.10 | Sol | 19 | 36 | Keskin | S viraj sonu |
| 2 | 3.43 | Sağ | 18 | 51 | Yay | S viraj 2 |
| 3 | 3.92 | Sağ | 24 | 37 | Keskin | S viraj 1 |
| 4 | 4.41 | Sağ | 19 | 90 | Yay | S viraj 1 |
| 5 | 5.51 | Sol | 5 | 73 | Yay | kesikli bölümün alt köşesi |
| 6 | 7.00 | Sol | 27 | 40 | Keskin | sağ üst yuvarlak köşe |
| 7 | 7.86 | Sol | 22 | 0 | Keskin | çapraz sonu |
| 8 | 8.85 | Sağ | 3 | 16 | Keskin | çapraz başlangıcı |
| 9 | 9.57 | Sağ | 25 | 85 | Yay | iç basamak |
| 10 | 10.59 | Sol | 5 | 65 | Yay | üst kenar sonu köşesi |
| 11 | 12.19 | Sol | 12 | 76 | Yay | sol üst köşe (bitişten önce) |
| 12 | 12.83 | Sol | 33 | 57 | Yay | zikzak çıkışı |
| 13 | 13.40 | Sağ | 14 | 39 | Keskin | zikzak 3. köşe |
| 14 | 14.14 | Sol | 31 | 74 | Yay | zikzak 2. köşe |
| 15 | 14.86 | Sağ | 3 | 67 | Yay | zikzak 2. köşe |
| 16 | 15.80 | Sol | 31 | 80 | Yay | zikzak girişi |
| 17 | 16.58 | Sol | 8 | 59 | Yay | sol kenar köşesi |
| 18 | 17.56 | Sol | 15 | 30 | Keskin | yuvarlak kare kavşağı (2. geçiş) |
| 19 | 18.06 | Sol | 29 | 56 | Yay | yuvarlak kare 3. köşe |
| 20 | 18.54 | Sol | 31 | 45 | Keskin | yuvarlak kare 3. köşe |
| 21 | 19.12 | Sol | 20 | 50 | Yay | yuvarlak kare 1. köşe |
| 22 | 19.70 | Sol | 25 | 74 | Yay | yuvarlak kare 1. köşe |
| 23 | 21.07 | Sağ | 33 | 75 | Yay | yuvarlak kare girişi |
| 24 | 22.03 | Sol | 22 | 77 | Yay | sol alt yuvarlak köşe 2 |
| 25 | 22.47 | Sol | 15 | 9 | Keskin | sol alt yuvarlak köşe |
| 26 | 23.92 | Sol | 3 | 37 | Keskin | alt basamak |
| 27 | 24.83 | Sağ | 4 | 81 | Yay | kare çıkışı |
| 28 | 26.16 | Sol | 0 | 23 | Keskin | sağ kare 3. köşe |
| 29 | 26.92 | Sol | 6 | 68 | Yay | sağ kare 2. köşe |
| 30 | 27.72 | Sol | 26 | 70 | Yay | sağ kare 1. köşe |
| 31 | 29.27 | Sol | 7 | 64 | Yay | sağ kare girişi |
| 32 | 30.74 | Sol | 9 | 70 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.08 | 0.13 | Sağ | 62 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.08 | 0.13 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.99 | 1.04 | Sağ | 70 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.14 | 1.19 | Sağ | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.14 | 1.19 | Sol | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.29 | 1.29 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.61 | 1.62 | Sol | 67 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.61 | 1.66 | Sağ | 68 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.69 | 1.70 | Sağ | 72 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.09 | 2.10 | Sol | 19 | altı | S viraj sonu | 2.10 sn dönüş başladı (okuma 19), 59° / 280 ms |
| 2.14 | 2.15 | Sol | 16 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.29 | 2.30 | Sol | 38 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.33 | 2.35 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.36 | 2.36 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.39 | 2.40 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.53 | 2.53 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.61 | 2.65 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.10 | 3.10 | Sağ | 74 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.11 | 3.11 | Sol | 74 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.42 | 3.43 | Sağ | 18 | altı | S viraj 2 | 3.43 sn dönüş başladı (okuma 18), 59° / 331 ms |
| 3.47 | 3.48 | Sağ | 31 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.65 | 3.69 | Sağ | 8 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.72 | 3.73 | Sağ | 27 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.91 | 3.92 | Sağ | 24 | altı | S viraj 1 | 3.92 sn dönüş başladı (okuma 24), 55° / 299 ms |
| 3.97 | 3.99 | Sağ | 16 | altı | S viraj 1 | Yeni dönüş yok |
| 4.10 | 4.13 | Sağ | 11 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.19 | 4.22 | Sağ | 10 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.34 | 4.41 | Sağ | 19 | altı | S viraj 1 | 4.41 sn dönüş başladı (okuma 19), 32° / 241 ms |
| 4.47 | 4.54 | Sağ | 15 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.59 | 4.59 | Sağ | 56 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.80 | 4.83 | Sol | 69 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 4.81 | 4.82 | Sağ | 66 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 4.98 | 4.98 | Sağ | 74 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 5.42 | 5.42 | Sağ | 73 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.50 | 5.50 | Sol | 65 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.55 | 5.56 | Sol | 30 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.68 | 5.69 | Sağ | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.73 | 5.76 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.79 | 5.80 | Sol | 35 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.80 | 5.82 | Sağ | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.91 | 5.92 | Sağ | 72 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.95 | 6.01 | Sağ | 71 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.11 | 6.22 | Sağ | 67 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.25 | 6.27 | Sağ | 69 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.29 | 6.46 | Sağ | 60 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 6.39 | 6.39 | Sol | 74 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 6.41 | 6.46 | Sol | 69 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 6.54 | 6.54 | Sağ | 74 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 6.57 | 6.58 | Sağ | 72 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 6.83 | 6.84 | Sağ | 68 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.99 | 7.00 | Sol | 27 | altı | sağ üst yuvarlak köşe | 7.00 sn dönüş başladı (okuma 27), 70° / 345 ms |
| 7.05 | 7.05 | Sol | 22 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.25 | 7.27 | Sol | 8 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.30 | 7.31 | Sol | 14 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.50 | 7.50 | Sağ | 71 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 7.86 | 7.86 | Sol | 22 | altı | çapraz sonu | 7.86 sn dönüş başladı (okuma 22), 39° / 196 ms, keskin köşe |
| 8.01 | 8.01 | Sol | 23 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.03 | 8.06 | Sağ | 72 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.08 | 8.10 | Sağ | 70 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.14 | 8.14 | Sol | 67 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.16 | 8.21 | Sol | 66 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.20 | 8.21 | Sağ | 70 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.24 | 8.24 | Sağ | 73 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.30 | 8.30 | Sağ | 73 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 8.35 | 8.36 | Sağ | 73 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 8.73 | 8.73 | Sol | 74 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 8.77 | 8.78 | Sol | 74 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 8.78 | 8.85 | Sağ | 44 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 8.87 | 8.88 | Sağ | 18 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.98 | 8.98 | Sağ | 74 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.00 | 9.01 | Sağ | 73 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.05 | 9.05 | Sağ | 74 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.08 | 9.08 | Sağ | 73 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.13 | 9.13 | Sağ | 25 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.17 | 9.18 | Sağ | 31 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.31 | 9.31 | Sağ | 69 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 9.32 | 9.32 | Sol | 74 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 9.37 | 9.38 | Sağ | 71 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 9.37 | 9.38 | Sol | 65 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 9.54 | 9.54 | Sol | 72 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.54 | 9.57 | Sağ | 25 | altı | iç basamak | 9.57 sn dönüş başladı (okuma 25), 92° / 551 ms, keskin köşe |
| 9.59 | 9.59 | Sol | 72 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.61 | 9.64 | Sağ | 49 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.64 | 9.65 | Sol | 73 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.68 | 9.68 | Sağ | 73 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 10.04 | 10.05 | Sağ | 12 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 10.08 | 10.10 | Sağ | 59 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 10.26 | 10.26 | Sağ | 72 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 10.58 | 10.58 | Sol | 52 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.61 | 10.62 | Sol | 14 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.98 | 10.98 | Sol | 31 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.01 | 11.02 | Sol | 24 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.07 | 11.09 | Sağ | 72 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.12 | 11.12 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.19 | 11.19 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.22 | 11.22 | Sol | 74 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.22 | 11.24 | Sağ | 71 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.31 | 11.31 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.35 | 11.56 | Sağ | 68 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.60 | 11.60 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.65 | 11.69 | Sağ | 65 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.67 | 11.68 | Sol | 72 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.80 | 11.80 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.80 | 11.81 | Sol | 74 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.83 | 11.83 | Sol | 73 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.93 | 11.95 | Sağ | 72 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.97 | 11.97 | Sağ | 73 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.06 | 12.06 | Sağ | 73 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.17 | 12.17 | Sağ | 74 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.18 | 12.19 | Sol | 12 | altı | sol üst köşe (bitişten önce) | 12.19 sn dönüş başladı (okuma 12), 88° / 458 ms, keskin köşe |
| 12.20 | 12.20 | Sağ | 72 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.22 | 12.23 | Sol | 43 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.56 | 12.57 | Sol | 29 | altı | zikzak çıkışı | Yeni dönüş yok |
| 12.60 | 12.61 | Sol | 18 | altı | zikzak çıkışı | Yeni dönüş yok |
| 12.77 | 12.78 | Sağ | 72 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 12.82 | 12.84 | Sol | 8 | altı | zikzak çıkışı | 12.83 sn dönüş başladı (okuma 33), 29° / 173 ms, keskin köşe |
| 12.95 | 12.96 | Sol | 23 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 13.08 | 13.08 | Sol | 73 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 13.12 | 13.12 | Sol | 70 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 13.21 | 13.21 | Sol | 74 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 13.39 | 13.40 | Sağ | 14 | altı | zikzak 3. köşe | 13.40 sn dönüş başladı (okuma 14), 79° / 436 ms, keskin köşe |
| 13.43 | 13.44 | Sağ | 25 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 13.72 | 13.74 | Sağ | 16 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.79 | 13.79 | Sağ | 46 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.12 | 14.13 | Sağ | 73 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.14 | 14.14 | Sol | 31 | altı | zikzak 2. köşe | 14.14 sn dönüş başladı (okuma 31), 88° / 452 ms, keskin köşe |
| 14.17 | 14.17 | Sol | 61 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.51 | 14.52 | Sol | 17 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.54 | 14.56 | Sol | 27 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.74 | 14.78 | Sağ | 67 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 14.74 | 14.78 | Sol | 71 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 14.85 | 14.85 | Sağ | 53 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 14.88 | 14.90 | Sağ | 18 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 15.33 | 15.34 | Sağ | 10 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 15.37 | 15.38 | Sağ | 29 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 15.53 | 15.58 | Sağ | 71 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.79 | 15.81 | Sol | 13 | altı | zikzak girişi | 15.80 sn dönüş başladı (okuma 31), 31° / 181 ms, keskin köşe |
| 15.81 | 15.83 | Sağ | 72 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 15.91 | 15.94 | Sol | 20 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 16.21 | 16.21 | Sağ | 74 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 16.57 | 16.58 | Sol | 8 | altı | sol kenar köşesi | 16.58 sn dönüş başladı (okuma 8), 85° / 454 ms, keskin köşe |
| 16.60 | 16.60 | Sol | 20 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 16.94 | 16.95 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.99 | 16.99 | Sol | 34 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.09 | 17.10 | Sağ | 72 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.12 | 17.14 | Sağ | 73 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.16 | 17.16 | Sağ | 74 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.45 | 17.51 | Sağ | 71 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.48 | 17.51 | Sol | 68 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.53 | 17.53 | Sağ | 72 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.56 | 17.57 | Sol | 15 | altı | yuvarlak kare kavşağı (2. geçiş) | 17.56 sn dönüş başladı (okuma 15), 0° / 5 ms |
| 17.56 | 17.57 | Sağ | 49 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.95 | 17.97 | Sağ | 71 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 18.05 | 18.06 | Sol | 29 | altı | yuvarlak kare 3. köşe | 18.06 sn dönüş başladı (okuma 29), 62° / 309 ms |
| 18.10 | 18.13 | Sol | 17 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.25 | 18.28 | Sol | 20 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.31 | 18.32 | Sol | 8 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.54 | 18.54 | Sol | 31 | altı | yuvarlak kare 3. köşe | 18.54 sn dönüş başladı (okuma 31), 57° / 299 ms |
| 18.61 | 18.72 | Sol | 11 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.82 | 18.83 | Sol | 35 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 19.10 | 19.12 | Sol | 20 | altı | yuvarlak kare 1. köşe | 19.12 sn dönüş başladı (okuma 20), 71° / 334 ms |
| 19.18 | 19.20 | Sol | 25 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 19.37 | 19.38 | Sol | 50 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 19.43 | 19.44 | Sol | 35 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.54 | 19.57 | Sol | 73 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.59 | 19.59 | Sol | 74 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.70 | 19.70 | Sol | 25 | altı | yuvarlak kare 1. köşe | 19.70 sn dönüş başladı (okuma 25), 1° / 22 ms |
| 19.72 | 19.72 | Sağ | 12 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.73 | 19.73 | Sol | 29 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Kavşak |
| 19.75 | 19.76 | Sağ | 11 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 20.26 | 20.26 | Sağ | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 20.28 | 20.28 | Sağ | 71 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 20.65 | 20.65 | Sağ | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 21.07 | 21.08 | Sağ | 11 | altı | yuvarlak kare girişi | 21.07 sn dönüş başladı (okuma 33), 67° / 395 ms |
| 21.13 | 21.14 | Sağ | 35 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.36 | 21.39 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.43 | 21.44 | Sağ | 25 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.60 | 21.60 | Sağ | 69 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.60 | 21.60 | Sol | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 22.03 | 22.03 | Sol | 22 | altı | sol alt yuvarlak köşe 2 | 22.03 sn dönüş başladı (okuma 22), 63° / 303 ms |
| 22.08 | 22.09 | Sol | 31 | altı | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.18 | 22.26 | Sol | 13 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.31 | 22.32 | Sol | 21 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.43 | 22.43 | Sağ | 74 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.46 | 22.47 | Sol | 15 | altı | sol alt yuvarlak köşe | 22.47 sn dönüş başladı (okuma 15), 56° / 272 ms |
| 22.46 | 22.49 | Sağ | 71 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.54 | 22.66 | Sol | 8 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.73 | 22.73 | Sol | 55 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 23.29 | 23.48 | Sağ | 70 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 23.91 | 23.91 | Sol | 46 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 23.94 | 23.95 | Sol | 9 | altı | alt basamak | Yeni dönüş yok |
| 24.25 | 24.27 | Sol | 11 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 24.29 | 24.35 | Sol | 69 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 24.31 | 24.32 | Sağ | 70 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 24.39 | 24.39 | Sol | 73 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 24.42 | 24.44 | Sol | 74 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 24.47 | 24.48 | Sağ | 72 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 24.47 | 24.48 | Sol | 74 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 24.79 | 24.82 | Sağ | 72 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 24.85 | 24.85 | Sol | 74 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 24.85 | 24.86 | Sağ | 18 | altı | kare çıkışı | Yeni dönüş yok |
| 25.24 | 25.27 | Sağ | 8 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 25.29 | 25.29 | Sağ | 33 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 25.60 | 25.60 | Sağ | 33 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 25.60 | 25.60 | Sol | 24 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 25.63 | 25.63 | Sağ | 29 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 25.63 | 25.63 | Sol | 42 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 26.16 | 26.16 | Sol | 37 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 26.18 | 26.18 | Sağ | 74 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 26.18 | 26.18 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 26.39 | 26.39 | Sol | 74 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 26.54 | 26.54 | Sol | 45 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 26.57 | 26.59 | Sol | 13 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 26.92 | 26.92 | Sol | 59 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 26.94 | 26.95 | Sol | 15 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 27.11 | 27.11 | Sağ | 74 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.13 | 27.38 | Sağ | 57 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.23 | 27.23 | Sol | 72 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.25 | 27.27 | Sol | 69 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.31 | 27.32 | Sol | 26 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.36 | 27.37 | Sol | 21 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.55 | 27.59 | Sağ | 61 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 27.56 | 27.63 | Sol | 62 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 27.62 | 27.63 | Sağ | 72 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 27.67 | 27.68 | Sol | 72 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 27.71 | 27.72 | Sol | 26 | altı | sağ kare 1. köşe | 27.72 sn dönüş başladı (okuma 26), 92° / 470 ms, keskin köşe |
| 27.75 | 27.75 | Sol | 48 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 28.11 | 28.11 | Sol | 39 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 28.14 | 28.15 | Sol | 17 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 28.36 | 28.36 | Sağ | 74 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 28.49 | 28.49 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 28.49 | 28.49 | Sağ | 17 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 28.52 | 28.52 | Sol | 14 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 28.83 | 28.84 | Sağ | 70 | üstü veya eşit | sağ kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 28.88 | 28.88 | Sağ | 73 | üstü veya eşit | sağ kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 29.29 | 29.30 | Sol | 12 | altı | sağ kare girişi | Yeni dönüş yok |
| 29.53 | 29.53 | Sağ | 73 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 29.56 | 29.61 | Sağ | 69 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 29.65 | 29.66 | Sol | 14 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 29.68 | 29.68 | Sol | 30 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 29.80 | 29.81 | Sağ | 74 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 30.23 | 30.27 | Sağ | 72 | üstü veya eşit | sağ kare girişi ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 30.72 | 30.74 | Sol | 9 | altı | sağ alt yuvarlak köşe | 30.74 sn dönüş başladı (okuma 9), 67° / 351 ms |
| 30.76 | 30.82 | Sağ | 46 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 30.78 | 30.81 | Sol | 14 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 30.85 | 30.85 | Sağ | 67 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 30.87 | 30.88 | Sağ | 67 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 30.94 | 30.95 | Sağ | 23 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 30.97 | 30.99 | Sol | 21 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 31.05 | 31.06 | Sol | 18 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 31.06 | 31.08 | Sağ | 15 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 31.33 | 31.40 | Sağ | 72 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 31.39 | 31.40 | Sol | 73 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 31.97 | 31.99 | Sağ | 16 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |
| 31.97 | 31.99 | Sol | 19 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 2.0, 9 R90C 3.4, 8 R90C 4.1, 7 L90C 5.5, 6 GAP 6.4, 5 L90C 7.0, 4 L60S 7.9, 3 R60S 9.0, 2 R90S 9.7, 1 L90S 10.7, 34 L90S 12.3, 33 L45S 12.9, 32 R90S 13.5, 31 L90S 14.2, 30 R90S 15.0, 29 L45S 15.8, 28 L90S 16.5, 27 X 17.6, 26 L90C 18.0, 25 L90C 18.7, 24 L90C 19.2, 23 X 20.4, 22 R90C 21.1, 21 L90C 22.0, 20 L90C 22.5, 19 L90S 23.9, 18 R90S 24.9, 17 X 25.7, 16 L90S 26.1, 15 L90S 27.0, 14 L90S 27.8, 13 X 28.7, 12 L90S 29.3, 11 L90C 30.6

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test10/2026-12-01-kuzeyking-yarisma-saha-gap-test10_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test10/2026-12-01-kuzeyking-yarisma-saha-gap-test10_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test10/2026-12-01-kuzeyking-yarisma-saha-gap-test10_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test10/2026-12-01-kuzeyking-yarisma-saha-gap-test10_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test10/2026-12-01-kuzeyking-yarisma-saha-gap-test10_olay1.png
