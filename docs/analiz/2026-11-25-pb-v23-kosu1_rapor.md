# Kosu analizi: 2026-11-25-pb-v23-kosu1

Kaynak: YOGUN bellek kaydi (2407 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 26.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 90, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 4.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 12391 / 14096 mm ilerledi).
Son durum: DUR. Donus 37 (kose 23, duzlukte duzeltme 1, kavsakta 3, ters taraf kipirtisi 6, TERS 4), donuslerde toplam 11.4 sn. Ani teker komut degisimi 142 (5.4/sn).

## Kritik olaylar

### 1. TERS_DONUS  (8.68 - 9.09 sn)
Yer: rota 4503 mm: onceki eleman 2 R90S (123 mm geride), sonraki 1 L90S (193 mm ileride)
- robot SOL dondu (+90 derece, 408 ms); burada beklenen eleman 2 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 25/93/90/92
- olaydan once cizgi: -106 ms robotun SOLUNDA 4 mm, -96 ms robotun SOLUNDA 3 mm, -86 ms robotun SOLUNDA 3 mm, -19 ms robotun SOLUNDA 33 mm, -9 ms robotun SOLUNDA 36 mm
- olaydan onceki 10 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -106 ms T        D/C/E/F  93  74  82  91  komut 1000/ 938  yon    -15 rota     -1 hata  -14  rota  4433 mm
     -96 ms T        D/C/E/F  96  78  83  92  komut 1000/ 886  yon    -15 rota     -2 hata  -13  rota  4438 mm
     -86 ms T        D/C/E/F  87  77  83  87  komut 1000/ 960  yon    -14 rota     -2 hata  -12  rota  4445 mm
     -75 ms T        D/C/E/F  94  79  82  89  komut 1000/ 960  yon    -14 rota     -2 hata  -12  rota  4452 mm
     -64 ms T        D/C/E/F  90  81  85  91  komut 1000/ 988  yon    -14 rota     -2 hata  -11  rota  4458 mm
     -54 ms T        D/C/E/F  93  84  83  89  komut 1000/ 999  yon    -14 rota     -2 hata  -12  rota  4463 mm
     -43 ms T        D/C/E/F  89  89  86  92  komut  989/1000  yon    -14 rota     -2 hata  -12  rota  4473 mm
     -31 ms T        D/C/E/F  78  90  89  88  komut  969/1000  yon    -14 rota     -1 hata  -13  rota  4480 mm
     -19 ms T        D/C/E/F  58  90  88  93  komut  931/1000  yon    -14 rota     -1 hata  -13  rota  4489 mm
      -9 ms T        D/C/E/F  39  92  90  92  komut  894/1000  yon    -14 rota     -0 hata  -14  rota  4498 mm
      +0 ms SOL_BAS  D/C/E/F  25  93  90  92  komut -1000/1000  yon    -14 rota     +0 hata  -14  rota  4503 mm
     +10 ms SOL      D/C/E/F  11  92  89  88  komut -1000/1000  yon    -14 rota     +0 hata  -14  rota  4511 mm
     +20 ms SOL      D/C/E/F   3  94  91  86  komut -1000/1000  yon    -14 rota     +0 hata  -14  rota  4520 mm
     +30 ms SOL      D/C/E/F   0  94  91  89  komut -1000/1000  yon    -13 rota     +0 hata  -13  rota  4527 mm
     +40 ms SOL      D/C/E/F   0  92  93  88  komut -1000/1000  yon    -13 rota     -0 hata  -13  rota  4531 mm
     +50 ms SOL      D/C/E/F   0  93  95  90  komut -150/1000  yon    -12 rota     -0 hata  -12  rota  4535 mm
     +61 ms SOL      D/C/E/F   0  95  94  86  komut -150/1000  yon    -11 rota     -0 hata  -11  rota  4539 mm
     +72 ms SOL      D/C/E/F   0  95  96  95  komut -150/1000  yon    -10 rota     -0 hata  -10  rota  4543 mm
     +82 ms SOL      D/C/E/F  37  97  96  87  komut -150/1000  yon     -9 rota     -0 hata   -9  rota  4547 mm
     +92 ms SOL      D/C/E/F  73  91  95  90  komut -150/1000  yon     -7 rota     +0 hata   -7  rota  4550 mm
    +103 ms SOL      D/C/E/F  95  96  95  92  komut -150/1000  yon     -6 rota     +0 hata   -6  rota  4554 mm
    +113 ms SOL      D/C/E/F  96  94  93  88  komut -150/1000  yon     -4 rota     +0 hata   -4  rota  4558 mm
    +123 ms SOL      D/C/E/F 100  94  96  89  komut -150/1000  yon     -2 rota     +0 hata   -2  rota  4576 mm
    +133 ms SOL      D/C/E/F  96  92  96  92  komut -150/1000  yon     -0 rota     -0 hata   -0  rota  4616 mm
    +144 ms SOL      D/C/E/F 100  93  95  86  komut -150/1000  yon     +2 rota     +0 hata   +2  rota  4669 mm
    +156 ms SOL      D/C/E/F  97  89  98  90  komut -150/1000  yon     +5 rota     +2 hata   +3  rota  4698 mm
    +166 ms SOL      D/C/E/F  93  91  93  85  komut -150/1000  yon     +7 rota     +3 hata   +4  rota  4701 mm
    +176 ms SOL      D/C/E/F 100  91  95  96  komut -150/1000  yon    +10 rota     +5 hata   +4  rota  4705 mm
    +186 ms SOL      D/C/E/F  91  87  92  85  komut -150/1000  yon    +12 rota     +8 hata   +4  rota  4709 mm
    +196 ms SOL      D/C/E/F  94  88  90  92  komut -150/1000  yon    +15 rota    +12 hata   +3  rota  4713 mm
    +206 ms SOL      D/C/E/F  92  84  91  89  komut -150/1000  yon    +17 rota    +17 hata   +1  rota  4717 mm
    +216 ms SOL      D/C/E/F 100  84  88  84  komut -150/1000  yon    +20 rota    +21 hata   -1  rota  4720 mm
    +227 ms SOL      D/C/E/F  92  83  90  92  komut -150/1000  yon    +23 rota    +21 hata   +2  rota  4720 mm
    +237 ms SOL      D/C/E/F 100  83  86  84  komut -150/1000  yon    +26 rota    +22 hata   +3  rota  4721 mm
    +247 ms SOL      D/C/E/F  96  85  86  90  komut -150/1000  yon    +28 rota    +28 hata   +0  rota  4724 mm
    +257 ms SOL      D/C/E/F  93  83  83  86  komut -150/1000  yon    +31 rota    +34 hata   -3  rota  4728 mm
    +267 ms SOL      D/C/E/F  99  85  84  86  komut -150/1000  yon    +33 rota    +34 hata   -1  rota  4728 mm
    +277 ms SOL      D/C/E/F  95  85  82  89  komut -150/1000  yon    +36 rota    +36 hata   +0  rota  4729 mm
    +287 ms SOL      D/C/E/F  98  85  84  85  komut -150/1000  yon    +39 rota    +43 hata   -4  rota  4733 mm
    +297 ms SOL      D/C/E/F  97  84  83  88  komut -150/1000  yon    +42 rota    +49 hata   -6  rota  4736 mm
    +307 ms SOL      D/C/E/F  97  84  83  85  komut -150/1000  yon    +45 rota    +49 hata   -4  rota  4736 mm
    +318 ms SOL      D/C/E/F  96  85  83  86  komut -150/1000  yon    +49 rota    +48 hata   +1  rota  4736 mm
    +328 ms SOL      D/C/E/F  93  84  83  89  komut -150/1000  yon    +51 rota    +49 hata   +2  rota  4736 mm
    +338 ms SOL      D/C/E/F  31  86  82  88  komut -150/1000  yon    +55 rota    +52 hata   +3  rota  4738 mm
    +349 ms SOL      D/C/E/F   0  85  83  88  komut -150/1000  yon    +58 rota    +59 hata   -2  rota  4742 mm
    +360 ms SOL      D/C/E/F   0  82  83  88  komut -150/1000  yon    +61 rota    +62 hata   -1  rota  4744 mm
    +370 ms SOL      D/C/E/F  33  85  82  89  komut -150/1000  yon    +64 rota    +63 hata   +1  rota  4744 mm
    +380 ms SOL      D/C/E/F  82  83  83  89  komut -150/1000  yon    +67 rota    +66 hata   +1  rota  4746 mm
    +390 ms SOL      D/C/E/F  98  72  82  89  komut -150/1000  yon    +70 rota    +71 hata   -1  rota  4750 mm
    +398 ms SOL      D/C/E/F  97  33  84  89  komut -150/1000  yon    +72 rota    +75 hata   -3  rota  4752 mm
    +408 ms SOL_BIT  D/C/E/F  96   2  85  85  komut 1000/   0  yon    +76 rota    +74 hata   +2  rota  4752 mm
    +418 ms T        D/C/E/F  94   1  81  84  komut 1000/   0  yon    +79 rota    +76 hata   +3  rota  4753 mm
    +428 ms T        D/C/E/F  95  26  80  84  komut 1000/   0  yon    +81 rota    +80 hata   +1  rota  4757 mm
    +438 ms T        D/C/E/F  95  70  80  85  komut 1000/   0  yon    +84 rota    +84 hata   -0  rota  4761 mm
    +450 ms T        D/C/E/F  95  87  64  86  komut 1000/   0  yon    +86 rota    +87 hata   -0  rota  4765 mm
