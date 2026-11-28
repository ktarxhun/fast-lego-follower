# Kosu analizi: 2026-11-27-kuzeyking-r3-kosu1

Kaynak: YOGUN bellek kaydi (1762 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 19.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 4.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 8347 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 23 (kose 18, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 3), donuslerde toplam 7.8 sn. Ani teker komut degisimi 83 (4.4/sn).

## Kritik olaylar

### 1. TERS_DONUS  (2.00 - 2.20 sn)
Yer: rota 1152 mm: onceki eleman 10 L90C (24 mm geride), sonraki 9 R90C (408 mm ileride)
- robot SAG dondu (-30 derece, 197 ms); burada beklenen eleman 10 L90C (+88 derece)
- donusu tetikleyen okuma D/C/E/F = 88/78/82/23
- olaydan once cizgi: -53 ms robotun SOLUNDA 13 mm, -42 ms robotun SOLUNDA 0 mm, -31 ms robotun SAGINDA 20 mm, -20 ms robotun SAGINDA 29 mm, -9 ms robotun SAGINDA 35 mm
```
    -108 ms T        D/C/E/F  93  78   3  93  komut 1000/ 419  yon   +110 rota    +89 hata  +22  rota  1152 mm
     -97 ms T        D/C/E/F  91  67  33  93  komut 1000/ 812  yon   +111 rota    +89 hata  +22  rota  1152 mm
     -85 ms T        D/C/E/F  88  54  79  95  komut  776/1000  yon   +111 rota    +89 hata  +23  rota  1152 mm
     -74 ms T        D/C/E/F  89  49  82  91  komut  790/1000  yon   +112 rota    +89 hata  +23  rota  1152 mm
     -63 ms T        D/C/E/F  86  48  80  86  komut  818/1000  yon   +111 rota    +89 hata  +23  rota  1152 mm
     -53 ms T        D/C/E/F  87  54  82  93  komut  851/1000  yon   +111 rota    +89 hata  +22  rota  1152 mm
     -42 ms T        D/C/E/F  87  68  82  83  komut  947/1000  yon   +111 rota    +89 hata  +22  rota  1152 mm
     -31 ms T        D/C/E/F  89  73  81  72  komut 1000/ 955  yon   +111 rota    +89 hata  +22  rota  1152 mm
     -20 ms T        D/C/E/F  87  76  82  57  komut 1000/ 919  yon   +111 rota    +89 hata  +23  rota  1152 mm
      -9 ms T        D/C/E/F  86  77  82  40  komut 1000/ 860  yon   +111 rota    +89 hata  +23  rota  1152 mm
      +0 ms SAG_BAS  D/C/E/F  88  78  82  23  komut 1000/-1000  yon   +111 rota    +89 hata  +23  rota  1152 mm
     +11 ms SAG      D/C/E/F  86  77  81   7  komut 1000/-1000  yon   +111 rota    +89 hata  +22  rota  1152 mm
     +21 ms SAG      D/C/E/F  85  80  81   0  komut 1000/-1000  yon   +111 rota    +89 hata  +22  rota  1152 mm
     +31 ms SAG      D/C/E/F  84  79  73   0  komut 1000/-1000  yon   +111 rota    +89 hata  +22  rota  1152 mm
     +43 ms SAG      D/C/E/F  84  80  68   0  komut 1000/   0  yon   +110 rota    +89 hata  +21  rota  1152 mm
     +53 ms SAG      D/C/E/F  90  83  61   0  komut 1000/   0  yon   +110 rota    +89 hata  +21  rota  1152 mm
     +63 ms SAG      D/C/E/F  89  85  59   4  komut 1000/   0  yon   +109 rota    +89 hata  +20  rota  1152 mm
     +73 ms SAG      D/C/E/F  94  89  62   6  komut 1000/   0  yon   +107 rota    +89 hata  +19  rota  1152 mm
     +83 ms SAG      D/C/E/F  97  94  67   0  komut 1000/   0  yon   +106 rota    +89 hata  +17  rota  1155 mm
     +93 ms SAG      D/C/E/F  91  92  69   0  komut 1000/   0  yon   +104 rota    +89 hata  +16  rota  1159 mm
    +103 ms SAG      D/C/E/F  93  91  81   0  komut 1000/   0  yon   +103 rota    +89 hata  +14  rota  1163 mm
    +113 ms SAG      D/C/E/F  92  93  91  12  komut 1000/   0  yon   +101 rota    +89 hata  +12  rota  1166 mm
    +124 ms SAG      D/C/E/F  92  92  93  32  komut 1000/   0  yon    +99 rota    +89 hata  +10  rota  1170 mm
    +134 ms SAG      D/C/E/F  90  92  93  57  komut 1000/   0  yon    +96 rota    +89 hata   +8  rota  1175 mm
    +144 ms SAG      D/C/E/F  92  93  95  83  komut 1000/   0  yon    +94 rota    +89 hata   +5  rota  1179 mm
    +154 ms SAG      D/C/E/F  92  93  93  86  komut 1000/   0  yon    +92 rota    +89 hata   +3  rota  1183 mm
    +164 ms SAG      D/C/E/F  94  83  92  85  komut 1000/   0  yon    +89 rota    +88 hata   +1  rota  1187 mm
    +175 ms SAG      D/C/E/F  93  62  79  90  komut 1000/   0  yon    +87 rota    +89 hata   -3  rota  1194 mm
    +185 ms SAG      D/C/E/F  96  69  41  87  komut 1000/   0  yon    +84 rota    +89 hata   -5  rota  1197 mm
    +186 ms SAG      D/C/E/F  96  69  41  87  komut 1000/   0  yon    +84 rota    +89 hata   -5  rota  1197 mm
    +197 ms SAG_BIT  D/C/E/F  94  91   5  86  komut  150/1000  yon    +81 rota    +89 hata   -8  rota  1201 mm
    +207 ms T        D/C/E/F  95  92   0  87  komut  150/1000  yon    +78 rota    +89 hata  -10  rota  1205 mm
    +218 ms T        D/C/E/F  92  90  27  91  komut  150/1000  yon    +76 rota    +88 hata  -13  rota  1209 mm
    +229 ms T        D/C/E/F  92  90  71  87  komut  150/1000  yon    +73 rota    +88 hata  -15  rota  1214 mm
    +239 ms T        D/C/E/F  89  72  86  87  komut  150/1000  yon    +72 rota    +89 hata  -17  rota  1219 mm
```

### 2. TERS_DONUS  (8.66 - 9.08 sn)
Yer: rota 4478 mm: onceki eleman 2 R90S (98 mm geride), sonraki 1 L90S (218 mm ileride)
- robot SOL dondu (+78 derece, 415 ms); burada beklenen eleman 2 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 27/78/85/91
- olaydan once cizgi: -52 ms robotun SOLUNDA 13 mm, -41 ms robotun SOLUNDA 16 mm, -30 ms robotun SOLUNDA 40 mm, -19 ms robotun SOLUNDA 33 mm, -8 ms robotun SOLUNDA 39 mm
- olaydan onceki 5 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -108 ms T        D/C/E/F  92  26  90  90  komut  150/1000  yon    -24 rota     -1 hata  -23  rota  4422 mm
     -96 ms T        D/C/E/F  95   0  88  89  komut  260/1000  yon    -26 rota     -2 hata  -24  rota  4426 mm
     -85 ms T        D/C/E/F  94  40  88  90  komut  570/1000  yon    -27 rota     -2 hata  -26  rota  4432 mm
     -74 ms T        D/C/E/F  87  66  88  90  komut  885/ 994  yon    -28 rota     -2 hata  -26  rota  4435 mm
     -63 ms T        D/C/E/F  93  78  86  85  komut 1000/ 944  yon    -28 rota     -2 hata  -26  rota  4442 mm
     -52 ms T        D/C/E/F  88  76  86  91  komut 1000/ 943  yon    -28 rota     -3 hata  -25  rota  4447 mm
     -41 ms T        D/C/E/F  79  80  83  86  komut 1000/ 908  yon    -27 rota     -3 hata  -25  rota  4451 mm
     -30 ms T        D/C/E/F  57  80  84  90  komut  968/ 991  yon    -27 rota     -3 hata  -24  rota  4459 mm
     -19 ms T        D/C/E/F  53  78  81  86  komut  941/1000  yon    -26 rota     -2 hata  -24  rota  4465 mm
      -8 ms T        D/C/E/F  38  77  82  87  komut  920/1000  yon    -26 rota     -2 hata  -24  rota  4474 mm
      +0 ms SOL_BAS  D/C/E/F  27  78  85  91  komut -1000/1000  yon    -26 rota     -2 hata  -24  rota  4478 mm
     +11 ms SOL      D/C/E/F  13  80  83  90  komut -1000/1000  yon    -25 rota     -1 hata  -24  rota  4485 mm
     +21 ms SOL      D/C/E/F   2  79  84  87  komut -1000/1000  yon    -25 rota     -1 hata  -24  rota  4491 mm
     +31 ms SOL      D/C/E/F   0  81  83  89  komut -1000/1000  yon    -25 rota     -0 hata  -24  rota  4498 mm
     +41 ms SOL      D/C/E/F   0  80  82  90  komut -1000/1000  yon    -24 rota     -0 hata  -24  rota  4503 mm
     +51 ms SOL      D/C/E/F   0  80  86  94  komut    0/1000  yon    -23 rota     -0 hata  -23  rota  4506 mm
     +63 ms SOL      D/C/E/F   0  84  84  91  komut    0/1000  yon    -22 rota     +0 hata  -22  rota  4508 mm
     +74 ms SOL      D/C/E/F   0  87  86  91  komut    0/1000  yon    -21 rota     -0 hata  -20  rota  4513 mm
     +84 ms SOL      D/C/E/F   0  89  89  93  komut    0/1000  yon    -20 rota     -1 hata  -19  rota  4518 mm
     +94 ms SOL      D/C/E/F   0  88  85  92  komut    0/1000  yon    -18 rota     -0 hata  -18  rota  4520 mm
    +104 ms SOL      D/C/E/F   1  90  90  93  komut    0/1000  yon    -17 rota     -1 hata  -16  rota  4525 mm
    +114 ms SOL      D/C/E/F   9  92  89  91  komut    0/1000  yon    -15 rota     -0 hata  -15  rota  4529 mm
    +124 ms SOL      D/C/E/F  22  90  88  92  komut    0/1000  yon    -13 rota     -0 hata  -13  rota  4533 mm
    +135 ms SOL      D/C/E/F  47  94  91  92  komut    0/1000  yon    -11 rota     -0 hata  -11  rota  4539 mm
    +146 ms SOL      D/C/E/F  57  93  92  92  komut    0/1000  yon     -9 rota     -0 hata   -9  rota  4544 mm
    +157 ms SOL      D/C/E/F  43  91  91  87  komut    0/1000  yon     -7 rota     +0 hata   -7  rota  4548 mm
    +167 ms SOL      D/C/E/F  31  95  95  92  komut    0/1000  yon     -5 rota     -0 hata   -4  rota  4561 mm
    +177 ms SOL      D/C/E/F   8  93  94  93  komut    0/1000  yon     -3 rota     +0 hata   -3  rota  4588 mm
    +187 ms SOL      D/C/E/F   0  82  94  86  komut    0/1000  yon     -1 rota     -0 hata   -0  rota  4633 mm
    +206 ms SOL      D/C/E/F   0  59  97  95  komut    0/1000  yon     +0 rota     -0 hata   +1  rota  4651 mm
    +218 ms SOL      D/C/E/F  10   5  94  86  komut    0/1000  yon     +6 rota     +3 hata   +3  rota  4701 mm
    +228 ms SOL      D/C/E/F  20   2  97  93  komut    0/1000  yon     +9 rota     +5 hata   +4  rota  4705 mm
    +238 ms SOL      D/C/E/F  27  24  93  89  komut    0/1000  yon    +11 rota     +9 hata   +2  rota  4710 mm
    +249 ms SOL      D/C/E/F  26  37  93  90  komut    0/1000  yon    +13 rota    +13 hata   +0  rota  4714 mm
    +260 ms SOL      D/C/E/F  33  56  88  84  komut    0/1000  yon    +16 rota    +19 hata   -3  rota  4719 mm
    +270 ms SOL      D/C/E/F  30  66  91  85  komut    0/1000  yon    +18 rota    +20 hata   -2  rota  4720 mm
    +280 ms SOL      D/C/E/F  29  74  92  89  komut    0/1000  yon    +20 rota    +20 hata   -0  rota  4720 mm
    +290 ms SOL      D/C/E/F  28  83  92  82  komut    0/1000  yon    +23 rota    +21 hata   +2  rota  4720 mm
    +300 ms SOL      D/C/E/F  22  84  95  91  komut    0/1000  yon    +25 rota    +20 hata   +4  rota  4720 mm
    +310 ms SOL      D/C/E/F  18  85  94  86  komut    0/1000  yon    +27 rota    +26 hata   +1  rota  4723 mm
    +321 ms SOL      D/C/E/F   9  85  93  86  komut    0/1000  yon    +30 rota    +34 hata   -4  rota  4728 mm
    +331 ms SOL      D/C/E/F   0  83  96  89  komut    0/1000  yon    +32 rota    +35 hata   -3  rota  4728 mm
    +341 ms SOL      D/C/E/F   0  85  94  85  komut    0/1000  yon    +34 rota    +34 hata   +1  rota  4728 mm
    +351 ms SOL      D/C/E/F   0  81  93  92  komut    0/1000  yon    +37 rota    +34 hata   +3  rota  4728 mm
    +361 ms SOL      D/C/E/F   0  80  91  84  komut    0/1000  yon    +39 rota    +34 hata   +5  rota  4728 mm
    +371 ms SOL      D/C/E/F  10  80  91  89  komut    0/1000  yon    +41 rota    +43 hata   -2  rota  4733 mm
    +381 ms SOL      D/C/E/F  21  76  90  91  komut    0/1000  yon    +44 rota    +48 hata   -5  rota  4736 mm
    +391 ms SOL      D/C/E/F  51  72  88  84  komut    0/1000  yon    +46 rota    +48 hata   -3  rota  4736 mm
    +401 ms SOL      D/C/E/F  68  62  88  89  komut    0/1000  yon    +48 rota    +48 hata   -0  rota  4736 mm
    +405 ms SOL      D/C/E/F  68  49  88  85  komut    0/1000  yon    +49 rota    +48 hata   +1  rota  4736 mm
    +415 ms SOL_BIT  D/C/E/F  93  32  85  85  komut 1000/ 150  yon    +52 rota    +49 hata   +3  rota  4736 mm
    +425 ms T        D/C/E/F  89  18  84  89  komut 1000/ 150  yon    +54 rota    +52 hata   +2  rota  4738 mm
    +435 ms T        D/C/E/F  97   6  82  85  komut 1000/ 150  yon    +56 rota    +58 hata   -1  rota  4741 mm
    +447 ms T        D/C/E/F  96   0  83  90  komut 1000/ 150  yon    +59 rota    +63 hata   -4  rota  4744 mm
    +458 ms T        D/C/E/F  96   0  83  87  komut 1000/ 150  yon    +60 rota    +63 hata   -3  rota  4744 mm
```

### 3. TERS_DONUS + FAZLA_YOL  (14.94 - 18.40 sn)
Yer: rota 7543 mm: onceki eleman 28 L90S (103 mm geride), sonraki 27 X (241 mm ileride)
- robot SAG dondu (-30 derece, 201 ms); burada beklenen eleman 28 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 95/80/82/27
- olaydan once cizgi: -53 ms robotun SOLUNDA 3 mm, -42 ms robotun SAGINDA 3 mm, -31 ms robotun SAGINDA 14 mm, -21 ms robotun SAGINDA 32 mm, -9 ms robotun SAGINDA 40 mm
- olaydan onceki 9 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -105 ms T        D/C/E/F  96  81  61  90  komut 1000/ 897  yon   +290 rota   +272 hata  +18  rota  7485 mm
     -94 ms T        D/C/E/F  97  82  77  85  komut  912/1000  yon   +290 rota   +272 hata  +18  rota  7490 mm
     -83 ms T        D/C/E/F  93  79  84  91  komut  962/ 997  yon   +290 rota   +272 hata  +18  rota  7496 mm
     -73 ms T        D/C/E/F  92  79  83  92  komut  929/1000  yon   +290 rota   +272 hata  +18  rota  7496 mm
     -63 ms T        D/C/E/F  91  79  82  87  komut  917/1000  yon   +289 rota   +272 hata  +17  rota  7500 mm
     -53 ms T        D/C/E/F  94  79  82  91  komut  937/1000  yon   +289 rota   +272 hata  +17  rota  7506 mm
     -42 ms T        D/C/E/F  95  81  81  88  komut  971/ 988  yon   +288 rota   +272 hata  +17  rota  7513 mm
     -31 ms T        D/C/E/F  93  79  83  82  komut  999/ 960  yon   +288 rota   +272 hata  +17  rota  7520 mm
     -21 ms T        D/C/E/F  97  80  82  66  komut 1000/ 884  yon   +289 rota   +272 hata  +17  rota  7528 mm
      -9 ms T        D/C/E/F  92  80  83  49  komut 1000/ 860  yon   +289 rota   +272 hata  +17  rota  7537 mm
      +0 ms SAG_BAS  D/C/E/F  95  80  82  27  komut 1000/-1000  yon   +289 rota   +272 hata  +17  rota  7543 mm
     +10 ms SAG      D/C/E/F  92  81  82  10  komut 1000/-1000  yon   +289 rota   +272 hata  +17  rota  7551 mm
     +20 ms SAG      D/C/E/F  89  79  80   0  komut 1000/-1000  yon   +289 rota   +272 hata  +17  rota  7557 mm
     +30 ms SAG      D/C/E/F  91  82  67   1  komut 1000/-1000  yon   +289 rota   +272 hata  +17  rota  7564 mm
     +40 ms SAG      D/C/E/F  91  82  61   0  komut 1000/-1000  yon   +288 rota   +272 hata  +16  rota  7569 mm
     +50 ms SAG      D/C/E/F  94  87  59   0  komut 1000/   0  yon   +288 rota   +272 hata  +16  rota  7573 mm
     +60 ms SAG      D/C/E/F  96  86  65   0  komut 1000/   0  yon   +287 rota   +272 hata  +15  rota  7575 mm
     +71 ms SAG      D/C/E/F  92  86  72   0  komut 1000/   0  yon   +286 rota   +272 hata  +13  rota  7580 mm
     +84 ms SAG      D/C/E/F  89  73   5   0  komut 1000/   0  yon   +284 rota   +271 hata  +13  rota  7582 mm
     +95 ms SAG      D/C/E/F  24  20   0   1  komut 1000/   0  yon   +282 rota   +272 hata  +10  rota  7590 mm
    +105 ms SAG      D/C/E/F   0   0  26   2  komut 1000/   0  yon   +280 rota   +272 hata   +8  rota  7595 mm
    +115 ms SAG      D/C/E/F  31  21  67  13  komut 1000/   0  yon   +279 rota   +271 hata   +7  rota  7597 mm
    +125 ms SAG      D/C/E/F  83  69  87  36  komut 1000/   0  yon   +276 rota   +272 hata   +5  rota  7602 mm
    +135 ms SAG      D/C/E/F  93  91  90  67  komut 1000/   0  yon   +274 rota   +272 hata   +3  rota  7607 mm
    +145 ms SAG      D/C/E/F  97  97  92  91  komut 1000/   0  yon   +272 rota   +272 hata   +0  rota  7611 mm
    +156 ms SAG      D/C/E/F  89  93  91  88  komut 1000/   0  yon   +270 rota   +271 hata   -1  rota  7614 mm
    +166 ms SAG      D/C/E/F  89  92  90  89  komut 1000/   0  yon   +267 rota   +272 hata   -5  rota  7620 mm
    +176 ms SAG      D/C/E/F  94  93  93  92  komut 1000/   0  yon   +265 rota   +271 hata   -7  rota  7623 mm
    +187 ms SAG      D/C/E/F  89  93  29  86  komut 1000/   0  yon   +262 rota   +271 hata   -9  rota  7627 mm
    +189 ms SAG      D/C/E/F  89  93  29  86  komut 1000/   0  yon   +262 rota   +271 hata   -9  rota  7627 mm
    +201 ms SAG_BIT  D/C/E/F  96  91   2  85  komut  150/1000  yon   +258 rota   +272 hata  -13  rota  7634 mm
    +213 ms T        D/C/E/F  87  88  10  97  komut  150/1000  yon   +255 rota   +270 hata  -15  rota  7637 mm
    +223 ms T        D/C/E/F  91  87  48  92  komut  150/1000  yon   +253 rota   +271 hata  -18  rota  7640 mm
    +234 ms T        D/C/E/F  90  83  86  91  komut  150/1000  yon   +251 rota   +271 hata  -19  rota  7640 mm
    +246 ms T        D/C/E/F  93  18  90  89  komut  407/1000  yon   +250 rota   +271 hata  -21  rota  7643 mm
    +257 ms T        D/C/E/F  96   2  93  85  komut  360/1000  yon   +249 rota   +271 hata  -22  rota  7649 mm
    +267 ms T        D/C/E/F  91   1  92  84  komut  510/1000  yon   +249 rota   +271 hata  -22  rota  7653 mm
    +289 ms T        D/C/E/F  95   1  92  84  komut  517/1000  yon   +249 rota   +271 hata  -22  rota  7654 mm
    +299 ms T        D/C/E/F  88  17  91  82  komut  765/1000  yon   +250 rota   +271 hata  -22  rota  7669 mm
    +309 ms T        D/C/E/F  92  20  91  87  komut  759/1000  yon   +250 rota   +271 hata  -21  rota  7673 mm
    +319 ms T        D/C/E/F  92  21  91  85  komut  796/1000  yon   +251 rota   +271 hata  -20  rota  7677 mm
    +331 ms T        D/C/E/F  97  21  90  85  komut  796/1000  yon   +252 rota   +271 hata  -19  rota  7685 mm
    +342 ms T        D/C/E/F  94  19  89  87  komut  789/1000  yon   +253 rota   +271 hata  -19  rota  7691 mm
    +353 ms T        D/C/E/F  94  15  86  87  komut  790/1000  yon   +254 rota   +271 hata  -18  rota  7698 mm
    +364 ms T        D/C/E/F  90  14  86  83  komut  760/1000  yon   +254 rota   +271 hata  -17  rota  7703 mm
    +375 ms T        D/C/E/F  96  14  88  88  komut  748/1000  yon   +255 rota   +271 hata  -16  rota  7711 mm
    +387 ms T        D/C/E/F  92  13  86  90  komut  756/1000  yon   +256 rota   +271 hata  -15  rota  7720 mm
    +399 ms T        D/C/E/F  96  13  85  88  komut  775/1000  yon   +257 rota   +271 hata  -15  rota  7727 mm
    +409 ms T        D/C/E/F  93  12  86  91  komut  760/1000  yon   +258 rota   +271 hata  -14  rota  7735 mm
    +419 ms T        D/C/E/F 100  11  82  88  komut  773/1000  yon   +258 rota   +272 hata  -13  rota  7740 mm
    +430 ms T        D/C/E/F  96   9  84  90  komut  766/1000  yon   +259 rota   +271 hata  -12  rota  7749 mm
    +442 ms T        D/C/E/F  98   3  82  89  komut  742/1000  yon   +260 rota   +272 hata  -11  rota  7758 mm
    +453 ms T        D/C/E/F  97   2  85  88  komut  715/1000  yon   +261 rota   +272 hata  -11  rota  7765 mm
    +464 ms T        D/C/E/F  97   1  84  89  komut  721/1000  yon   +262 rota   +271 hata  -10  rota  7773 mm
    +475 ms T        D/C/E/F  96   0  85  90  komut  715/1000  yon   +262 rota   +271 hata   -9  rota  7781 mm
    +487 ms T        D/C/E/F  98   0  83  89  komut  715/1000  yon   +263 rota   +272 hata   -8  rota  7789 mm
    +497 ms T        D/C/E/F  97   0  84  89  komut  722/1000  yon   +264 rota   +271 hata   -7  rota  7796 mm
    +508 ms T        D/C/E/F 100   0  84  89  komut  726/1000  yon   +265 rota   +271 hata   -7  rota  7803 mm
    +519 ms T        D/C/E/F  96   4  82  88  komut  758/1000  yon   +266 rota   +271 hata   -6  rota  7811 mm
    +530 ms T        D/C/E/F  93  19  83  86  komut  820/1000  yon   +267 rota   +271 hata   -5  rota  7818 mm
    +541 ms T        D/C/E/F  93  30  81  89  komut  886/1000  yon   +267 rota   +271 hata   -4  rota  7828 mm
    +553 ms T        D/C/E/F  94  38  82  87  komut  922/1000  yon   +268 rota   +271 hata   -3  rota  7835 mm
    +564 ms T        D/C/E/F  94  45  83  88  komut  938/1000  yon   +269 rota   +271 hata   -2  rota  7843 mm
    +575 ms T        D/C/E/F  94  57  84  87  komut  998/ 961  yon   +270 rota   +271 hata   -2  rota  7851 mm
    +585 ms T        D/C/E/F  91  69  84  87  komut 1000/ 936  yon   +270 rota   +271 hata   -1  rota  7856 mm
    +595 ms T        D/C/E/F  91  78  83  87  komut 1000/ 892  yon   +271 rota   +271 hata   -0  rota  7865 mm
    +606 ms T        D/C/E/F  92  84  83  91  komut 1000/ 942  yon   +271 rota   +271 hata   +0  rota  7875 mm
    +616 ms T        D/C/E/F  85  85  79  87  komut 1000/ 909  yon   +272 rota   +271 hata   +0  rota  7882 mm
    +628 ms T        D/C/E/F  84  79  75  88  komut  985/ 974  yon   +272 rota   +271 hata   +1  rota  7890 mm
    +640 ms T        D/C/E/F  89  78  75  87  komut  955/1000  yon   +272 rota   +271 hata   +1  rota  7900 mm
    +651 ms T        D/C/E/F  90  84  77  90  komut 1000/ 950  yon   +272 rota   +271 hata   +1  rota  7910 mm
    +663 ms T        D/C/E/F  91  86  81  89  komut  940/1000  yon   +272 rota   +271 hata   +0  rota  7918 mm
    +674 ms T        D/C/E/F  92  87  85  88  komut  954/1000  yon   +271 rota   +271 hata   +0  rota  7928 mm
    +685 ms T        D/C/E/F  91  87  87  90  komut  970/ 989  yon   +271 rota   +271 hata   +0  rota  7936 mm
    +696 ms T        D/C/E/F  95  85  89  89  komut  970/ 989  yon   +271 rota   +271 hata   +0  rota  7946 mm
    +706 ms T        D/C/E/F  93  74  90  88  komut  902/1000  yon   +271 rota   +271 hata   +0  rota  7954 mm
    +719 ms T        D/C/E/F  95  50  90  85  komut  769/1000  yon   +271 rota   +271 hata   +0  rota  7962 mm
    +730 ms T        D/C/E/F  94  23  86  86  komut  611/1000  yon   +271 rota   +271 hata   +0  rota  7971 mm
    +741 ms T        D/C/E/F  95   1  88  87  komut  557/1000  yon   +271 rota   +271 hata   +0  rota  7982 mm
    +751 ms T        D/C/E/F  84   8  91  86  komut  643/1000  yon   +271 rota   +271 hata   +0  rota  7989 mm
    +759 ms SOL_BAS  D/C/E/F  25  42  92  86  komut -1000/1000  yon   +271 rota   +271 hata   +0  rota  7994 mm
    +769 ms SOL      D/C/E/F   0  79  92  86  komut -1000/1000  yon   +272 rota   +272 hata   -0  rota  8003 mm
    +779 ms SOL      D/C/E/F  40  87  92  87  komut -1000/1000  yon   +272 rota   +272 hata   -0  rota  8009 mm
    +790 ms SOL      D/C/E/F  88  89  93  93  komut -1000/1000  yon   +272 rota   +273 hata   -0  rota  8014 mm
    +800 ms SOL      D/C/E/F  96  88  92  85  komut    0/1000  yon   +273 rota   +273 hata   -0  rota  8019 mm
    +810 ms SOL      D/C/E/F  95  88  90  93  komut    0/1000  yon   +274 rota   +274 hata   -0  rota  8022 mm
    +820 ms SOL      D/C/E/F  99  90  94  89  komut    0/1000  yon   +275 rota   +275 hata   -1  rota  8026 mm
    +830 ms SOL      D/C/E/F  99  89  90  88  komut    0/1000  yon   +276 rota   +277 hata   -1  rota  8030 mm
    +841 ms SOL      D/C/E/F  98  88  90  90  komut    0/1000  yon   +277 rota   +277 hata   +0  rota  8032 mm
    +851 ms SOL      D/C/E/F 100  89  87  88  komut    0/1000  yon   +278 rota   +278 hata   +1  rota  8033 mm
    +862 ms SOL      D/C/E/F  98  83  85  88  komut    0/1000  yon   +280 rota   +279 hata   +1  rota  8037 mm
    +872 ms SOL      D/C/E/F 100  84  87  90  komut    0/1000  yon   +282 rota   +281 hata   +0  rota  8041 mm
    +883 ms SOL      D/C/E/F  96  83  85  91  komut    0/1000  yon   +283 rota   +283 hata   -0  rota  8046 mm
    +893 ms SOL      D/C/E/F  99  84  82  88  komut    0/1000  yon   +285 rota   +285 hata   -0  rota  8049 mm
    +903 ms SOL      D/C/E/F 100  85  84  88  komut    0/1000  yon   +287 rota   +288 hata   -1  rota  8054 mm
    +913 ms SOL      D/C/E/F  97  81  84  88  komut    0/1000  yon   +288 rota   +290 hata   -1  rota  8058 mm
    +924 ms SOL      D/C/E/F  95  83  82  90  komut    0/1000  yon   +291 rota   +293 hata   -2  rota  8062 mm
    +934 ms SOL      D/C/E/F 100  85  84  95  komut    0/1000  yon   +293 rota   +293 hata   -1  rota  8064 mm
    +945 ms SOL      D/C/E/F  94  80  82  89  komut    0/1000  yon   +295 rota   +293 hata   +1  rota  8064 mm
    +955 ms SOL      D/C/E/F  98  83  85  87  komut    0/1000  yon   +297 rota   +296 hata   +2  rota  8068 mm
    +965 ms SOL      D/C/E/F 100  80  83  94  komut    0/1000  yon   +299 rota   +298 hata   +1  rota  8072 mm
    +975 ms SOL      D/C/E/F  90  77  82  89  komut    0/1000  yon   +301 rota   +301 hata   +1  rota  8076 mm
    +986 ms SOL      D/C/E/F 100  82  83  87  komut    0/1000  yon   +304 rota   +303 hata   +0  rota  8083 mm
    +996 ms SOL      D/C/E/F  98  85  82  90  komut    0/1000  yon   +306 rota   +306 hata   +0  rota  8086 mm
   +1007 ms SOL      D/C/E/F  89  82  82  89  komut    0/1000  yon   +309 rota   +308 hata   +0  rota  8090 mm
   +1018 ms SOL      D/C/E/F 100  83  83  77  komut    0/1000  yon   +311 rota   +311 hata   +0  rota  8095 mm
   +1031 ms SOL      D/C/E/F  99  84  83  73  komut    0/1000  yon   +314 rota   +314 hata   +0  rota  8101 mm
   +1041 ms SOL      D/C/E/F  92  86  82  71  komut    0/1000  yon   +316 rota   +316 hata   +0  rota  8105 mm
   +1051 ms SOL      D/C/E/F 100  91  86  75  komut    0/1000  yon   +318 rota   +318 hata   +0  rota  8110 mm
   +1063 ms SOL      D/C/E/F  93  88  85  81  komut    0/1000  yon   +321 rota   +321 hata   -0  rota  8113 mm
   +1073 ms SOL      D/C/E/F 100  92  87  82  komut    0/1000  yon   +323 rota   +324 hata   -0  rota  8117 mm
   +1084 ms SOL      D/C/E/F  93  92  90  90  komut    0/1000  yon   +326 rota   +326 hata   -1  rota  8123 mm
   +1094 ms SOL      D/C/E/F  98  94  87  84  komut    0/1000  yon   +328 rota   +329 hata   -1  rota  8126 mm
   +1105 ms SOL      D/C/E/F 100  97  91  89  komut    0/1000  yon   +330 rota   +331 hata   -1  rota  8131 mm
   +1115 ms SOL      D/C/E/F  93  95  90  85  komut    0/1000  yon   +333 rota   +334 hata   -1  rota  8135 mm
   +1125 ms SOL      D/C/E/F 100  97  92  90  komut    0/1000  yon   +335 rota   +336 hata   -1  rota  8139 mm
   +1135 ms SOL      D/C/E/F  96  97  92  87  komut    0/1000  yon   +337 rota   +339 hata   -1  rota  8143 mm
   +1145 ms SOL      D/C/E/F  97  97  93  86  komut    0/1000  yon   +340 rota   +341 hata   -2  rota  8147 mm
   +1156 ms SOL      D/C/E/F 100  97  94  89  komut    0/1000  yon   +342 rota   +343 hata   -2  rota  8151 mm
   +1166 ms SOL      D/C/E/F 100  97  94  83  komut    0/1000  yon   +345 rota   +347 hata   -2  rota  8157 mm
   +1176 ms SOL      D/C/E/F  79  97  94  86  komut    0/1000  yon   +347 rota   +349 hata   -2  rota  8161 mm
   +1196 ms SOL      D/C/E/F   0  96  93  86  komut    0/1000  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +1207 ms SOL      D/C/E/F  26  94  95  88  komut    0/1000  yon   +355 rota   +352 hata   +3  rota  8168 mm
   +1217 ms SOL      D/C/E/F  84  96  94  86  komut    0/1000  yon   +358 rota   +352 hata   +6  rota  8168 mm
   +1227 ms SOL      D/C/E/F  95  95  93  87  komut    0/1000  yon   +361 rota   +352 hata   +9  rota  8168 mm
   +1237 ms SOL      D/C/E/F  98  92  93  86  komut    0/1000  yon   +364 rota   +352 hata  +12  rota  8168 mm
   +1247 ms SOL      D/C/E/F 100  63  95  87  komut    0/1000  yon   +367 rota   +352 hata  +14  rota  8168 mm
   +1255 ms SOL      D/C/E/F  97  11  93  87  komut    0/1000  yon   +369 rota   +352 hata  +17  rota  8168 mm
   +1265 ms SOL_BIT  D/C/E/F  97   9  94  90  komut 1000/ 150  yon   +372 rota   +352 hata  +20  rota  8168 mm
   +1275 ms T        D/C/E/F  96  59  90  87  komut 1000/ 150  yon   +375 rota   +352 hata  +23  rota  8168 mm
   +1286 ms T        D/C/E/F  97  84  86  88  komut 1000/ 150  yon   +378 rota   +353 hata  +25  rota  8168 mm
   +1296 ms T        D/C/E/F  94  81  44  86  komut 1000/ 150  yon   +380 rota   +352 hata  +28  rota  8168 mm
   +1307 ms T        D/C/E/F  94  82   0  89  komut 1000/ 150  yon   +382 rota   +352 hata  +30  rota  8168 mm
   +1317 ms T        D/C/E/F  93  81   7  88  komut 1000/ 304  yon   +384 rota   +352 hata  +31  rota  8168 mm
   +1329 ms T        D/C/E/F  91  82  42  87  komut 1000/ 701  yon   +385 rota   +352 hata  +33  rota  8168 mm
   +1340 ms T        D/C/E/F  91  79  83  89  komut  945/ 934  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1350 ms T        D/C/E/F  92  78  84  89  komut  952/1000  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1362 ms T        D/C/E/F  91  78  81  83  komut  967/ 992  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1375 ms T        D/C/E/F  89  79  84  84  komut  957/1000  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1387 ms T        D/C/E/F  92  78  82  54  komut 1000/ 896  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1398 ms T        D/C/E/F  91  78  80  40  komut 1000/ 852  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1407 ms SAG_BAS  D/C/E/F  93  80  82  20  komut 1000/-1000  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1417 ms SAG      D/C/E/F  95  80  83   7  komut 1000/-1000  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1429 ms SAG      D/C/E/F  92  79  82   0  komut 1000/-1000  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1439 ms SAG      D/C/E/F  92  79  83   0  komut 1000/-1000  yon   +386 rota   +352 hata  +34  rota  8168 mm
   +1449 ms SAG      D/C/E/F  93  81  82   9  komut 1000/   0  yon   +385 rota   +352 hata  +33  rota  8168 mm
   +1459 ms SAG      D/C/E/F  95  82  86  18  komut 1000/   0  yon   +384 rota   +352 hata  +32  rota  8168 mm
   +1470 ms SAG      D/C/E/F  97  86  86  24  komut 1000/   0  yon   +383 rota   +352 hata  +31  rota  8168 mm
   +1481 ms SAG      D/C/E/F  96  87  84  15  komut 1000/   0  yon   +381 rota   +352 hata  +29  rota  8168 mm
   +1492 ms SAG      D/C/E/F 100  90  86   5  komut 1000/   0  yon   +380 rota   +352 hata  +28  rota  8168 mm
   +1502 ms SAG      D/C/E/F  93  89  86   0  komut 1000/   0  yon   +378 rota   +352 hata  +25  rota  8168 mm
   +1512 ms SAG      D/C/E/F  95  90  87   0  komut 1000/   0  yon   +376 rota   +352 hata  +24  rota  8168 mm
   +1523 ms SAG      D/C/E/F 100  91  86  16  komut 1000/   0  yon   +374 rota   +352 hata  +22  rota  8168 mm
   +1533 ms SAG      D/C/E/F  93  90  90  51  komut 1000/   0  yon   +371 rota   +352 hata  +19  rota  8168 mm
   +1544 ms SAG      D/C/E/F  98  93  88  83  komut 1000/   0  yon   +369 rota   +352 hata  +17  rota  8168 mm
   +1554 ms SAG      D/C/E/F  96  91  89  90  komut 1000/   0  yon   +366 rota   +352 hata  +14  rota  8168 mm
   +1564 ms SAG      D/C/E/F  94  85  90  99  komut 1000/   0  yon   +364 rota   +352 hata  +11  rota  8168 mm
   +1575 ms SAG      D/C/E/F  98  89  73  87  komut 1000/   0  yon   +361 rota   +352 hata   +9  rota  8168 mm
   +1580 ms SAG      D/C/E/F  89  93  33 100  komut 1000/   0  yon   +360 rota   +352 hata   +8  rota  8168 mm
   +1592 ms SAG_BIT  D/C/E/F  83  92   0  90  komut  150/1000  yon   +356 rota   +352 hata   +4  rota  8168 mm
   +1602 ms T        D/C/E/F  87  90   8  88  komut  150/1000  yon   +354 rota   +352 hata   +2  rota  8168 mm
   +1613 ms T        D/C/E/F  89  89  54  97  komut  150/1000  yon   +351 rota   +351 hata   -0  rota  8168 mm
   +1625 ms T        D/C/E/F  88  19  87  95  komut  150/1000  yon   +349 rota   +352 hata   -3  rota  8168 mm
   +1635 ms T        D/C/E/F  94  19  91  95  komut  331/1000  yon   +347 rota   +352 hata   -4  rota  8168 mm
   +1646 ms T        D/C/E/F  81   0  92  93  komut  305/1000  yon   +346 rota   +352 hata   -6  rota  8168 mm
   +1657 ms T        D/C/E/F  37  47  93  87  komut  701/1000  yon   +346 rota   +352 hata   -6  rota  8168 mm
   +1668 ms T        D/C/E/F  10  74  94  88  komut  786/1000  yon   +345 rota   +352 hata   -6  rota  8168 mm
   +1678 ms T        D/C/E/F   0  87  94  92  komut  812/1000  yon   +346 rota   +352 hata   -6  rota  8168 mm
   +1690 ms T        D/C/E/F  19  92  93  84  komut  903/1000  yon   +346 rota   +352 hata   -6  rota  8168 mm
   +1703 ms T        D/C/E/F  44  92  96  87  komut  977/ 982  yon   +347 rota   +352 hata   -5  rota  8168 mm
   +1714 ms T        D/C/E/F  70  90  94  88  komut 1000/ 935  yon   +347 rota   +352 hata   -5  rota  8168 mm
   +1724 ms T        D/C/E/F  89  88  95  90  komut 1000/ 933  yon   +348 rota   +352 hata   -4  rota  8168 mm
   +1734 ms T        D/C/E/F  89  86  93  90  komut 1000/ 938  yon   +348 rota   +352 hata   -4  rota  8168 mm
   +1745 ms T        D/C/E/F  94  87  95  91  komut 1000/ 939  yon   +349 rota   +352 hata   -3  rota  8168 mm
   +1756 ms T        D/C/E/F  93  87  93  91  komut 1000/ 932  yon   +350 rota   +352 hata   -2  rota  8168 mm
   +1767 ms T        D/C/E/F  92  86  92  89  komut 1000/ 949  yon   +350 rota   +352 hata   -2  rota  8168 mm
   +1777 ms T        D/C/E/F  79  83  91  90  komut  957/1000  yon   +350 rota   +352 hata   -2  rota  8168 mm
   +1789 ms T        D/C/E/F  68  83  91  88  komut  920/1000  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1800 ms T        D/C/E/F  97  78  86  87  komut  973/ 986  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1811 ms T        D/C/E/F 100  57  64  64  komut 1000/ 903  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1821 ms T        D/C/E/F  98  76  76  86  komut 1000/ 940  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1832 ms T        D/C/E/F  98  88  91  98  komut  989/ 970  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1844 ms T        D/C/E/F  98  86  89  94  komut  971/ 988  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1856 ms T        D/C/E/F  97  86  90  97  komut  975/ 984  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1866 ms T        D/C/E/F  87  76  84  73  komut  950/1000  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1877 ms T        D/C/E/F  69  65  65  70  komut  992/ 967  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1889 ms T        D/C/E/F  75  66  69  74  komut  984/ 975  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1899 ms T        D/C/E/F  85  73  80  88  komut  933/1000  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1910 ms T        D/C/E/F  93  80  84  91  komut  994/ 965  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1920 ms T        D/C/E/F  86  81  81  89  komut  984/ 975  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1931 ms T        D/C/E/F  94  81  82  90  komut  986/ 973  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1943 ms T        D/C/E/F  89  79  82  91  komut  984/ 975  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1956 ms T        D/C/E/F  91  82  83  92  komut  974/ 985  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1966 ms T        D/C/E/F  91  82  83  89  komut  990/ 969  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1978 ms T        D/C/E/F  92  84  85  92  komut  998/ 961  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +1989 ms T        D/C/E/F  93  84  85  93  komut  972/ 987  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2001 ms T        D/C/E/F  97  89  90  94  komut  964/ 995  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2011 ms T        D/C/E/F  98  89  88  92  komut  971/ 988  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2022 ms T        D/C/E/F  92  88  88  89  komut  980/ 979  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2033 ms T        D/C/E/F  95  90  90  92  komut  983/ 976  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2043 ms T        D/C/E/F  93  90  90  87  komut  976/ 983  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2053 ms T        D/C/E/F  95  92  92  92  komut  973/ 986  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2081 ms T        D/C/E/F  94  91  91  89  komut  980/ 979  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2093 ms T        D/C/E/F  95  90  94  91  komut  984/ 975  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2104 ms T        D/C/E/F  92  92  95  89  komut  979/ 980  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2114 ms T        D/C/E/F  95  92  95  92  komut  980/ 979  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2125 ms T        D/C/E/F  94  92  94  91  komut  983/ 976  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2135 ms T        D/C/E/F  95  95  94  91  komut  975/ 984  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2145 ms T        D/C/E/F  95  94  95  90  komut  978/ 981  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2156 ms T        D/C/E/F  96  95  94  91  komut  991/ 968  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2167 ms T        D/C/E/F  96  95  95  90  komut  982/ 977  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2178 ms T        D/C/E/F  98  94  95  91  komut  981/ 978  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2189 ms T        D/C/E/F  96  93  95  92  komut  984/ 975  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2200 ms T        D/C/E/F  98  94  97  92  komut  983/ 976  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2212 ms T        D/C/E/F  96  94  96  91  komut  975/ 984  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2223 ms T        D/C/E/F  98  93  97  93  komut  984/ 975  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2234 ms T        D/C/E/F  97  90  95  92  komut  981/ 978  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2245 ms T        D/C/E/F  97  90  94  91  komut  977/ 982  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2256 ms T        D/C/E/F  97  88  94  92  komut  952/1000  yon   +351 rota   +352 hata   -1  rota  8168 mm
   +2267 ms T        D/C/E/F  96  86  91  92  komut  992/ 967  yon   +351 rota   +352 hata   -0  rota  8168 mm
   +2279 ms T        D/C/E/F  96  84  91  92  komut  938/1000  yon   +351 rota   +352 hata   -0  rota  8168 mm
   +2291 ms T        D/C/E/F  98  83  89  91  komut  943/1000  yon   +351 rota   +352 hata   -0  rota  8168 mm
   +2302 ms T        D/C/E/F  96  83  88  91  komut  976/ 983  yon   +351 rota   +352 hata   -0  rota  8168 mm
   +2312 ms T        D/C/E/F  98  84  89  91  komut  979/ 980  yon   +351 rota   +352 hata   -0  rota  8168 mm
   +2323 ms T        D/C/E/F  96  83  87  91  komut  999/ 960  yon   +351 rota   +352 hata   -0  rota  8168 mm
   +2334 ms T        D/C/E/F  97  83  86  92  komut  986/ 973  yon   +351 rota   +352 hata   -0  rota  8168 mm
   +2344 ms T        D/C/E/F  98  83  86  91  komut  988/ 971  yon   +351 rota   +352 hata   -0  rota  8168 mm
   +2354 ms T        D/C/E/F  96  81  85  90  komut  984/ 975  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2366 ms T        D/C/E/F  95  82  86  91  komut  980/ 979  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2376 ms T        D/C/E/F  96  83  86  91  komut  978/ 981  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2388 ms T        D/C/E/F  96  82  86  90  komut  977/ 982  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2398 ms T        D/C/E/F  95  83  87  90  komut  978/ 981  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2408 ms T        D/C/E/F  97  83  86  89  komut  987/ 972  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2419 ms T        D/C/E/F  96  82  86  90  komut 1000/ 959  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2432 ms T        D/C/E/F  97  83  85  89  komut  991/ 968  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2443 ms T        D/C/E/F  95  84  86  92  komut  982/ 977  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2455 ms T        D/C/E/F  94  85  87  90  komut  981/ 978  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2466 ms T        D/C/E/F  95  87  87  90  komut  982/ 977  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2478 ms T        D/C/E/F  95  89  89  90  komut  978/ 981  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2490 ms T        D/C/E/F  95  90  88  91  komut  979/ 980  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2500 ms T        D/C/E/F  96  92  90  91  komut  979/ 980  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2511 ms T        D/C/E/F  95  93  91  92  komut  974/ 985  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2522 ms T        D/C/E/F  95  96  90  90  komut 1000/ 958  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2533 ms T        D/C/E/F  95  95  92  90  komut  973/ 986  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2544 ms T        D/C/E/F  96  94  93  88  komut  974/ 985  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2557 ms T        D/C/E/F  97  95  94  90  komut  979/ 980  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2568 ms T        D/C/E/F  97  96  95  90  komut  988/ 971  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2579 ms T        D/C/E/F  96  95  95  89  komut  985/ 974  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2591 ms T        D/C/E/F  98  95  96  89  komut  977/ 982  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2602 ms T        D/C/E/F  93  96  97  89  komut  984/ 975  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2612 ms T        D/C/E/F  96  95  95  88  komut  985/ 974  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2624 ms T        D/C/E/F  96  93  94  90  komut  982/ 977  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2634 ms T        D/C/E/F  96  93  95  91  komut  985/ 974  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2645 ms T        D/C/E/F  95  91  95  91  komut  984/ 975  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2656 ms T        D/C/E/F  97  93  97  91  komut  972/ 987  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2667 ms T        D/C/E/F  95  92  95  89  komut  974/ 985  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2678 ms T        D/C/E/F  96  91  96  90  komut  982/ 977  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2690 ms T        D/C/E/F  95  89  96  91  komut  935/1000  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2700 ms T        D/C/E/F  94  89  95  90  komut  960/ 999  yon   +352 rota   +352 hata   -0  rota  8168 mm
   +2710 ms T        D/C/E/F  94  88  93  90  komut  996/ 963  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2722 ms T        D/C/E/F  96  87  92  90  komut  971/ 988  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2733 ms T        D/C/E/F  95  84  92  89  komut  940/1000  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2743 ms T        D/C/E/F  96  84  90  87  komut  958/1000  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2754 ms T        D/C/E/F  95  83  91  89  komut  956/1000  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2764 ms T        D/C/E/F  94  81  88  89  komut  991/ 968  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2775 ms T        D/C/E/F  93  81  89  91  komut  948/1000  yon   +352 rota   +352 hata   +0  rota  8168 mm
   +2788 ms SOL_BAS  D/C/E/F  10  80  87  88  komut -1000/1000  yon   +352 rota   +352 hata   +1  rota  8168 mm
   +2798 ms SOL      D/C/E/F   0  66  52  83  komut -1000/1000  yon   +352 rota   +352 hata   +1  rota  8168 mm
   +2802 ms SOL_BIT  D/C/E/F   0   7  52  17  komut  960/ 960  yon   +353 rota   +352 hata   +1  rota  8168 mm
   +2814 ms T        D/C/E/F  92   0   0   0  komut 1000/ 843  yon   +353 rota   +352 hata   +1  rota  8168 mm
   +2826 ms T        D/C/E/F  95  52  55  29  komut 1000/ 706  yon   +353 rota   +352 hata   +1  rota  8168 mm
   +2836 ms T        D/C/E/F  93  79  81  82  komut 1000/ 925  yon   +353 rota   +352 hata   +1  rota  8169 mm
   +2846 ms T        D/C/E/F  92  81  79  88  komut 1000/ 916  yon   +354 rota   +355 hata   -1  rota  8176 mm
   +2857 ms T        D/C/E/F  88  79  81  85  komut 1000/ 919  yon   +354 rota   +355 hata   -1  rota  8176 mm
   +2868 ms T        D/C/E/F  93  81  81  87  komut 1000/ 934  yon   +355 rota   +355 hata   -1  rota  8176 mm
   +2878 ms T        D/C/E/F  92  81  82  88  komut 1000/ 937  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2890 ms T        D/C/E/F  95  83  84  84  komut  997/ 962  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2900 ms T        D/C/E/F  92  83  82  89  komut  979/ 980  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2921 ms T        D/C/E/F  94  84  83  88  komut  982/ 977  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2932 ms T        D/C/E/F  95  86  83  90  komut  974/ 985  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2942 ms T        D/C/E/F  94  86  83  89  komut  968/ 991  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2954 ms T        D/C/E/F  94  88  83  90  komut  971/ 988  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2967 ms T        D/C/E/F  95  89  85  90  komut  976/ 983  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2977 ms T        D/C/E/F  97  89  87  91  komut  965/ 994  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2989 ms T        D/C/E/F  97  91  88  88  komut  974/ 985  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +2999 ms T        D/C/E/F  96  90  89  88  komut  985/ 974  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3009 ms T        D/C/E/F  98  92  91  86  komut  980/ 979  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3021 ms T        D/C/E/F  92  92  90  90  komut  976/ 983  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3033 ms T        D/C/E/F  95  92  93  91  komut  983/ 976  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3046 ms T        D/C/E/F  95  91  93  87  komut  978/ 981  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3056 ms T        D/C/E/F  95  94  93  89  komut  980/ 979  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3070 ms T        D/C/E/F  94  93  96  87  komut  981/ 978  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3080 ms T        D/C/E/F  95  92  95  85  komut  982/ 977  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3092 ms T        D/C/E/F  94  94  95  87  komut  976/ 983  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3102 ms T        D/C/E/F  94  93  94  86  komut  984/ 975  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3112 ms T        D/C/E/F  94  92  93  88  komut  993/ 966  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3124 ms T        D/C/E/F  95  92  93  87  komut  989/ 970  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3137 ms T        D/C/E/F  92  92  95  87  komut  993/ 966  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3147 ms T        D/C/E/F  95  93  94  89  komut  989/ 970  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3157 ms T        D/C/E/F  94  93  95  88  komut  977/ 982  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3169 ms T        D/C/E/F  96  94  94  89  komut  972/ 987  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3180 ms T        D/C/E/F  94  92  95  90  komut  975/ 984  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3191 ms T        D/C/E/F  95  91  92  89  komut  977/ 982  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3201 ms T        D/C/E/F  95  90  92  89  komut  977/ 982  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3213 ms T        D/C/E/F  95  90  92  88  komut  979/ 980  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3223 ms T        D/C/E/F  94  89  91  88  komut  980/ 979  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3233 ms T        D/C/E/F  95  87  89  88  komut  980/ 979  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3243 ms T        D/C/E/F  95  85  89  89  komut  976/ 983  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3255 ms T        D/C/E/F  96  85  88  90  komut  988/ 971  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3267 ms T        D/C/E/F  94  84  88  89  komut  981/ 978  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3277 ms T        D/C/E/F  96  83  85  89  komut  979/ 980  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3291 ms T        D/C/E/F  94  83  83  89  komut  988/ 971  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3303 ms T        D/C/E/F  94  83  82  90  komut  989/ 970  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3314 ms T        D/C/E/F  92  81  83  90  komut  973/ 986  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3325 ms T        D/C/E/F  95  81  84  91  komut  980/ 979  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3338 ms T        D/C/E/F  95  82  84  90  komut  971/ 988  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3349 ms T        D/C/E/F  94  81  84  90  komut  985/ 974  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3360 ms T        D/C/E/F  94  82  83  90  komut  982/ 977  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3373 ms T        D/C/E/F  94  80  82  90  komut  979/ 980  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3385 ms T        D/C/E/F  92  81  82  89  komut  967/ 992  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3396 ms T        D/C/E/F  94  82  82  89  komut  970/ 989  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3408 ms T        D/C/E/F  93  82  83  88  komut  979/ 980  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3418 ms T        D/C/E/F  93  83  81  87  komut  982/ 977  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3430 ms T        D/C/E/F  91  85  82  88  komut  976/ 983  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3441 ms T        D/C/E/F  92  85  81  85  komut  986/ 973  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3452 ms T        D/C/E/F  92  85  84  87  komut  991/ 968  yon   +355 rota   +355 hata   -0  rota  8176 mm
   +3464 ms T        D/C/E/F 100  88  86  86  komut  989/ 970  yon   +355 rota   +358 hata   -3  rota  8186 mm
   +3474 ms T        D/C/E/F 100  94  91 100  komut 1000/ 759  yon   +356 rota   +360 hata   -4  rota  8196 mm
   +3485 ms T        D/C/E/F  92  87  86  85  komut 1000/ 740  yon   +357 rota   +361 hata   -3  rota  8206 mm
   +3496 ms T        D/C/E/F  91  80  72  85  komut 1000/ 769  yon   +359 rota   +361 hata   -2  rota  8214 mm
   +3508 ms T        D/C/E/F  65  80  76  76  komut 1000/ 803  yon   +360 rota   +361 hata   -1  rota  8224 mm
```

## Kavsaklar
- eleman 27 X, 15.3 sn: K algisi yok, donus -, yon degisimi +18 -> duz gecti
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  615 | 21.8 /  7.5 |  6.4 | 3 |  91% | 0
 8 R90C  ->  7 L90C  |  428 |  787 |  2.6 /  0.8 |  6.7 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  720 |  8.1 /  2.1 |  4.2 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  476 | 27.5 /  8.4 |  8.4 | 1 |  24% | 1
 1 L90S  -> 34 L90S  |  616 |  665 | 19.4 /  6.5 |  2.3 | 5 |  82% | 1
33 L45S  -> 32 R90S  |  324 |  686 |  6.6 /  2.3 |  5.0 | 0 |  79% | 1
32 R90S  -> 31 L90S  |  316 |  706 |  8.6 /  2.6 | 10.7 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  579 | 16.9 /  4.3 |  7.6 | 1 |  73% | 1
30 R90S  -> 29 L45S  |  324 |  709 |  7.8 /  2.3 | 10.2 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  505 | 40.2 / 15.8 |  4.5 | 1 |  50% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.38 | SOL |  +98 |  458 | 10 L90C (-8) | kose | 19/32/82/80
  2.00 | SAG |  -30 |  197 | 10 L90C (+192) | TERS | 88/78/82/23
  2.85 | SAG |  -91 |  395 | 9 R90C (-8) | kose | 89/82/75/0
  3.57 | SAG |  -81 |  349 | 8 R90C (-12) | kose | 90/91/74/19
  4.76 | SOL |  +80 |  350 | 7 L90C (-29) | kose | 3/66/86/88
  5.90 | SOL |  +82 |  360 | 5 L90C (-45) | kose | 24/31/86/90
  6.56 | SOL |  +57 |  283 | 4 L60S (-44) | kose | 13/12/92/88
  7.36 | SAG |  -58 |  286 | 3 R60S (-30) | kose | 94/69/45/10
  8.03 | SAG | -108 |  490 | 2 R90S (-20) | kose | 95/88/30/16
  8.66 | SOL |  +78 |  415 | 2 R90S (+170) | TERS | 27/78/85/91
  9.36 | SOL |  +28 |  192 | 1 L90S (+56) | kose | 31/91/96/90
 10.12 | SOL | +140 |  635 | 34 L90S (-121) | kose | 14/74/63/83
 11.10 | SAG |  -99 |  508 | 32 R90S (-91) | kose | 94/80/83/22
 12.07 | SOL |  +99 |  445 | 31 L90S (-25) | kose | 0/52/82/83
 12.70 | SAG | -102 |  485 | 30 R90S (-89) | kose | 95/93/92/32
 13.72 | SOL |  +41 |  220 | 29 L45S (-28) | kose | 24/65/92/90
 14.31 | SOL |  +97 |  439 | 28 L90S (-50) | kose | 16/77/82/89
 14.94 | SAG |  -30 |  201 | 28 L90S (+175) | TERS | 95/80/82/27
 15.69 | SOL | +101 |  506 | 26 L90C (-22) | kose | 25/42/92/86
 16.34 | SAG |  -30 |  185 | 26 L90C (+152) | ters_kipirti | 93/80/82/20
 17.72 | SOL |   +0 |   14 | 26 L90C (+152) | kose | 10/80/87/88
 18.54 | SAG |   +0 |    4 | 25 L90C (-81) | ters_kipirti | 43/51/47/28
 18.73 | SOL |   +2 |  350 | 25 L90C (+24) | kose | 26/47/100/87

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 23 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.38 | Sol | 19 | 32 | Keskin | S viraj sonu |
| 2 | 2.00 | Sağ | 23 | 82 | Yay | S viraj sonu |
| 3 | 2.85 | Sağ | 0 | 75 | Yay | S viraj 2 |
| 4 | 3.57 | Sağ | 19 | 74 | Yay | S viraj 1 |
| 5 | 4.76 | Sol | 3 | 66 | Yay | kesikli bölümün alt köşesi |
| 6 | 5.90 | Sol | 24 | 31 | Keskin | sağ üst yuvarlak köşe |
| 7 | 6.56 | Sol | 13 | 12 | Keskin | çapraz sonu |
| 8 | 7.36 | Sağ | 10 | 45 | Keskin | çapraz başlangıcı |
| 9 | 8.03 | Sağ | 16 | 30 | Keskin | iç basamak |
| 10 | 8.66 | Sol | 27 | 78 | Yay | iç basamak |
| 11 | 9.36 | Sol | 31 | 91 | Yay | üst kenar sonu köşesi |
| 12 | 10.12 | Sol | 14 | 74 | Yay | sol üst köşe (bitişten önce) |
| 13 | 11.10 | Sağ | 22 | 83 | Yay | zikzak 3. köşe |
| 14 | 12.07 | Sol | 0 | 52 | Yay | zikzak 2. köşe |
| 15 | 12.70 | Sağ | 32 | 92 | Yay | zikzak 1. köşe |
| 16 | 13.72 | Sol | 24 | 65 | Yay | zikzak girişi |
| 17 | 14.31 | Sol | 16 | 77 | Yay | sol kenar köşesi |
| 18 | 14.94 | Sağ | 27 | 82 | Yay | sol kenar köşesi |
| 19 | 15.69 | Sol | 25 | 42 | Keskin | yuvarlak kare 3. köşe |
| 20 | 16.34 | Sağ | 20 | 82 | Yay | yuvarlak kare 3. köşe |
| 21 | 17.72 | Sol | 10 | 80 | Yay | yuvarlak kare 3. köşe |
| 22 | 18.54 | Sağ | 28 | 47 | Keskin | yuvarlak kare 2. köşe |
| 23 | 18.73 | Sol | 26 | 47 | Keskin | yuvarlak kare 2. köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.09 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.30 | 1.31 | Sol | 62 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.33 | 1.33 | Sağ | 67 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.33 | 1.34 | Sol | 46 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.37 | 1.38 | Sol | 19 | altı | S viraj sonu | 1.38 sn dönüş başladı (okuma 19), 98° / 458 ms |
| 1.40 | 1.41 | Sol | 25 | altı | S viraj sonu | Yeni dönüş yok |
| 1.40 | 1.42 | Sağ | 72 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.76 | 1.77 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.79 | 1.79 | Sol | 32 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.84 | 1.85 | Sol | 55 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 1.97 | 2.00 | Sağ | 23 | altı | S viraj sonu | 2.00 sn dönüş başladı (okuma 23), 30° / 197 ms |
| 2.12 | 2.14 | Sağ | 12 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 2.25 | 2.25 | Sol | 59 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.46 | 2.52 | Sol | 61 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 2.77 | 2.80 | Sağ | 66 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.85 | 2.85 | Sağ | 35 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.86 | 2.87 | Sağ | 9 | altı | S viraj 2 | Yeni dönüş yok |
| 2.90 | 2.92 | Sol | 61 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.17 | 3.17 | Sağ | 42 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.20 | 3.20 | Sağ | 36 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.52 | 3.53 | Sağ | 58 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.57 | 3.57 | Sağ | 19 | altı | S viraj 1 | 3.57 sn dönüş başladı (okuma 19), 81° / 349 ms |
| 3.59 | 3.60 | Sağ | 22 | altı | S viraj 1 | Yeni dönüş yok |
| 3.84 | 3.85 | Sağ | 19 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.88 | 3.88 | Sağ | 41 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.75 | 4.75 | Sol | 42 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.78 | 4.78 | Sol | 42 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.04 | 5.05 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.07 | 5.08 | Sol | 24 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.85 | 5.87 | Sol | 65 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.90 | 5.90 | Sol | 24 | altı | sağ üst yuvarlak köşe | 5.90 sn dönüş başladı (okuma 24), 82° / 360 ms |
| 5.92 | 5.92 | Sol | 31 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.19 | 6.19 | Sol | 68 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.22 | 6.23 | Sol | 8 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.55 | 6.56 | Sol | 13 | altı | çapraz sonu | 6.56 sn dönüş başladı (okuma 13), 57° / 283 ms, keskin köşe |
| 6.59 | 6.59 | Sol | 39 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.75 | 6.76 | Sol | 25 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.79 | 6.80 | Sol | 9 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.36 | 7.36 | Sağ | 10 | altı | çapraz başlangıcı | 7.36 sn dönüş başladı (okuma 10), 58° / 286 ms, keskin köşe |
| 7.39 | 7.41 | Sağ | 39 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.55 | 7.57 | Sağ | 10 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.60 | 7.61 | Sağ | 36 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.03 | 8.03 | Sağ | 16 | altı | iç basamak | 8.03 sn dönüş başladı (okuma 16), 108° / 490 ms, keskin köşe |
| 8.05 | 8.05 | Sağ | 41 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.44 | 8.45 | Sağ | 9 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.47 | 8.47 | Sağ | 41 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.63 | 8.68 | Sol | 13 | altı | iç basamak | 8.66 sn dönüş başladı (okuma 27), 78° / 415 ms, keskin köşe |
| 8.78 | 8.84 | Sol | 8 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.88 | 8.99 | Sol | 9 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.04 | 9.07 | Sol | 10 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.34 | 9.37 | Sol | 11 | altı | üst kenar sonu köşesi | 9.36 sn dönüş başladı (okuma 31), 28° / 192 ms, keskin köşe |
| 9.48 | 9.49 | Sol | 28 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.06 | 10.09 | Sol | 63 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.12 | 10.12 | Sol | 14 | altı | sol üst köşe (bitişten önce) | 10.12 sn dönüş başladı (okuma 14), 140° / 635 ms, keskin köşe |
| 10.14 | 10.14 | Sol | 45 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.73 | 10.73 | Sol | 50 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 10.77 | 10.77 | Sol | 51 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 11.07 | 11.10 | Sağ | 22 | altı | zikzak 3. köşe | 11.10 sn dönüş başladı (okuma 22), 99° / 508 ms, keskin köşe |
| 11.18 | 11.19 | Sağ | 8 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.28 | 11.28 | Sağ | 54 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.48 | 11.49 | Sağ | 49 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.53 | 11.54 | Sağ | 11 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.08 | 12.09 | Sol | 11 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.44 | 12.45 | Sol | 17 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.47 | 12.47 | Sol | 32 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 12.69 | 12.71 | Sağ | 14 | altı | zikzak 1. köşe | 12.70 sn dönüş başladı (okuma 32), 102° / 485 ms, keskin köşe |
| 12.86 | 12.87 | Sağ | 18 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 13.10 | 13.13 | Sağ | 12 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.16 | 13.17 | Sağ | 25 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.41 | 13.41 | Sol | 67 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.57 | 13.59 | Sağ | 61 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.58 | 13.59 | Sol | 60 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.61 | 13.64 | Sağ | 57 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.61 | 13.64 | Sol | 61 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.71 | 13.72 | Sol | 24 | altı | zikzak girişi | 13.72 sn dönüş başladı (okuma 24), 41° / 220 ms, keskin köşe |
| 13.78 | 13.82 | Sol | 11 | altı | zikzak girişi | Yeni dönüş yok |
| 13.88 | 13.89 | Sol | 16 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.27 | 14.27 | Sol | 67 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.31 | 14.31 | Sol | 16 | altı | sol kenar köşesi | 14.31 sn dönüş başladı (okuma 16), 97° / 439 ms, keskin köşe |
| 14.33 | 14.33 | Sol | 54 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.69 | 14.69 | Sol | 47 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.71 | 14.72 | Sol | 12 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.91 | 14.95 | Sağ | 10 | altı | sol kenar köşesi | 14.94 sn dönüş başladı (okuma 27), 30° / 201 ms, keskin köşe |
| 15.03 | 15.03 | Sol | 24 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.05 | 15.05 | Sol | 31 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.05 | 15.07 | Sağ | 13 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.69 | 15.69 | Sol | 25 | altı | yuvarlak kare 3. köşe | 15.69 sn dönüş başladı (okuma 25), 101° / 506 ms |
| 15.71 | 15.71 | Sol | 40 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 15.97 | 15.98 | Sağ | 71 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.14 | 16.14 | Sol | 26 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.32 | 16.34 | Sağ | 20 | altı | yuvarlak kare 3. köşe | 16.34 sn dönüş başladı (okuma 20), 30° / 185 ms |
| 16.38 | 16.42 | Sağ | 9 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.46 | 16.47 | Sağ | 16 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.59 | 16.60 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.62 | 16.65 | Sol | 19 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.72 | 16.72 | Sol | 68 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.75 | 16.75 | Sağ | 64 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.80 | 16.82 | Sağ | 70 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.81 | 16.81 | Sol | 69 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.72 | 17.72 | Sol | 10 | altı | yuvarlak kare 3. köşe | 17.72 sn dönüş başladı (okuma 10), 0° / 14 ms |
| 17.74 | 17.74 | Sağ | 17 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.76 | 17.76 | Sağ | 29 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.44 | 18.44 | Sol | 65 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 18.50 | 18.61 | Sağ | 20 | altı | yuvarlak kare 2. köşe | 18.54 sn dönüş başladı (okuma 28), 0° / 4 ms |
| 18.51 | 18.61 | Sol | 29 | altı | yuvarlak kare 2. köşe | Kavşak |
| 18.63 | 18.65 | Sağ | 24 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 18.66 | 18.66 | Sol | 67 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 18.73 | 18.78 | Sol | 14 | altı | yuvarlak kare 2. köşe | 18.73 sn dönüş başladı (okuma 26), 2° / 350 ms |
| 18.74 | 18.76 | Sağ | 59 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.79 | 18.84 | Sağ | 33 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.87 | 18.87 | Sağ | 70 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.92 | 18.92 | Sağ | 64 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.94 | 18.98 | Sol | 9 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.96 | 19.03 | Sağ | 8 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.9, 8 R90C 3.6, 7 L90C 4.8, 6 GAP 5.4, 5 L90C 6.0, 4 L60S 6.7, 3 R60S 7.4, 2 R90S 8.1, 1 L90S 8.9, 34 L90S 10.3, 33 L45S 10.6, 32 R90S 11.3, 31 L90S 12.1, 30 R90S 12.9, 29 L45S 13.8, 28 L90S 14.4, 27 X 15.4, 26 L90C 15.7, 25 L90C 18.7

Gorseller:
- docs/analiz/kuzeyking_r3_kosu1/2026-11-27-kuzeyking-r3-kosu1_kart.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-27-kuzeyking-r3-kosu1_donusler.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-27-kuzeyking-r3-kosu1_genel.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-27-kuzeyking-r3-kosu1_yon.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-27-kuzeyking-r3-kosu1_olay1.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-27-kuzeyking-r3-kosu1_olay2.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-27-kuzeyking-r3-kosu1_olay3.png