```

### 2. TERS_DONUS  (21.36 - 21.58 sn)
Yer: rota 11031 mm: onceki eleman 19 L90S (103 mm geride), sonraki 18 R90S (237 mm ileride)
- robot SAG dondu (-33 derece, 221 ms); burada beklenen eleman 19 L90S (+91 derece)
- donusu tetikleyen okuma D/C/E/F = 94/94/93/15
- olaydan once cizgi: -96 ms robotun SAGINDA 12 mm, -84 ms robotun SAGINDA 19 mm, -28 ms robotun SAGINDA 36 mm, -16 ms robotun SAGINDA 36 mm, -4 ms robotun SAGINDA 36 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -107 ms T        D/C/E/F  93  90  28  85  komut 1000/ 647  yon   +747 rota   +721 hata  +26  rota 10971 mm
     -96 ms T        D/C/E/F  91  90  57  90  komut 1000/ 842  yon   +748 rota   +721 hata  +27  rota 10977 mm
     -84 ms T        D/C/E/F 100  91  78  85  komut  970/ 989  yon   +748 rota   +721 hata  +27  rota 10982 mm
     -73 ms T        D/C/E/F  93  91  92  94  komut  949/1000  yon   +748 rota   +721 hata  +27  rota 10986 mm
     -61 ms T        D/C/E/F  97  92  90  83  komut  911/1000  yon   +747 rota   +721 hata  +27  rota 10994 mm
     -51 ms T        D/C/E/F  90  91  92  89  komut  941/1000  yon   +747 rota   +721 hata  +26  rota 10998 mm
     -39 ms T        D/C/E/F 100  95  91  84  komut  975/1000  yon   +746 rota   +721 hata  +26  rota 11006 mm
     -28 ms T        D/C/E/F  97  95  95  74  komut 1000/ 969  yon   +746 rota   +721 hata  +25  rota 11014 mm
     -16 ms T        D/C/E/F 100  93  92  55  komut 1000/ 916  yon   +746 rota   +721 hata  +25  rota 11020 mm
      -4 ms T        D/C/E/F  94  94  93  38  komut 1000/ 906  yon   +746 rota   +721 hata  +25  rota 11028 mm
      +0 ms SAG_BAS  D/C/E/F  94  94  93  15  komut 1000/-1000  yon   +746 rota   +721 hata  +25  rota 11031 mm
     +11 ms SAG      D/C/E/F  97  95  94   2  komut 1000/-1000  yon   +746 rota   +721 hata  +25  rota 11038 mm
     +21 ms SAG      D/C/E/F  95  93  98   0  komut 1000/-1000  yon   +746 rota   +721 hata  +25  rota 11044 mm
     +31 ms SAG      D/C/E/F  93  91  96   0  komut 1000/-1000  yon   +745 rota   +721 hata  +25  rota 11051 mm
     +41 ms SAG      D/C/E/F  95  90  97   0  komut 1000/-1000  yon   +745 rota   +721 hata  +24  rota 11056 mm
     +52 ms SAG      D/C/E/F  98  91  98   7  komut 1000/-150  yon   +744 rota   +721 hata  +23  rota 11059 mm
     +63 ms SAG      D/C/E/F  93  89  97  20  komut 1000/-150  yon   +743 rota   +721 hata  +22  rota 11063 mm
     +73 ms SAG      D/C/E/F 100  90  97  16  komut 1000/-150  yon   +742 rota   +720 hata  +22  rota 11065 mm
     +83 ms SAG      D/C/E/F  96  87  99  16  komut 1000/-150  yon   +741 rota   +720 hata  +21  rota 11068 mm
     +94 ms SAG      D/C/E/F  94  86  97  12  komut 1000/-150  yon   +739 rota   +721 hata  +18  rota 11075 mm
    +104 ms SAG      D/C/E/F  96  87  95   0  komut 1000/-150  yon   +738 rota   +721 hata  +17  rota 11078 mm
    +114 ms SAG      D/C/E/F  95  84  94   0  komut 1000/-150  yon   +736 rota   +721 hata  +15  rota 11082 mm
    +124 ms SAG      D/C/E/F  93  81  91   0  komut 1000/-150  yon   +734 rota   +721 hata  +13  rota 11086 mm
    +134 ms SAG      D/C/E/F  92  82  93   3  komut 1000/-150  yon   +732 rota   +721 hata  +11  rota 11090 mm
    +144 ms SAG      D/C/E/F  97  80  88  23  komut 1000/-150  yon   +730 rota   +720 hata  +10  rota 11093 mm
    +154 ms SAG      D/C/E/F  92  80  82  74  komut 1000/-150  yon   +728 rota   +721 hata   +7  rota 11099 mm
    +165 ms SAG      D/C/E/F  96  83  87  94  komut 1000/-150  yon   +726 rota   +721 hata   +5  rota 11103 mm
    +176 ms SAG      D/C/E/F  93  81  82  88  komut 1000/-150  yon   +723 rota   +720 hata   +3  rota 11106 mm
    +186 ms SAG      D/C/E/F  92  81  86  99  komut 1000/-150  yon   +721 rota   +721 hata   +0  rota 11112 mm
    +197 ms SAG      D/C/E/F  98  84  70  92  komut 1000/-150  yon   +719 rota   +720 hata   -2  rota 11118 mm
    +207 ms SAG      D/C/E/F  91  80  41  91  komut 1000/-150  yon   +717 rota   +721 hata   -4  rota 11126 mm
    +209 ms SAG      D/C/E/F  91  80  41  91  komut 1000/-150  yon   +717 rota   +721 hata   -4  rota 11126 mm
    +221 ms SAG_BIT  D/C/E/F  93  81   7  86  komut    0/1000  yon   +713 rota   +721 hata   -7  rota 11133 mm
    +233 ms T        D/C/E/F  86  80   4  96  komut    0/1000  yon   +710 rota   +721 hata  -11  rota 11139 mm
    +243 ms T        D/C/E/F  92  83  36  94  komut    0/1000  yon   +708 rota   +721 hata  -13  rota 11143 mm
    +253 ms T        D/C/E/F  89  80  74  92  komut    0/1000  yon   +707 rota   +720 hata  -14  rota 11145 mm
    +264 ms T        D/C/E/F  93  73  83  96  komut    0/1000  yon   +705 rota   +721 hata  -16  rota 11151 mm
```

### 3. TERS_DONUS + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (23.55 - 26.10 sn)
Yer: rota 12027 mm: onceki eleman 16 L90S (123 mm geride), sonraki 15 L90S (125 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -89 derece farkli
- geri girdigi yer: rota 12496 mm, eleman 15 L90S'den 268 mm sonra (robot arada 136 mm yol gitti)
- robot SAG dondu (-100 derece, 511 ms); burada beklenen eleman 15 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 96/85/86/26
- olaydan once cizgi: -60 ms robotun SAGINDA 10 mm, -48 ms robotun SAGINDA 3 mm, -34 ms robotun SAGINDA 6 mm, -21 ms robotun SAGINDA 17 mm, -9 ms robotun SAGINDA 29 mm
- olaydan onceki 10 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -118 ms T        D/C/E/F  89  80  80  93  komut  914/1000  yon   +743 rota   +722 hata  +21  rota 11952 mm
    -107 ms T        D/C/E/F  90  80  80  91  komut  875/1000  yon   +742 rota   +722 hata  +20  rota 11955 mm
     -97 ms T        D/C/E/F  92  80  82  87  komut  905/1000  yon   +741 rota   +722 hata  +20  rota 11962 mm
     -85 ms T        D/C/E/F 100  80  78  83  komut  935/1000  yon   +741 rota   +722 hata  +19  rota 11969 mm
     -73 ms T        D/C/E/F  95  79  81  88  komut  954/1000  yon   +741 rota   +722 hata  +19  rota 11977 mm
     -60 ms T        D/C/E/F  96  79  78  82  komut  980/1000  yon   +740 rota   +722 hata  +18  rota 11984 mm
     -48 ms T        D/C/E/F  95  80  80  88  komut  995/1000  yon   +740 rota   +722 hata  +18  rota 11994 mm
     -34 ms T        D/C/E/F  95  82  82  87  komut 1000/ 999  yon   +740 rota   +722 hata  +18  rota 12001 mm
     -21 ms T        D/C/E/F  93  84  83  79  komut 1000/ 972  yon   +740 rota   +722 hata  +18  rota 12011 mm
      -9 ms T        D/C/E/F  93  85  83  45  komut 1000/ 898  yon   +740 rota   +722 hata  +18  rota 12021 mm
      +0 ms SAG_BAS  D/C/E/F  96  85  86  26  komut 1000/-1000  yon   +740 rota   +722 hata  +19  rota 12027 mm
     +11 ms SAG      D/C/E/F  92  88  85   9  komut 1000/-1000  yon   +740 rota   +722 hata  +18  rota 12036 mm
     +21 ms SAG      D/C/E/F  91  88  89   0  komut 1000/-1000  yon   +740 rota   +722 hata  +18  rota 12043 mm
     +31 ms SAG      D/C/E/F  90  89  90   0  komut 1000/-1000  yon   +740 rota   +722 hata  +18  rota 12049 mm
     +41 ms SAG      D/C/E/F  90  87  92   0  komut 1000/-1000  yon   +739 rota   +722 hata  +18  rota 12053 mm
     +51 ms SAG      D/C/E/F  96  91  93   0  komut 1000/-150  yon   +739 rota   +722 hata  +17  rota 12056 mm
     +62 ms SAG      D/C/E/F  92  92  95   0  komut 1000/-150  yon   +738 rota   +722 hata  +17  rota 12059 mm
     +72 ms SAG      D/C/E/F  94  96  96   0  komut 1000/-150  yon   +737 rota   +722 hata  +16  rota 12063 mm
     +83 ms SAG      D/C/E/F  90  92  91   0  komut 1000/-150  yon   +736 rota   +722 hata  +15  rota 12066 mm
     +93 ms SAG      D/C/E/F  87  88  40  11  komut 1000/-150  yon   +735 rota   +722 hata  +13  rota 12071 mm
    +104 ms SAG      D/C/E/F  35  43   0  49  komut 1000/-150  yon   +734 rota   +722 hata  +12  rota 12075 mm
    +114 ms SAG      D/C/E/F   0   0   2  85  komut 1000/-150  yon   +732 rota   +721 hata  +11  rota 12078 mm
    +124 ms SAG      D/C/E/F  36  12  43  91  komut 1000/-150  yon   +730 rota   +722 hata   +9  rota 12083 mm
    +134 ms SAG      D/C/E/F  95  63  87  90  komut 1000/-150  yon   +729 rota   +722 hata   +7  rota 12087 mm
    +145 ms SAG      D/C/E/F  94  92  92  92  komut 1000/-150  yon   +727 rota   +721 hata   +5  rota 12093 mm
    +155 ms SAG      D/C/E/F  95  96  97  95  komut 1000/-150  yon   +725 rota   +722 hata   +3  rota 12098 mm
    +165 ms SAG      D/C/E/F 100  96  93  84  komut 1000/-150  yon   +723 rota   +721 hata   +2  rota 12101 mm
    +176 ms SAG      D/C/E/F  92  92  94  94  komut 1000/-150  yon   +721 rota   +721 hata   -0  rota 12106 mm
    +186 ms SAG      D/C/E/F  95  93  94  86  komut 1000/-150  yon   +719 rota   +721 hata   -2  rota 12111 mm
    +196 ms SAG      D/C/E/F  96  91  92  90  komut 1000/-150  yon   +717 rota   +721 hata   -4  rota 12114 mm
    +207 ms SAG      D/C/E/F 100  92  94  93  komut 1000/-150  yon   +715 rota   +721 hata   -7  rota 12119 mm
    +218 ms SAG      D/C/E/F  94  90  93  87  komut 1000/-150  yon   +712 rota   +720 hata   -8  rota 12121 mm
    +242 ms SAG      D/C/E/F  96  85  91  89  komut 1000/-150  yon   +710 rota   +720 hata  -10  rota 12124 mm
    +252 ms SAG      D/C/E/F  91  84  91  99  komut 1000/-150  yon   +705 rota   +721 hata  -15  rota 12136 mm
    +262 ms SAG      D/C/E/F  98  83  89  88  komut 1000/-150  yon   +703 rota   +720 hata  -17  rota 12140 mm
    +273 ms SAG      D/C/E/F  95  80  87  93  komut 1000/-150  yon   +701 rota   +721 hata  -20  rota 12145 mm
    +284 ms SAG      D/C/E/F  95  81  86  96  komut 1000/-150  yon   +698 rota   +721 hata  -23  rota 12149 mm
    +294 ms SAG      D/C/E/F  87  80  87  88  komut 1000/-150  yon   +696 rota   +722 hata  -26  rota 12153 mm
    +305 ms SAG      D/C/E/F  94  79  87 100  komut 1000/-150  yon   +694 rota   +723 hata  -30  rota 12158 mm
    +315 ms SAG      D/C/E/F  92  81  83  88  komut 1000/-150  yon   +691 rota   +722 hata  -31  rota 12166 mm
    +326 ms SAG      D/C/E/F  92  80  86  90  komut 1000/-150  yon   +689 rota   +719 hata  -30  rota 12175 mm
    +336 ms SAG      D/C/E/F  96  79  83  92  komut 1000/-150  yon   +686  (ROTADAN KOPUK)
    +346 ms SAG      D/C/E/F  89  81  85  94  komut 1000/-150  yon   +684  (ROTADAN KOPUK)
    +356 ms SAG      D/C/E/F  97  81  83  87  komut 1000/-150  yon   +681  (ROTADAN KOPUK)
    +367 ms SAG      D/C/E/F  90  83  86  98  komut 1000/-150  yon   +678  (ROTADAN KOPUK)
    +378 ms SAG      D/C/E/F  93  83  84  86  komut 1000/-150  yon   +676  (ROTADAN KOPUK)
    +388 ms SAG      D/C/E/F  89  82  85  98  komut 1000/-150  yon   +673  (ROTADAN KOPUK)
    +398 ms SAG      D/C/E/F  96  84  86  90  komut 1000/-150  yon   +670  (ROTADAN KOPUK)
    +408 ms SAG      D/C/E/F  91  83  85  92  komut 1000/-150  yon   +668  (ROTADAN KOPUK)
    +418 ms SAG      D/C/E/F  96  84  82  95  komut 1000/-150  yon   +665  (ROTADAN KOPUK)
    +428 ms SAG      D/C/E/F  93  86  84  87  komut 1000/-150  yon   +663  (ROTADAN KOPUK)
    +438 ms SAG      D/C/E/F  94  87  84  98  komut 1000/-150  yon   +660  (ROTADAN KOPUK)
    +448 ms SAG      D/C/E/F  96  88  83  88  komut 1000/-150  yon   +657  (ROTADAN KOPUK)
    +459 ms SAG      D/C/E/F  92  89  87  93  komut 1000/-150  yon   +655  (ROTADAN KOPUK)
    +469 ms SAG      D/C/E/F  97  90  87  93  komut 1000/-150  yon   +652  (ROTADAN KOPUK)
    +480 ms SAG      D/C/E/F  94  90  88  89  komut 1000/-150  yon   +649  (ROTADAN KOPUK)
    +490 ms SAG      D/C/E/F  94  93  89  88  komut 1000/-150  yon   +646  (ROTADAN KOPUK)
    +500 ms SAG      D/C/E/F  94  94  87  92  komut 1000/-150  yon   +643  (ROTADAN KOPUK)
    +511 ms SAG_BIT  D/C/E/F  92  93  91  95  komut  480/ 480  yon   +640  (ROTADAN KOPUK)
    +521 ms T        D/C/E/F  94  95  91  89  komut  480/ 480  yon   +637  (ROTADAN KOPUK)
    +531 ms T        D/C/E/F  95  95  91  96  komut  480/ 480  yon   +635  (ROTADAN KOPUK)
    +541 ms T        D/C/E/F  95  97  93  90  komut  480/ 480  yon   +632  (ROTADAN KOPUK)
    +551 ms T        D/C/E/F  95  95  94  94  komut  480/ 480  yon   +630  (ROTADAN KOPUK)
    +561 ms T        D/C/E/F  95  93  94  91  komut  480/ 480  yon   +627  (ROTADAN KOPUK)
    +571 ms T        D/C/E/F  94  92  95  94  komut  480/ 480  yon   +625  (ROTADAN KOPUK)
    +581 ms T        D/C/E/F  97  95  94  90  komut  480/ 480  yon   +624  (ROTADAN KOPUK)
    +592 ms T        D/C/E/F  94  92  94  91  komut  480/ 480  yon   +623  (ROTADAN KOPUK)
    +604 ms T        D/C/E/F  97  93  94  88  komut  480/ 480  yon   +622  (ROTADAN KOPUK)
    +614 ms T        D/C/E/F  96  93  94  88  komut  480/ 480  yon   +622  (ROTADAN KOPUK)
    +625 ms T        D/C/E/F  95  94  95  88  komut  480/ 480  yon   +621  (ROTADAN KOPUK)
    +638 ms T        D/C/E/F  94  92  94  91  komut  480/ 480  yon   +621  (ROTADAN KOPUK)
    +648 ms T        D/C/E/F  95  90  94  91  komut  480/ 480  yon   +621  (ROTADAN KOPUK)
    +658 ms T        D/C/E/F  92  90  93  89  komut  480/ 480  yon   +621  (ROTADAN KOPUK)
    +669 ms T        D/C/E/F  96  89  94  90  komut  480/ 480  yon   +621  (ROTADAN KOPUK)
    +679 ms T        D/C/E/F  95  88  93  90  komut  480/ 480  yon   +621  (ROTADAN KOPUK)
    +689 ms T        D/C/E/F  94  86  93  90  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12471 mm
    +702 ms T        D/C/E/F  95  87  93  89  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12467 mm
    +714 ms T        D/C/E/F  94  87  92  91  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12462 mm
    +724 ms T        D/C/E/F  93  85  90  90  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12459 mm
    +734 ms T        D/C/E/F  94  84  91  93  komut  480/ 480  yon   +621 rota   +631 hata   -9  rota 12455 mm
    +744 ms T        D/C/E/F  94  83  89  91  komut  480/ 480  yon   +621 rota   +631 hata   -9  rota 12452 mm
    +754 ms T        D/C/E/F  94  83  88  92  komut  480/ 480  yon   +621 rota   +631 hata   -9  rota 12448 mm
    +764 ms T        D/C/E/F  95  86  85  91  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12445 mm
    +775 ms T        D/C/E/F  95  84  86  90  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12441 mm
    +785 ms T        D/C/E/F  97  86  84  91  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12438 mm
    +796 ms T        D/C/E/F  95  85  84  91  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12434 mm
    +806 ms T        D/C/E/F  97  85  82  91  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12431 mm
    +816 ms T        D/C/E/F  97  84  83  91  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12427 mm
    +826 ms T        D/C/E/F  96  83  84  91  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12423 mm
    +839 ms T        D/C/E/F  97  85  84  92  komut  480/ 480  yon   +621 rota   +631 hata  -10  rota 12419 mm
    +849 ms T        D/C/E/F  97  83  83  93  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12416 mm
    +859 ms T        D/C/E/F  97  84  85  92  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12412 mm
    +869 ms T        D/C/E/F  96  85  83  92  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12409 mm
    +879 ms T        D/C/E/F  97  86  84  93  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12405 mm
    +892 ms T        D/C/E/F  97  86  85  92  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12401 mm
    +902 ms T        D/C/E/F  94  86  84  92  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12398 mm
    +912 ms T        D/C/E/F  94  87  84  91  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12394 mm
    +922 ms T        D/C/E/F  95  88  86  93  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12391 mm
    +932 ms T        D/C/E/F  96  88  87  93  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12388 mm
    +942 ms T        D/C/E/F  93  89  86  93  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12384 mm
    +952 ms T        D/C/E/F  92  92  88  92  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12381 mm
    +962 ms T        D/C/E/F  93  90  88  92  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12378 mm
    +972 ms T        D/C/E/F  94  92  90  91  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12375 mm
    +982 ms T        D/C/E/F  95  93  91  92  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12371 mm
    +992 ms T        D/C/E/F  95  94  91  92  komut  480/ 480  yon   +621 rota   +632 hata  -11  rota 12368 mm
   +1002 ms T        D/C/E/F  94  94  93  93  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12364 mm
   +1012 ms T        D/C/E/F  94  92  94  92  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12360 mm
   +1022 ms T        D/C/E/F  95  94  96  93  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12357 mm
   +1032 ms T        D/C/E/F  93  94  96  91  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12354 mm
   +1044 ms T        D/C/E/F  93  95  96  93  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12348 mm
   +1054 ms T        D/C/E/F  93  94  96  92  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12345 mm
   +1064 ms T        D/C/E/F  95  94  94  92  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12341 mm
   +1074 ms T        D/C/E/F  96  94  95  92  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12338 mm
   +1084 ms T        D/C/E/F  95  95  96  92  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12334 mm
   +1095 ms T        D/C/E/F  96  95  95  92  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12330 mm
   +1105 ms T        D/C/E/F  96  95  94  93  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12326 mm
   +1115 ms T        D/C/E/F  97  94  96  91  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12323 mm
   +1142 ms T        D/C/E/F  97  92  96  93  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12319 mm
   +1153 ms T        D/C/E/F  97  91  95  91  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12310 mm
   +1163 ms T        D/C/E/F  96  90  94  92  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12306 mm
   +1174 ms T        D/C/E/F  96  89  92  91  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12303 mm
   +1184 ms T        D/C/E/F  97  88  93  93  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12299 mm
   +1194 ms T        D/C/E/F  96  87  92  92  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12296 mm
   +1204 ms T        D/C/E/F  97  87  89  92  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12291 mm
   +1214 ms T        D/C/E/F  96  86  89  92  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12288 mm
   +1227 ms T        D/C/E/F  96  83  89  92  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12285 mm
   +1239 ms T        D/C/E/F  95  85  88  92  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12278 mm
   +1249 ms T        D/C/E/F  94  84  87  91  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12275 mm
   +1259 ms T        D/C/E/F  95  82  87  92  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12272 mm
   +1271 ms T        D/C/E/F  96  82  85  91  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12268 mm
   +1282 ms T        D/C/E/F  92  81  86  91  komut  480/ 480  yon   +621 rota   +632 hata  -12  rota 12264 mm
   +1295 ms T        D/C/E/F  64  81  86  90  komut  480/ 480  yon   +620 rota   +632 hata  -12  rota 12260 mm
   +1308 ms SAG_BAS  D/C/E/F  35  80  84  90  komut -380/ 380  yon   +620 rota   +632 hata  -12  rota 12255 mm
   +1318 ms SAG      D/C/E/F  10  80  82  89  komut -380/ 380  yon   +620 rota   +632 hata  -12  rota 12252 mm
   +1328 ms SAG      D/C/E/F   0  77  85  90  komut -380/ 380  yon   +620 rota   +632 hata  -12  rota 12249 mm
   +1339 ms SAG_BIT  D/C/E/F   1  61  83  89  komut  620/1000  yon   +620 rota   +632 hata  -11  rota 12247 mm
   +1351 ms T        D/C/E/F  39  36  77  89  komut  665/1000  yon   +621 rota   +632 hata  -11  rota 12245 mm
   +1362 ms T        D/C/E/F  60  17  52  68  komut  910/ 969  yon   +621 rota   +632 hata  -11  rota 12242 mm
   +1373 ms T        D/C/E/F  77   2  34  42  komut 1000/ 906  yon   +622 rota   +631 hata  -10  rota 12238 mm
   +1378 ms SAG_BAS  D/C/E/F  77   0   9  15  komut 1000/-1000  yon   +622 rota   +631 hata   -9  rota 12236 mm
   +1388 ms SAG      D/C/E/F  88   2   0   0  komut 1000/-1000  yon   +623 rota   +630 hata   -7  rota 12232 mm
   +1398 ms SAG      D/C/E/F  95  15   0   0  komut 1000/-1000  yon   +624 rota   +629 hata   -5  rota 12229 mm
   +1408 ms SAG      D/C/E/F  87  42  15  26  komut 1000/-1000  yon   +625 rota   +627 hata   -3  rota 12225 mm
   +1418 ms SAG      D/C/E/F  93  66  43  58  komut 1000/-1000  yon   +625 rota   +627 hata   -3  rota 12224 mm
   +1428 ms SAG      D/C/E/F  92  85  73  79  komut 1000/-220  yon   +624 rota   +627 hata   -3  rota 12224 mm
   +1438 ms SAG      D/C/E/F  93  92  90  95  komut 1000/-220  yon   +624 rota   +627 hata   -3  rota 12224 mm
   +1449 ms SAG      D/C/E/F  94  93  90  91  komut 1000/-220  yon   +623 rota   +625 hata   -2  rota 12222 mm
   +1459 ms SAG      D/C/E/F  91  94  94  94  komut 1000/-220  yon   +621 rota   +621 hata   +1  rota 12217 mm
   +1469 ms SAG      D/C/E/F  97  98  95  96  komut 1000/-220  yon   +620 rota   +619 hata   +1  rota 12216 mm
   +1480 ms SAG      D/C/E/F  93  95  92  89  komut 1000/-220  yon   +618 rota   +620 hata   -2  rota 12216 mm
   +1491 ms SAG      D/C/E/F  92  95  96  92  komut 1000/-220  yon   +616 rota   +619 hata   -3  rota 12216 mm
   +1502 ms SAG      D/C/E/F  92  94  96  89  komut 1000/-220  yon   +614 rota   +611 hata   +2  rota 12210 mm
   +1513 ms SAG      D/C/E/F  93  94  97  96  komut 1000/-220  yon   +611 rota   +608 hata   +3  rota 12208 mm
   +1524 ms SAG      D/C/E/F  94  94  94  85  komut 1000/-220  yon   +609 rota   +608 hata   +1  rota 12208 mm
   +1535 ms SAG      D/C/E/F  89  93  97  98  komut 1000/-220  yon   +606 rota   +608 hata   -2  rota 12208 mm
   +1546 ms SAG      D/C/E/F  97  95  94  88  komut 1000/-220  yon   +604 rota   +607 hata   -4  rota 12208 mm
   +1557 ms SAG      D/C/E/F  89  93  95  90  komut 1000/-220  yon   +601 rota   +606 hata   -5  rota 12206 mm
   +1569 ms SAG      D/C/E/F  94  90  95  65  komut 1000/-220  yon   +598 rota   +600 hata   -3  rota 12203 mm
   +1581 ms SAG      D/C/E/F  88  90  96  48  komut 1000/-220  yon   +595 rota   +596 hata   -1  rota 12201 mm
   +1591 ms SAG      D/C/E/F  96  90  94  22  komut 1000/-220  yon   +592 rota   +594 hata   -2  rota 12200 mm
   +1602 ms SAG      D/C/E/F  89  87  97   2  komut 1000/-220  yon   +590 rota   +595 hata   -5  rota 12200 mm
   +1612 ms SAG      D/C/E/F  95  88  94   0  komut 1000/-220  yon   +587 rota   +588 hata   -1  rota 12196 mm
   +1622 ms SAG      D/C/E/F  89  86  94  11  komut 1000/-220  yon   +584 rota   +582 hata   +2  rota 12193 mm
   +1632 ms SAG      D/C/E/F  90  86  92  40  komut 1000/-220  yon   +581 rota   +580 hata   +2  rota 12192 mm
   +1642 ms SAG      D/C/E/F  93  82  90  71  komut 1000/-220  yon   +579 rota   +581 hata   -2  rota 12192 mm
   +1652 ms SAG      D/C/E/F  87  83  80  97  komut 1000/-220  yon   +576 rota   +578 hata   -2  rota 12191 mm
   +1657 ms SAG      D/C/E/F  93  83  50  93  komut 1000/-220  yon   +575 rota   +575 hata   -0  rota 12189 mm
   +1668 ms SAG_BIT  D/C/E/F  89  78  20  91  komut    0/1000  yon   +571 rota   +568 hata   +3  rota 12185 mm
   +1678 ms T        D/C/E/F  85  78   0  93  komut    0/1000  yon   +568 rota   +566 hata   +2  rota 12184 mm
   +1688 ms T        D/C/E/F  87  79   0  91  komut    0/1000  yon   +565 rota   +566 hata   -0  rota 12184 mm
   +1698 ms T        D/C/E/F  86  79  17  92  komut    0/1000  yon   +563 rota   +565 hata   -2  rota 12183 mm
   +1709 ms T        D/C/E/F  90  80  46  92  komut    0/1000  yon   +561 rota   +557 hata   +4  rota 12177 mm
   +1722 ms T        D/C/E/F  94  79  67  89  komut  755/ 964  yon   +560 rota   +555 hata   +5  rota 12176 mm
   +1733 ms T        D/C/E/F  88  77  82  92  komut  838/ 961  yon   +559 rota   +555 hata   +4  rota 12176 mm
   +1745 ms T        D/C/E/F  96  79  79  88  komut  991/ 888  yon   +559 rota   +555 hata   +4  rota 12176 mm
   +1756 ms T        D/C/E/F  88  79  82  93  komut 1000/ 949  yon   +559 rota   +555 hata   +4  rota 12176 mm
   +1770 ms T        D/C/E/F  92  83  74  84  komut 1000/ 890  yon   +559 rota   +555 hata   +4  rota 12176 mm
   +1782 ms T        D/C/E/F  90  80  48  87  komut 1000/ 827  yon   +560 rota   +555 hata   +5  rota 12176 mm
   +1794 ms T        D/C/E/F  89  78  26  81  komut 1000/ 758  yon   +560 rota   +555 hata   +5  rota 12176 mm
   +1806 ms T        D/C/E/F  76  72  10  77  komut 1000/ 750  yon   +560 rota   +555 hata   +5  rota 12176 mm
   +1818 ms T        D/C/E/F  84  77   0  86  komut 1000/ 707  yon   +560 rota   +555 hata   +5  rota 12176 mm
   +1828 ms T        D/C/E/F  99  87   0  95  komut 1000/ 722  yon   +560 rota   +555 hata   +4  rota 12176 mm
   +1840 ms T        D/C/E/F  95  87   0  90  komut 1000/ 726  yon   +560 rota   +555 hata   +4  rota 12176 mm
   +1851 ms T        D/C/E/F  91  86   2  89  komut 1000/ 777  yon   +559 rota   +555 hata   +4  rota 12176 mm
   +1863 ms T        D/C/E/F  96  88   7  92  komut 1000/ 804  yon   +559 rota   +555 hata   +3  rota 12176 mm
   +1873 ms T        D/C/E/F  91  87  13  91  komut 1000/ 848  yon   +558 rota   +555 hata   +2  rota 12176 mm
   +1884 ms T        D/C/E/F  93  92  19  94  komut 1000/ 850  yon   +557 rota   +555 hata   +2  rota 12176 mm
   +1895 ms T        D/C/E/F  96  92  29  94  komut 1000/ 907  yon   +556 rota   +551 hata   +5  rota 12171 mm
   +1906 ms T        D/C/E/F  97  94  32  94  komut 1000/ 886  yon   +556 rota   +545 hata  +11  rota 12161 mm
   +1917 ms T        D/C/E/F  95  94  38  92  komut 1000/ 903  yon   +555 rota   +542 hata  +12  rota 12153 mm
   +1929 ms T        D/C/E/F  98  94  42  91  komut 1000/ 901  yon   +554 rota   +541 hata  +13  rota 12146 mm
   +1939 ms T        D/C/E/F  97  93  48  90  komut 1000/ 924  yon   +554 rota   +541 hata  +13  rota 12137 mm
   +1952 ms T        D/C/E/F  96  95  54  91  komut 1000/ 915  yon   +553 rota   +541 hata  +12  rota 12127 mm
   +1963 ms T        D/C/E/F  95  94  71  93  komut  993/1000  yon   +553 rota   +541 hata  +11  rota 12120 mm
   +1973 ms T        D/C/E/F  94  92  78  92  komut  975/1000  yon   +553 rota   +542 hata  +11  rota 12112 mm
   +1984 ms T        D/C/E/F  91  95  86  94  komut  970/1000  yon   +552 rota   +542 hata  +10  rota 12103 mm
   +1996 ms T        D/C/E/F  94  92  91  94  komut  943/1000  yon   +552 rota   +542 hata  +10  rota 12095 mm
   +2015 ms T        D/C/E/F  94  92  91  94  komut  948/1000  yon   +552 rota   +542 hata  +10  rota 12091 mm
   +2025 ms T        D/C/E/F  96  94  98  91  komut  984/1000  yon   +551 rota   +542 hata   +9  rota 12072 mm
   +2038 ms T        D/C/E/F  96  95  99  92  komut 1000/ 994  yon   +551 rota   +542 hata   +9  rota 12063 mm
   +2050 ms T        D/C/E/F  95  93  95  92  komut 1000/ 988  yon   +551 rota   +542 hata   +9  rota 12054 mm
   +2061 ms T        D/C/E/F  95  90  96  92  komut  982/1000  yon   +551 rota   +542 hata   +9  rota 12044 mm
   +2074 ms T        D/C/E/F  93  90  99  92  komut  957/1000  yon   +551 rota   +542 hata   +9  rota 12036 mm
   +2086 ms T        D/C/E/F  92  90  98  89  komut  974/1000  yon   +551 rota   +542 hata   +9  rota 12025 mm
   +2097 ms T        D/C/E/F  92  89  96  69  komut 1000/ 977  yon   +551 rota   +543 hata   +9  rota 12016 mm
   +2109 ms T        D/C/E/F  94  88  93  58  komut 1000/ 926  yon   +551 rota   +543 hata   +9  rota 12007 mm
   +2122 ms T        D/C/E/F  94  86  94  49  komut 1000/ 932  yon   +551 rota   +543 hata   +9  rota 11995 mm
   +2135 ms T        D/C/E/F  93  86  91  36  komut 1000/ 892  yon   +551 rota   +543 hata   +9  rota 11985 mm
   +2140 ms SAG_BAS  D/C/E/F  94  85  91  23  komut 1000/-1000  yon   +551 rota   +543 hata   +9  rota 11981 mm
   +2150 ms SAG      D/C/E/F  91  80  91  12  komut 1000/-1000  yon   +551 rota   +543 hata   +9  rota 11970 mm
   +2161 ms SAG      D/C/E/F  92  83  91   5  komut 1000/-1000  yon   +551 rota   +543 hata   +8  rota 11963 mm
   +2172 ms SAG      D/C/E/F  93  81  89   0  komut 1000/-1000  yon   +551 rota   +543 hata   +8  rota 11956 mm
   +2183 ms SAG      D/C/E/F  95  82  88   0  komut 1000/-1000  yon   +551 rota   +543 hata   +8  rota 11950 mm
   +2193 ms SAG      D/C/E/F  98  83  89   0  komut 1000/-150  yon   +550 rota   +543 hata   +7  rota 11948 mm
   +2204 ms SAG      D/C/E/F  92  82  88   0  komut 1000/-150  yon   +549 rota   +543 hata   +6  rota 11943 mm
   +2214 ms SAG      D/C/E/F  98  85  89   0  komut 1000/-150  yon   +548 rota   +542 hata   +6  rota 11942 mm
   +2226 ms SAG      D/C/E/F  93  83  90   3  komut 1000/-150  yon   +547 rota   +543 hata   +4  rota 11935 mm
   +2236 ms SAG      D/C/E/F  94  82  91  18  komut 1000/-150  yon   +545 rota   +543 hata   +3  rota 11929 mm
   +2247 ms SAG      D/C/E/F  97  84  90  40  komut 1000/-150  yon   +544 rota   +542 hata   +1  rota 11926 mm
   +2258 ms SAG      D/C/E/F  96  82  86  58  komut 1000/-150  yon   +542 rota   +542 hata   -0  rota 11922 mm
   +2269 ms SAG      D/C/E/F  90  82  85  88  komut 1000/-150  yon   +540 rota   +542 hata   -2  rota 11917 mm
   +2280 ms SAG      D/C/E/F 100  85  86  97  komut 1000/-150  yon   +538 rota   +541 hata   -3  rota 11911 mm
   +2291 ms SAG      D/C/E/F  95  83  84  91  komut 1000/-150  yon   +536 rota   +540 hata   -4  rota 11905 mm
   +2302 ms SAG      D/C/E/F  96  84  80  91  komut 1000/-150  yon   +533 rota   +537 hata   -4  rota 11902 mm
   +2313 ms SAG      D/C/E/F  93  86  59 100  komut 1000/-150  yon   +531 rota   +533 hata   -3  rota 11897 mm
   +2318 ms SAG      D/C/E/F  93  87  16 100  komut 1000/-150  yon   +530 rota   +531 hata   -1  rota 11894 mm
   +2329 ms SAG_BIT  D/C/E/F  95  87   0  93  komut    0/1000  yon   +527 rota   +527 hata   -0  rota 11892 mm
   +2339 ms T        D/C/E/F  92  88   4  95  komut    0/1000  yon   +525 rota   +523 hata   +2  rota 11888 mm
   +2352 ms T        D/C/E/F  87  86  39  91  komut    0/1000  yon   +522 rota   +523 hata   -1  rota 11888 mm
   +2362 ms T        D/C/E/F  87  84  77  97  komut    0/1000  yon   +520 rota   +523 hata   -3  rota 11888 mm
   +2372 ms T        D/C/E/F  71  74  89  90  komut  698/1000  yon   +519 rota   +522 hata   -4  rota 11888 mm
   +2384 ms T        D/C/E/F  70  29  90  90  komut  604/1000  yon   +519 rota   +523 hata   -4  rota 11888 mm
   +2398 ms T        D/C/E/F  63  20  91  90  komut  685/1000  yon   +519 rota   +523 hata   -4  rota 11888 mm
   +2409 ms T        D/C/E/F  61  14  91  86  komut  720/1000  yon   +520 rota   +523 hata   -3  rota 11888 mm
   +2422 ms T        D/C/E/F  53   6  88  81  komut  753/1000  yon   +520 rota   +523 hata   -3  rota 11888 mm
   +2432 ms T        D/C/E/F  46   4  83  67  komut  776/1000  yon   +521 rota   +523 hata   -2  rota 11888 mm
   +2444 ms SAG_BAS  D/C/E/F  35   0  44  29  komut 1000/-1000  yon   +522 rota   +523 hata   -1  rota 11888 mm
   +2449 ms SAG_BIT  D/C/E/F  35   0  44  29  komut  840/ 840  yon   +522 rota   +523 hata   -1  rota 11888 mm
   +2460 ms T        D/C/E/F  44   0  26  13  komut  927/1000  yon   +522 rota   +523 hata   -1  rota 11888 mm
   +2471 ms K        D/C/E/F  24   0   6   0  komut  840/ 840  yon   +522 rota   +523 hata   -1  rota 11888 mm
   +2483 ms K        D/C/E/F   0   0   1   0  komut  840/ 840  yon   +521 rota   +523 hata   -2  rota 11888 mm
   +2494 ms K        D/C/E/F   0   0   0   0  komut  840/ 840  yon   +520 rota   +523 hata   -3  rota 11888 mm
   +2505 ms K        D/C/E/F   1   2   0   0  komut  840/ 840  yon   +519 rota   +523 hata   -4  rota 11888 mm
   +2515 ms K        D/C/E/F   4   7   0   0  komut  840/ 840  yon   +518 rota   +517 hata   +1  rota 11884 mm
   +2527 ms T        D/C/E/F  10  16   0   0  komut  917/1000  yon   +516 rota   +510 hata   +6  rota 11880 mm
   +2538 ms T        D/C/E/F  18  29   0   0  komut  898/1000  yon   +515 rota   +510 hata   +4  rota 11880 mm
   +2551 ms T        D/C/E/F  42  35   0   0  komut  969/1000  yon   +512 rota   +510 hata   +2  rota 11880 mm
   +2563 ms T        D/C/E/F  37  30   0   0  komut  975/1000  yon   +510 rota   +510 hata   +1  rota 11880 mm
   +2568 ms DUR      D/C/E/F  37  30   0   0  komut    0/   0  yon   +510 rota   +510 hata   -0  rota 11880 mm
```

## Kavsaklar
- eleman 27 X, 15.3 sn: K algisi yok, donus -, yon degisimi -13 -> duz gecti
- eleman 23 X, 17.9 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +4 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 22.4 sn: K algisi yok, donus [('SOL', 1)], yon degisimi +11 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  624 | 31.2 /  8.6 |  3.3 | 5 |  60% | 1
 8 R90C  ->  7 L90C  |  428 |  765 |  9.0 /  2.5 |  5.1 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  749 |  6.7 /  1.8 |  0.0 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  557 | 14.2 /  4.2 |  0.0 | 0 |  36% | 1
 1 L90S  -> 34 L90S  |  616 |  773 |  9.6 /  3.4 |  0.0 | 0 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  761 |  3.5 /  1.1 |  0.0 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  588 | 10.3 /  2.7 |  7.5 | 1 |  45% | 1
31 L90S  -> 30 R90S  |  316 |  704 |  4.0 /  1.3 | 14.0 | 2 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  479 | 35.8 / 12.9 |  5.1 | 0 |  45% | 1
28 L90S  -> 27 X     |  344 |  597 | 19.5 /  5.6 |  4.6 | 0 |  51% | 2
24 L90C  -> 23 X     |  280 |  693 | 11.7 /  3.7 |  6.7 | 0 |  95% | 1
23 X     -> 22 R90C  |  452 |  806 |  2.1 /  0.5 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  772 |  8.4 /  3.0 |  0.0 | 0 |  96% | 1
19 L90S  -> 18 R90S  |  340 |  465 | 43.1 / 16.4 |  4.9 | 1 |  47% | 1
17 X     -> 16 L90S  |  292 |  779 |  4.5 /  1.6 |  6.2 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.33 | SOL |  +93 |  435 | 10 L90C (-31) | kose | 7/41/92/83
  2.19 | SAG |  -21 |  175 | - | duzeltme | 95/96/92/34
  2.74 | SAG |  -82 |  363 | 9 R90C (+8) | kose | 86/91/44/13
  3.45 | SAG |  -91 |  408 | 8 R90C (-28) | kose | 85/82/56/14
  4.67 | SOL |  +78 |  345 | 7 L90C (-24) | kose | 30/73/93/89
  5.82 | SOL |  +86 |  387 | 5 L90C (-13) | kose | 11/37/82/90
  6.53 | SOL |  +57 |  292 | 4 L60S (-42) | kose | 14/12/87/89
  7.34 | SAG |  -60 |  315 | 3 R60S (-36) | kose | 92/86/88/2
  8.02 | SAG |  -97 |  435 | 2 R90S (-34) | kose | 97/64/77/26
  8.68 | SOL |  +90 |  408 | 2 R90S (+195) | TERS | 25/93/90/92
  9.93 | SOL | +140 |  593 | 34 L90S (-27) | kose | 0/59/73/90
 10.98 | SAG | -104 |  466 | 32 R90S (-14) | kose | 93/91/90/32
 11.67 | SOL |  +24 |  187 | 32 R90S (+214) | ters_kipirti | 28/88/93/91
 12.00 | SOL |  +67 |  333 | 31 L90S (+32) | kose | 29/45/32/77
 12.70 | SAG | -111 |  501 | 30 R90S (-54) | kose | 93/64/82/6
 13.41 | SOL |  +27 |  208 | 30 R90S (+210) | ters_kipirti | 27/95/100/94
 13.87 | SOL |  +34 |  218 | 29 L45S (+28) | kose | 15/93/99/87
 14.41 | SOL |  +94 |  418 | 28 L90S (+0) | kose | 23/83/80/88
 15.07 | SAG |   -0 |   37 | 28 L90S (+220) | ters_kipirti | 94/82/57/30
 15.21 | SAG |  -18 |  147 | 27 X (-113) | kavsakta | 92/95/96/18
 15.76 | SOL |  +84 |  382 | 26 L90C (-26) | kose | 0/75/79/88
 16.49 | SOL |  +79 |  352 | 25 L90C (-21) | kose | 1/60/84/91
 17.19 | SOL |  +73 |  326 | 24 L90C (-18) | kose | 4/93/94/89
 17.93 | SOL |   +0 |    4 | 23 X (-68) | kavsakta | 1/22/61/48
 18.39 | SAG |  -87 |  390 | 22 R90C (-26) | kose | 91/81/57/5
 19.06 | SOL |  +78 |  355 | 21 L90C (-12) | kose | 14/60/95/91
 19.65 | SOL |  +79 |  364 | 20 L90C (-26) | kose | 26/66/85/91
 20.70 | SOL | +104 |  484 | 19 L90S (-77) | kose | 0/63/82/89
 21.36 | SAG |  -33 |  221 | 19 L90S (+175) | TERS | 94/94/93/15
 21.78 | SAG |  -82 |  391 | 18 R90S (-31) | kose | 92/30/61/23
 22.38 | SOL |   +1 |   25 | 17 X (-88) | kavsakta | 9/25/95/91
 22.89 | SOL |  +98 |  447 | 16 L90S (-32) | kose | 0/57/85/88
 23.55 | SAG | -100 |  511 | 15 L90S (-125) | TERS | 96/85/86/26
 24.86 | SAG |   +0 |   31 | 15 L90S (+103) | ters_kipirti | 35/80/84/90
 24.93 | SAG |  -51 |  290 | 15 L90S (+84) | TERS | 77/0/9/15
 25.69 | SAG |  -24 |  189 | 16 L90S (+149) | ters_kipirti | 94/85/91/23
 26.00 | SAG |   +0 |    5 | 16 L90S (+56) | ters_kipirti | 35/0/44/29

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 37 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.33 | Sol | 7 | 41 | Keskin | S viraj sonu |
| 2 | 2.19 | Sağ | 34 | 92 | Yay | S viraj sonu ile S viraj 2 arası |
| 3 | 2.74 | Sağ | 13 | 44 | Keskin | S viraj 2 |
| 4 | 3.45 | Sağ | 14 | 56 | Yay | S viraj 1 |
| 5 | 4.67 | Sol | 30 | 73 | Yay | kesikli bölümün alt köşesi |
| 6 | 5.82 | Sol | 11 | 37 | Keskin | sağ üst yuvarlak köşe |
| 7 | 6.53 | Sol | 14 | 12 | Keskin | çapraz sonu |
| 8 | 7.34 | Sağ | 2 | 88 | Yay | çapraz başlangıcı |
| 9 | 8.02 | Sağ | 26 | 77 | Yay | iç basamak |
| 10 | 8.68 | Sol | 25 | 93 | Yay | iç basamak |
| 11 | 9.93 | Sol | 0 | 59 | Yay | sol üst köşe (bitişten önce) |
| 12 | 10.98 | Sağ | 32 | 90 | Yay | zikzak 3. köşe |
| 13 | 11.67 | Sol | 28 | 88 | Yay | zikzak 3. köşe |
| 14 | 12.00 | Sol | 29 | 45 | Keskin | zikzak 2. köşe |
| 15 | 12.70 | Sağ | 6 | 82 | Yay | zikzak 1. köşe |
| 16 | 13.41 | Sol | 27 | 95 | Yay | zikzak 1. köşe |
| 17 | 13.87 | Sol | 15 | 93 | Yay | zikzak girişi |
| 18 | 14.41 | Sol | 23 | 83 | Yay | sol kenar köşesi |
| 19 | 15.07 | Sağ | 30 | 57 | Yay | sol kenar köşesi |
| 20 | 15.21 | Sağ | 18 | 96 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 21 | 15.76 | Sol | 0 | 75 | Yay | yuvarlak kare 3. köşe |
| 22 | 16.49 | Sol | 1 | 60 | Yay | yuvarlak kare 2. köşe |
| 23 | 17.19 | Sol | 4 | 93 | Yay | yuvarlak kare 1. köşe |
| 24 | 17.93 | Sol | 1 | 22 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 25 | 18.39 | Sağ | 5 | 57 | Yay | yuvarlak kare girişi |
| 26 | 19.06 | Sol | 14 | 60 | Yay | sol alt yuvarlak köşe 2 |
| 27 | 19.65 | Sol | 26 | 66 | Yay | sol alt yuvarlak köşe |
| 28 | 20.70 | Sol | 0 | 63 | Yay | alt basamak |
| 29 | 21.36 | Sağ | 15 | 93 | Yay | alt basamak |
| 30 | 21.78 | Sağ | 23 | 61 | Yay | kare çıkışı |
| 31 | 22.38 | Sol | 9 | 25 | Keskin | sağ kare kavşağı (2. geçiş) |
| 32 | 22.89 | Sol | 0 | 57 | Yay | sağ kare 3. köşe |
| 33 | 23.55 | Sağ | 26 | 86 | Yay | sağ kare 2. köşe |
| 34 | 24.86 | Sağ | 90 | 84 | Yay | sağ kare 2. köşe |
| 35 | 24.93 | Sağ | 15 | 9 | Keskin | sağ kare 2. köşe |
| 36 | 25.69 | Sağ | 23 | 91 | Yay | sağ kare 3. köşe |
| 37 | 26.00 | Sağ | 29 | 44 | Keskin | sağ kare 3. köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.16 | Sağ | 39 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.08 | 0.16 | Sol | 41 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.26 | 1.26 | Sol | 62 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.28 | 1.29 | Sol | 58 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.29 | 1.29 | Sağ | 51 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.32 | 1.32 | Sol | 53 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.35 | 1.36 | Sol | 34 | altı | S viraj sonu | Yeni dönüş yok |
| 1.69 | 1.70 | Sol | 16 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.72 | 1.72 | Sol | 29 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.77 | 1.77 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.16 | 2.30 | Sağ | 20 | altı | S viraj sonu ile S viraj 2 arası | 2.19 sn dönüş başladı (okuma 34), 21° / 175 ms |
| 2.41 | 2.44 | Sol | 51 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.46 | 2.52 | Sol | 62 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.69 | 2.69 | Sağ | 73 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.74 | 2.74 | Sağ | 13 | altı | S viraj 2 | 2.74 sn dönüş başladı (okuma 13), 82° / 363 ms |
| 2.77 | 2.77 | Sağ | 40 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.77 | 2.81 | Sol | 61 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.04 | 3.04 | Sağ | 49 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.07 | 3.07 | Sağ | 41 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.39 | 3.40 | Sağ | 59 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.44 | 3.45 | Sağ | 14 | altı | S viraj 1 | 3.45 sn dönüş başladı (okuma 14), 91° / 408 ms |
| 3.47 | 3.47 | Sağ | 34 | altı | S viraj 1 | Yeni dönüş yok |
| 3.78 | 3.78 | Sağ | 25 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.80 | 3.81 | Sağ | 9 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.67 | 4.67 | Sol | 30 | altı | kesikli bölümün alt köşesi | 4.67 sn dönüş başladı (okuma 30), 78° / 345 ms |
| 4.94 | 4.95 | Sol | 27 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.97 | 4.98 | Sol | 8 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.76 | 5.76 | Sol | 73 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.82 | 5.82 | Sol | 11 | altı | sağ üst yuvarlak köşe | 5.82 sn dönüş başladı (okuma 11), 86° / 387 ms |
| 5.84 | 5.84 | Sol | 49 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.14 | 6.15 | Sol | 20 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.17 | 6.17 | Sol | 17 | altı | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 6.53 | 6.53 | Sol | 14 | altı | çapraz sonu | 6.53 sn dönüş başladı (okuma 14), 57° / 292 ms, keskin köşe |
| 6.56 | 6.57 | Sol | 22 | altı | çapraz sonu | Yeni dönüş yok |
| 6.75 | 6.75 | Sol | 17 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.79 | 6.79 | Sol | 42 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.33 | 7.33 | Sağ | 36 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.36 | 7.37 | Sağ | 26 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.58 | 7.58 | Sağ | 21 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.61 | 7.62 | Sağ | 34 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.02 | 8.02 | Sağ | 26 | altı | iç basamak | 8.02 sn dönüş başladı (okuma 26), 97° / 435 ms, keskin köşe |
| 8.04 | 8.04 | Sağ | 38 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.39 | 8.39 | Sağ | 40 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.41 | 8.41 | Sağ | 8 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.66 | 8.69 | Sol | 11 | altı | iç basamak | 8.68 sn dönüş başladı (okuma 25), 90° / 408 ms, keskin köşe |
| 8.76 | 8.77 | Sol | 37 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.02 | 9.02 | Sol | 31 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.05 | 9.05 | Sol | 33 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.87 | 9.88 | Sol | 64 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.93 | 9.93 | Sol | 45 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.94 | 9.94 | Sol | 15 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.45 | 10.45 | Sol | 47 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.48 | 10.48 | Sol | 64 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.94 | 11.00 | Sağ | 14 | altı | zikzak 3. köşe | 10.98 sn dönüş başladı (okuma 32), 104° / 466 ms, keskin köşe |
| 11.03 | 11.03 | Sağ | 34 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.36 | 11.37 | Sağ | 14 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.39 | 11.39 | Sağ | 39 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.66 | 11.68 | Sol | 16 | altı | zikzak 3. köşe | 11.67 sn dönüş başladı (okuma 28), 24° / 187 ms, keskin köşe |
| 11.77 | 11.79 | Sol | 9 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.00 | 12.00 | Sol | 29 | altı | zikzak 2. köşe | 12.00 sn dönüş başladı (okuma 29), 67° / 333 ms, keskin köşe |
| 12.03 | 12.04 | Sol | 15 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.27 | 12.27 | Sol | 38 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.30 | 12.30 | Sol | 53 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.63 | 12.65 | Sağ | 63 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.69 | 12.69 | Sağ | 61 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.72 | 12.72 | Sağ | 57 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.12 | 13.16 | Sol | 69 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.13 | 13.13 | Sağ | 48 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.16 | 13.16 | Sağ | 61 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.40 | 13.42 | Sol | 10 | altı | zikzak 1. köşe | 13.41 sn dönüş başladı (okuma 27), 27° / 208 ms, keskin köşe |
| 13.47 | 13.49 | Sol | 12 | altı | zikzak girişi | Yeni dönüş yok |
| 13.53 | 13.54 | Sol | 16 | altı | zikzak girişi | Yeni dönüş yok |
| 13.60 | 13.65 | Sağ | 48 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.61 | 13.63 | Sol | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.65 | 13.72 | Sol | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.86 | 13.87 | Sol | 15 | altı | zikzak girişi | 13.87 sn dönüş başladı (okuma 15), 34° / 218 ms, keskin köşe |
| 13.92 | 14.00 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.04 | 14.04 | Sol | 38 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.36 | 14.37 | Sol | 71 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.41 | 14.41 | Sol | 23 | altı | sol kenar köşesi | 14.41 sn dönüş başladı (okuma 23), 94° / 418 ms, keskin köşe |
| 14.43 | 14.43 | Sol | 45 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.76 | 14.76 | Sol | 21 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.78 | 14.78 | Sol | 40 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.05 | 15.07 | Sağ | 30 | altı | sol kenar köşesi | 15.07 sn dönüş başladı (okuma 30), 0° / 37 ms, keskin köşe |
| 15.10 | 15.11 | Sol | 10 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.13 | 15.13 | Sol | 45 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.20 | 15.26 | Sağ | 9 | altı | yuvarlak kare kavşağı (2. geçiş) | 15.21 sn dönüş başladı (okuma 18), 18° / 147 ms |
| 15.75 | 15.75 | Sol | 38 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 15.77 | 15.78 | Sol | 10 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.07 | 16.07 | Sol | 27 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.09 | 16.09 | Sol | 42 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.49 | 16.49 | Sol | 45 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.50 | 16.51 | Sol | 8 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.55 | 16.55 | Sağ | 67 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.55 | 16.57 | Sol | 71 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.71 | 16.73 | Sol | 66 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.78 | 16.78 | Sol | 43 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.21 | 17.22 | Sol | 19 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.29 | 17.29 | Sağ | 65 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.43 | 17.45 | Sol | 8 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.47 | 17.48 | Sol | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.92 | 17.92 | Sol | 41 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.93 | 17.93 | Sağ | 48 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.94 | 17.94 | Sağ | 24 | altı | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 18.34 | 18.35 | Sağ | 60 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.42 | 18.43 | Sağ | 32 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 18.70 | 18.71 | Sağ | 27 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.74 | 18.74 | Sağ | 47 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.98 | 19.00 | Sol | 66 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.05 | 19.06 | Sol | 14 | altı | sol alt yuvarlak köşe 2 | 19.06 sn dönüş başladı (okuma 14), 78° / 355 ms |
| 19.08 | 19.09 | Sol | 13 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 19.35 | 19.35 | Sol | 48 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.38 | 19.38 | Sol | 21 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.64 | 19.65 | Sol | 26 | altı | sol alt yuvarlak köşe | 19.65 sn dönüş başladı (okuma 26), 79° / 364 ms |
| 19.68 | 19.69 | Sol | 21 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.93 | 19.94 | Sol | 26 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.97 | 19.98 | Sol | 17 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.70 | 20.70 | Sol | 36 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 20.71 | 20.71 | Sol | 24 | altı | alt basamak | Yeni dönüş yok |
| 21.12 | 21.12 | Sol | 59 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.15 | 21.15 | Sol | 62 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 21.33 | 21.36 | Sağ | 15 | altı | alt basamak | 21.36 sn dönüş başladı (okuma 15), 33° / 221 ms, keskin köşe |
| 21.42 | 21.45 | Sağ | 12 | altı | alt basamak sonrası | Yeni dönüş yok |
| 21.50 | 21.51 | Sağ | 23 | altı | alt basamak sonrası | Yeni dönüş yok |
| 21.71 | 21.75 | Sol | 63 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.78 | 21.78 | Sağ | 23 | altı | kare çıkışı | 21.78 sn dönüş başladı (okuma 23), 82° / 391 ms, keskin köşe |
| 21.80 | 21.80 | Sağ | 31 | altı | kare çıkışı | Yeni dönüş yok |
| 22.11 | 22.11 | Sağ | 35 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.13 | 22.14 | Sağ | 18 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.38 | 22.38 | Sol | 9 | altı | sağ kare kavşağı (2. geçiş) | 22.38 sn dönüş başladı (okuma 9), 1° / 25 ms |
| 22.40 | 22.40 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.40 | 22.41 | Sağ | 14 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.43 | 22.43 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.88 | 22.88 | Sol | 43 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 23.27 | 23.27 | Sol | 64 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.30 | 23.30 | Sol | 54 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 23.54 | 23.56 | Sağ | 9 | altı | sağ kare 2. köşe | 23.55 sn dönüş başladı (okuma 26), 100° / 511 ms, keskin köşe |
| 23.64 | 23.66 | Sağ | 11 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 23.66 | 23.66 | Sol | 35 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 23.68 | 23.68 | Sol | 36 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.85 | 24.87 | Sol | 10 | altı | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 24.90 | 24.91 | Sol | 39 | üstü veya eşit | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 24.91 | 24.93 | Sağ | 15 | altı | sağ kare 2. köşe | 24.93 sn dönüş başladı (okuma 15), 51° / 290 ms, keskin köşe |
| 24.96 | 24.97 | Sağ | 26 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.12 | 25.14 | Sağ | 22 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.17 | 25.19 | Sağ | 11 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.65 | 25.70 | Sağ | 12 | altı | sağ kare 3. köşe | 25.69 sn dönüş başladı (okuma 23), 24° / 189 ms, keskin köşe |
| 25.79 | 25.81 | Sağ | 18 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 25.92 | 26.02 | Sol | 24 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Kavşak |
| 25.98 | 26.01 | Sağ | 13 | altı | sağ kare 3. köşe | 26.00 sn dönüş başladı (okuma 29), 0° / 5 ms, keskin köşe |
| 26.08 | 26.12 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.5, 8 R90C 3.5, 7 L90C 4.7, 6 GAP 5.3, 5 L90C 5.8, 4 L60S 6.6, 3 R60S 7.4, 2 R90S 8.1, 1 L90S 8.8, 34 L90S 10.0, 33 L45S 10.4, 32 R90S 11.1, 31 L90S 11.8, 30 R90S 12.8, 29 L45S 13.8, 28 L90S 14.4, 27 X 15.5, 26 L90C 15.8, 25 L90C 16.5, 24 L90C 17.2, 23 X 17.9, 22 R90C 18.4, 21 L90C 19.1, 20 L90C 19.7, 19 L90S 20.8, 18 R90S 21.8, 17 X 22.5, 16 L90S 22.9, 15 L90S 23.8

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v23-kosu1_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v23-kosu1_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v23-kosu1_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v23-kosu1_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v23-kosu1_olay1.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v23-kosu1_olay2.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v23-kosu1_olay3.png
