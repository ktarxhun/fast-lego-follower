# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test13

Kaynak: YOGUN bellek kaydi (2920 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 32.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 93, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 4.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 12072 / 14096 mm ilerledi).
Son durum: DUR. Donus 38 (kose 25, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 7, TERS 2), donuslerde toplam 13.9 sn. Ani teker komut degisimi 145 (4.4/sn).

## Kritik olaylar

### 1. TERS_DONUS  (14.81 - 15.49 sn)
Yer: rota 6456 mm: onceki eleman 31 L90S (100 mm geride), sonraki 30 R90S (216 mm ileride)
- robot SAG dondu (-120 derece, 684 ms); burada beklenen eleman 31 L90S (+91 derece)
- donusu tetikleyen okuma D/C/E/F = 95/85/83/0
- olaydan once cizgi: -65 ms robotun SOLUNDA 3 mm, -53 ms robotun SAGINDA 4 mm, -43 ms robotun SAGINDA 3 mm, -18 ms robotun SAGINDA 12 mm, -5 ms robotun SAGINDA 31 mm
```
    -123 ms T        D/C/E/F  92  88   0 100  komut 1000/ 363  yon   +246 rota   +228 hata  +19  rota  6393 mm
    -112 ms T        D/C/E/F  92  87   0 100  komut 1000/ 645  yon   +247 rota   +228 hata  +19  rota  6397 mm
    -100 ms T        D/C/E/F  86  84  16 100  komut 1000/ 838  yon   +247 rota   +227 hata  +20  rota  6402 mm
     -88 ms T        D/C/E/F  91  87  44 100  komut 1000/ 952  yon   +247 rota   +227 hata  +19  rota  6406 mm
     -77 ms T        D/C/E/F  82  86  54 100  komut  967/1000  yon   +246 rota   +227 hata  +19  rota  6411 mm
     -65 ms T        D/C/E/F  78  83  56 100  komut  914/1000  yon   +246 rota   +227 hata  +18  rota  6418 mm
     -53 ms T        D/C/E/F  86  87  57 100  komut  958/1000  yon   +245 rota   +227 hata  +18  rota  6425 mm
     -43 ms T        D/C/E/F  86  86  60 100  komut  999/1000  yon   +244 rota   +227 hata  +17  rota  6431 mm
     -18 ms T        D/C/E/F  92  87  76  88  komut  970/1000  yon   +244 rota   +227 hata  +17  rota  6435 mm
      -5 ms T        D/C/E/F  96  85  81  34  komut 1000/ 902  yon   +244 rota   +227 hata  +16  rota  6453 mm
      +0 ms SAG_BAS  D/C/E/F  95  85  83   0  komut  880/-1000  yon   +244 rota   +227 hata  +16  rota  6456 mm
     +10 ms SAG      D/C/E/F  96  84  84   0  komut  880/-1000  yon   +243 rota   +227 hata  +16  rota  6462 mm
     +21 ms SAG      D/C/E/F 100  85  86  17  komut  880/-1000  yon   +243 rota   +227 hata  +16  rota  6469 mm
     +31 ms SAG      D/C/E/F 100  90  86  60  komut  880/-1000  yon   +243 rota   +227 hata  +16  rota  6475 mm
     +41 ms SAG      D/C/E/F  98  88  86  80  komut  880/   0  yon   +243 rota   +227 hata  +16  rota  6479 mm
     +53 ms SAG      D/C/E/F 100  94  84  84  komut  880/   0  yon   +243 rota   +227 hata  +15  rota  6481 mm
     +63 ms SAG      D/C/E/F 100  89  88  85  komut  880/   0  yon   +243 rota   +227 hata  +15  rota  6482 mm
     +74 ms SAG      D/C/E/F  91  83  87  83  komut  880/   0  yon   +242 rota   +227 hata  +15  rota  6486 mm
     +85 ms SAG      D/C/E/F 100  87  96  84  komut  880/   0  yon   +242 rota   +228 hata  +14  rota  6491 mm
     +95 ms SAG      D/C/E/F 100  98 100  90  komut  880/   0  yon   +241 rota   +227 hata  +14  rota  6493 mm
    +105 ms SAG      D/C/E/F  97  96 100  86  komut  880/   0  yon   +240 rota   +227 hata  +13  rota  6496 mm
    +115 ms SAG      D/C/E/F  87  90  94  82  komut  880/   0  yon   +240 rota   +228 hata  +12  rota  6501 mm
    +126 ms SAG      D/C/E/F  88  90  96  91  komut  880/   0  yon   +239 rota   +227 hata  +11  rota  6504 mm
    +137 ms SAG      D/C/E/F 100 100 100 100  komut  880/   0  yon   +237 rota   +227 hata  +10  rota  6508 mm
    +147 ms SAG      D/C/E/F  98 100 100  93  komut  880/   0  yon   +236 rota   +227 hata   +9  rota  6511 mm
    +157 ms SAG      D/C/E/F  91  94 100  88  komut  880/   0  yon   +235 rota   +227 hata   +8  rota  6514 mm
    +169 ms SAG      D/C/E/F  93 100 100  95  komut  880/   0  yon   +233 rota   +227 hata   +6  rota  6517 mm
    +180 ms SAG      D/C/E/F 100 100 100 100  komut  880/   0  yon   +232 rota   +227 hata   +5  rota  6519 mm
    +191 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +230 rota   +228 hata   +2  rota  6570 mm
    +201 ms SAG      D/C/E/F 100 100 100  90  komut  880/   0  yon   +229 rota   +228 hata   +1  rota  6590 mm
    +212 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +227 rota   +227 hata   +0  rota  6620 mm
    +223 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +225 rota   +225 hata   -1  rota  6650 mm
    +233 ms SAG      D/C/E/F 100 100 100  91  komut  880/   0  yon   +223 rota   +224 hata   -1  rota  6680 mm
    +246 ms SAG      D/C/E/F 100 100 100  88  komut  880/   0  yon   +221 rota   +222 hata   -1  rota  6684 mm
    +256 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +219 rota   +219 hata   -1  rota  6687 mm
    +266 ms SAG      D/C/E/F 100  99 100  90  komut  880/   0  yon   +217 rota   +217 hata   -0  rota  6690 mm
    +277 ms SAG      D/C/E/F 100  97 100  88  komut  880/   0  yon   +214 rota   +214 hata   +0  rota  6693 mm
    +288 ms SAG      D/C/E/F 100  98 100  86  komut  880/   0  yon   +212 rota   +211 hata   +1  rota  6695 mm
    +299 ms SAG      D/C/E/F 100  97 100  87  komut  880/   0  yon   +210 rota   +210 hata   -0  rota  6696 mm
    +309 ms SAG      D/C/E/F 100  95 100  83  komut  880/   0  yon   +208 rota   +210 hata   -2  rota  6696 mm
    +320 ms SAG      D/C/E/F 100  97 100  81  komut  880/   0  yon   +205 rota   +207 hata   -2  rota  6698 mm
    +330 ms SAG      D/C/E/F 100  99 100  83  komut  880/   0  yon   +203 rota   +203 hata   +1  rota  6701 mm
    +340 ms SAG      D/C/E/F 100 100 100  85  komut  880/   0  yon   +201 rota   +198 hata   +3  rota  6704 mm
    +351 ms SAG      D/C/E/F 100  97  93  81  komut  880/   0  yon   +199 rota   +198 hata   +1  rota  6704 mm
    +361 ms SAG      D/C/E/F 100  95  91  81  komut  880/   0  yon   +197 rota   +198 hata   -1  rota  6704 mm
    +372 ms SAG      D/C/E/F 100  97  94  84  komut  880/   0  yon   +194 rota   +196 hata   -2  rota  6705 mm
    +382 ms SAG      D/C/E/F 100  99  92  90  komut  880/   0  yon   +192 rota   +191 hata   +1  rota  6708 mm
    +392 ms SAG      D/C/E/F 100  97  89  91  komut  880/   0  yon   +189 rota   +185 hata   +4  rota  6711 mm
    +402 ms SAG      D/C/E/F 100  97  88  89  komut  880/   0  yon   +187 rota   +184 hata   +3  rota  6712 mm
    +412 ms SAG      D/C/E/F 100  95  90  91  komut  880/   0  yon   +185 rota   +183 hata   +2  rota  6712 mm
    +423 ms SAG      D/C/E/F 100  94  92  92  komut  880/   0  yon   +182 rota   +183 hata   -1  rota  6712 mm
    +433 ms SAG      D/C/E/F 100  91  94  91  komut  880/   0  yon   +180 rota   +180 hata   +0  rota  6714 mm
    +443 ms SAG      D/C/E/F 100  90 100  92  komut  880/   0  yon   +178 rota   +176 hata   +2  rota  6716 mm
    +453 ms SAG      D/C/E/F 100  92 100  92  komut  880/   0  yon   +176 rota   +171 hata   +5  rota  6719 mm
    +464 ms SAG      D/C/E/F 100  92 100  90  komut  880/   0  yon   +173 rota   +169 hata   +4  rota  6720 mm
    +475 ms SAG      D/C/E/F 100  94 100  89  komut  880/   0  yon   +171 rota   +169 hata   +2  rota  6720 mm
    +485 ms SAG      D/C/E/F  97  99  99  86  komut  880/   0  yon   +168 rota   +169 hata   -1  rota  6720 mm
    +495 ms SAG      D/C/E/F  94 100  96  83  komut  880/   0  yon   +166 rota   +169 hata   -3  rota  6720 mm
    +506 ms SAG      D/C/E/F  94 100  93  82  komut  880/   0  yon   +164 rota   +169 hata   -5  rota  6720 mm
    +517 ms SAG      D/C/E/F  94 100  92  82  komut  880/   0  yon   +161 rota   +166 hata   -5  rota  6722 mm
    +527 ms SAG      D/C/E/F  94 100  88  82  komut  880/   0  yon   +159 rota   +162 hata   -3  rota  6724 mm
    +537 ms SAG      D/C/E/F  96  97  86  81  komut  880/   0  yon   +157 rota   +158 hata   -1  rota  6727 mm
    +547 ms SAG      D/C/E/F 100  92  86  80  komut  880/   0  yon   +155 rota   +154 hata   +1  rota  6730 mm
    +557 ms SAG      D/C/E/F 100  92  89  81  komut  880/   0  yon   +152 rota   +150 hata   +3  rota  6733 mm
    +569 ms SAG      D/C/E/F 100  91  91  81  komut  880/   0  yon   +149 rota   +145 hata   +4  rota  6738 mm
    +580 ms SAG      D/C/E/F 100  90  93  65  komut  880/   0  yon   +147 rota   +143 hata   +4  rota  6741 mm
    +590 ms SAG      D/C/E/F 100  93  95  33  komut  880/   0  yon   +145 rota   +141 hata   +4  rota  6744 mm
    +602 ms SAG      D/C/E/F 100  94  97   7  komut  880/   0  yon   +142 rota   +139 hata   +3  rota  6748 mm
    +612 ms SAG      D/C/E/F  98  94  95   1  komut  880/   0  yon   +140 rota   +139 hata   +1  rota  6756 mm
    +622 ms SAG      D/C/E/F  94  96  96   2  komut  880/   0  yon   +138 rota   +137 hata   +0  rota  6760 mm
    +632 ms SAG      D/C/E/F  92  98  99  42  komut  880/   0  yon   +135 rota   +138 hata   -2  rota  6772 mm
    +642 ms SAG      D/C/E/F  92  98  97  93  komut  880/   0  yon   +133 rota   +137 hata   -4  rota  6781 mm
    +653 ms SAG      D/C/E/F  89  96  93 100  komut  880/   0  yon   +131 rota   +137 hata   -7  rota  6786 mm
    +666 ms SAG      D/C/E/F  86  97  80 100  komut  880/   0  yon   +128 rota   +138 hata  -10  rota  6790 mm
    +672 ms SAG      D/C/E/F  86  98  43 100  komut  880/   0  yon   +127 rota   +137 hata  -11  rota  6791 mm
    +684 ms SAG_BIT  D/C/E/F  85  99   9 100  komut    0/1000  yon   +123 rota   +137 hata  -14  rota  6795 mm
    +695 ms T        D/C/E/F  85  95   1 100  komut    0/1000  yon   +121 rota   +138 hata  -17  rota  6798 mm
    +706 ms T        D/C/E/F  86  95  53 100  komut    0/1000  yon   +119 rota   +137 hata  -19  rota  6800 mm
    +716 ms T        D/C/E/F  91  94 100 100  komut    0/1000  yon   +117 rota   +137 hata  -20  rota  6803 mm
    +728 ms T        D/C/E/F  95  39 100 100  komut  383/1000  yon   +115 rota   +137 hata  -22  rota  6808 mm
```

### 2. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (28.09 - 32.95 sn)
Yer: rota 12084 mm: onceki eleman 16 L90S (252 mm geride), sonraki 14 L90S (316 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -93 derece farkli
- 300 mm robot yolunda rota 16 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SAG dondu (-142 derece, 797 ms); burada beklenen eleman 15 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 88/99/100/7
- olaydan once cizgi: -146 ms robotun SAGINDA 4 mm, -134 ms robotun SOLUNDA 2 mm, -123 ms robotun SAGINDA 3 mm, -110 ms robotun SOLUNDA 5 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
- TESHIS: cizgi az once robotun SOL tarafindaydi ama robot SAG dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -123 ms T        D/C/E/F  84  71  81  75  komut 1000/ 968  yon   +719 rota   +720 hata   -1  rota 12052 mm
    -110 ms T        D/C/E/F  94  76  86  92  komut 1000/ 935  yon   +719 rota   +720 hata   -1  rota 12059 mm
     -98 ms T        D/C/E/F 100  82  96  95  komut 1000/ 970  yon   +720 rota   +720 hata   -0  rota 12067 mm
     -85 ms T        D/C/E/F  90  82  96  96  komut 1000/ 979  yon   +720 rota   +720 hata   -0  rota 12072 mm
     -72 ms T        D/C/E/F  90  81  96  96  komut  994/1000  yon   +720 rota   +720 hata   -0  rota 12075 mm
     -60 ms T        D/C/E/F  92  85 100 100  komut  999/1000  yon   +721 rota   +721 hata   -0  rota 12080 mm
     -46 ms T        D/C/E/F  96  89 100 100  komut 1000/ 966  yon   +721 rota   +721 hata   -0  rota 12080 mm
     -35 ms T        D/C/E/F 100  94 100 100  komut 1000/ 923  yon   +721 rota   +721 hata   +0  rota 12080 mm
     -23 ms T        D/C/E/F 100  97 100 100  komut 1000/ 920  yon   +722 rota   +721 hata   +1  rota 12080 mm
     -11 ms T        D/C/E/F 100  98 100 100  komut 1000/ 948  yon   +722 rota   +721 hata   +1  rota 12080 mm
      +0 ms T        D/C/E/F  99  98 100  97  komut 1000/ 954  yon   +722 rota   +722 hata   +0  rota 12084 mm
     +12 ms T        D/C/E/F  98  98 100  93  komut 1000/ 956  yon   +722 rota   +723 hata   -1  rota 12088 mm
     +24 ms T        D/C/E/F  99  96 100  90  komut 1000/ 955  yon   +723 rota   +723 hata   -1  rota 12088 mm
     +37 ms T        D/C/E/F  94  96 100  93  komut 1000/ 945  yon   +723 rota   +723 hata   -0  rota 12088 mm
     +51 ms T        D/C/E/F  95  96 100  97  komut 1000/ 962  yon   +723 rota   +723 hata   -0  rota 12088 mm
     +63 ms T        D/C/E/F 100 100 100 100  komut 1000/ 959  yon   +723 rota   +723 hata   +0  rota 12088 mm
     +75 ms T        D/C/E/F 100 100 100 100  komut 1000/ 952  yon   +724 rota   +723 hata   +0  rota 12088 mm
     +87 ms T        D/C/E/F 100 100 100 100  komut 1000/ 945  yon   +724 rota   +723 hata   +1  rota 12088 mm
     +99 ms T        D/C/E/F 100 100 100  96  komut 1000/ 956  yon   +724 rota   +723 hata   +1  rota 12088 mm
    +112 ms T        D/C/E/F 100 100 100  98  komut 1000/ 963  yon   +724 rota   +723 hata   +1  rota 12088 mm
    +125 ms T        D/C/E/F  93 100 100  94  komut 1000/ 971  yon   +724 rota   +723 hata   +1  rota 12088 mm
    +135 ms T        D/C/E/F  90  98  97  95  komut 1000/ 958  yon   +725 rota   +723 hata   +1  rota 12088 mm
    +148 ms T        D/C/E/F 100 100  98  93  komut 1000/ 953  yon   +725 rota   +723 hata   +2  rota 12088 mm
    +160 ms T        D/C/E/F 100 100 100  98  komut 1000/ 948  yon   +725 rota   +723 hata   +2  rota 12088 mm
    +172 ms T        D/C/E/F 100 100 100 100  komut 1000/ 936  yon   +725 rota   +727 hata   -2  rota 12096 mm
    +184 ms T        D/C/E/F 100 100 100 100  komut 1000/ 938  yon   +726 rota   +727 hata   -2  rota 12096 mm
    +194 ms T        D/C/E/F 100 100 100 100  komut 1000/ 949  yon   +726 rota   +727 hata   -1  rota 12096 mm
    +206 ms T        D/C/E/F 100 100 100 100  komut 1000/ 961  yon   +726 rota   +727 hata   -1  rota 12096 mm
    +219 ms T        D/C/E/F 100 100 100 100  komut 1000/ 960  yon   +726 rota   +727 hata   -1  rota 12096 mm
    +232 ms T        D/C/E/F 100 100 100 100  komut 1000/ 963  yon   +727 rota   +727 hata   -1  rota 12096 mm
    +244 ms T        D/C/E/F 100  99 100 100  komut 1000/ 970  yon   +727 rota   +727 hata   -1  rota 12096 mm
    +254 ms T        D/C/E/F 100 100 100 100  komut 1000/ 950  yon   +727 rota   +727 hata   -0  rota 12096 mm
    +267 ms T        D/C/E/F 100 100  99 100  komut 1000/ 938  yon   +727 rota   +727 hata   -0  rota 12096 mm
    +297 ms T        D/C/E/F 100  96  96 100  komut 1000/ 948  yon   +728 rota   +727 hata   +0  rota 12096 mm
    +308 ms T        D/C/E/F 100  94  92 100  komut 1000/ 972  yon   +728 rota   +727 hata   +1  rota 12096 mm
    +320 ms T        D/C/E/F  99  92  94 100  komut 1000/ 947  yon   +728 rota   +727 hata   +1  rota 12096 mm
    +332 ms T        D/C/E/F  98  92  93 100  komut 1000/ 960  yon   +728 rota   +727 hata   +1  rota 12096 mm
    +344 ms T        D/C/E/F  98  93  94 100  komut 1000/ 963  yon   +729 rota   +727 hata   +1  rota 12096 mm
    +356 ms T        D/C/E/F 100  95  96 100  komut 1000/ 950  yon   +729 rota   +727 hata   +1  rota 12096 mm
    +369 ms T        D/C/E/F 100  91  96 100  komut 1000/ 933  yon   +729 rota   +727 hata   +2  rota 12096 mm
    +381 ms T        D/C/E/F  99  91  92 100  komut 1000/ 944  yon   +729 rota   +727 hata   +2  rota 12096 mm
    +393 ms T        D/C/E/F  98  87  92 100  komut 1000/ 956  yon   +730 rota   +727 hata   +2  rota 12096 mm
    +405 ms T        D/C/E/F 100  90  94 100  komut 1000/ 956  yon   +730 rota   +727 hata   +3  rota 12096 mm
    +417 ms T        D/C/E/F 100  91  93  99  komut 1000/ 944  yon   +730 rota   +727 hata   +3  rota 12096 mm
    +431 ms T        D/C/E/F 100  88  91  95  komut 1000/ 929  yon   +730 rota   +727 hata   +3  rota 12096 mm
    +443 ms T        D/C/E/F 100  87  91  96  komut 1000/ 959  yon   +731 rota   +727 hata   +3  rota 12096 mm
    +455 ms T        D/C/E/F 100  95  91  98  komut 1000/ 972  yon   +731 rota   +732 hata   -1  rota 12101 mm
    +467 ms T        D/C/E/F 100  95  95 100  komut 1000/ 964  yon   +731 rota   +734 hata   -3  rota 12104 mm
    +479 ms T        D/C/E/F 100  96  95 100  komut 1000/ 966  yon   +731 rota   +734 hata   -3  rota 12104 mm
    +490 ms T        D/C/E/F 100 100  98 100  komut 1000/ 976  yon   +731 rota   +734 hata   -3  rota 12104 mm
    +502 ms T        D/C/E/F 100 100  99 100  komut 1000/ 977  yon   +731 rota   +734 hata   -3  rota 12104 mm
    +514 ms T        D/C/E/F 100 100  99 100  komut 1000/ 973  yon   +732 rota   +734 hata   -3  rota 12104 mm
    +526 ms T        D/C/E/F 100 100 100 100  komut 1000/ 973  yon   +732 rota   +734 hata   -3  rota 12104 mm
    +536 ms T        D/C/E/F 100 100 100 100  komut 1000/ 961  yon   +732 rota   +734 hata   -3  rota 12104 mm
    +548 ms T        D/C/E/F 100 100 100 100  komut 1000/ 958  yon   +732 rota   +734 hata   -2  rota 12104 mm
    +560 ms T        D/C/E/F 100 100 100  99  komut 1000/ 958  yon   +732 rota   +734 hata   -2  rota 12104 mm
    +572 ms T        D/C/E/F 100 100 100  94  komut 1000/ 959  yon   +732 rota   +734 hata   -2  rota 12104 mm
    +584 ms T        D/C/E/F 100 100 100  92  komut 1000/ 960  yon   +733 rota   +734 hata   -2  rota 12104 mm
    +595 ms T        D/C/E/F  97 100 100  93  komut 1000/ 952  yon   +733 rota   +734 hata   -2  rota 12104 mm
    +607 ms T        D/C/E/F  98 100 100  91  komut 1000/ 948  yon   +733 rota   +734 hata   -1  rota 12104 mm
    +619 ms T        D/C/E/F  99 100 100  92  komut 1000/ 946  yon   +733 rota   +734 hata   -1  rota 12104 mm
    +630 ms T        D/C/E/F 100 100  99  92  komut 1000/ 964  yon   +734 rota   +734 hata   -1  rota 12104 mm
    +641 ms T        D/C/E/F  97  97  99  92  komut 1000/ 963  yon   +734 rota   +734 hata   -1  rota 12104 mm
    +652 ms T        D/C/E/F 100 100  99  90  komut 1000/ 953  yon   +734 rota   +734 hata   -0  rota 12104 mm
    +663 ms T        D/C/E/F 100 100 100  92  komut 1000/ 950  yon   +734 rota   +734 hata   -0  rota 12104 mm
    +674 ms T        D/C/E/F 100 100 100  92  komut 1000/ 953  yon   +734 rota   +734 hata   -0  rota 12104 mm
    +687 ms T        D/C/E/F 100 100 100  90  komut 1000/ 965  yon   +735 rota   +734 hata   +0  rota 12104 mm
    +699 ms T        D/C/E/F 100  94  99  91  komut 1000/ 970  yon   +735 rota   +734 hata   +0  rota 12104 mm
    +710 ms T        D/C/E/F 100  92  96  90  komut 1000/ 969  yon   +735 rota   +734 hata   +0  rota 12104 mm
    +721 ms T        D/C/E/F 100  91  96  90  komut 1000/ 960  yon   +735 rota   +734 hata   +1  rota 12104 mm
    +731 ms T        D/C/E/F 100  90  98  92  komut 1000/ 993  yon   +735 rota   +734 hata   +1  rota 12104 mm
    +742 ms T        D/C/E/F 100  89  96  93  komut 1000/ 976  yon   +735 rota   +734 hata   +1  rota 12104 mm
    +752 ms T        D/C/E/F  98  88  97  91  komut  985/1000  yon   +735 rota   +734 hata   +1  rota 12104 mm
    +764 ms T        D/C/E/F  99  89  97  71  komut 1000/ 956  yon   +736 rota   +734 hata   +1  rota 12104 mm
    +777 ms SAG_BAS  D/C/E/F  96  92  95  18  komut  880/-1000  yon   +736 rota   +734 hata   +2  rota 12104 mm
    +789 ms SAG      D/C/E/F  96  89  87   0  komut  880/-1000  yon   +736 rota   +734 hata   +2  rota 12104 mm
    +799 ms SAG      D/C/E/F  92  79  45  20  komut  880/-1000  yon   +736 rota   +734 hata   +2  rota 12104 mm
    +809 ms SAG      D/C/E/F  77  27   0  76  komut  880/-1000  yon   +737 rota   +734 hata   +2  rota 12104 mm
    +813 ms SAG_BIT  D/C/E/F  22  27   0  88  komut 1000/1000  yon   +737 rota   +734 hata   +2  rota 12104 mm
    +825 ms T        D/C/E/F   0   0  41  94  komut  655/1000  yon   +737 rota   +734 hata   +2  rota 12104 mm
    +835 ms T        D/C/E/F   6   4  91  90  komut  442/1000  yon   +737 rota   +734 hata   +2  rota 12104 mm
    +845 ms T        D/C/E/F  48  81  90  87  komut  825/1000  yon   +737 rota   +734 hata   +2  rota 12104 mm
    +858 ms T        D/C/E/F  81  89  90  89  komut 1000/ 984  yon   +736 rota   +734 hata   +2  rota 12104 mm
    +870 ms T        D/C/E/F  96  92  97 100  komut  978/1000  yon   +736 rota   +734 hata   +2  rota 12104 mm
    +882 ms T        D/C/E/F  93  93  93  94  komut  978/1000  yon   +736 rota   +734 hata   +2  rota 12104 mm
    +894 ms T        D/C/E/F  90  87  89  89  komut  999/1000  yon   +736 rota   +734 hata   +2  rota 12104 mm
    +905 ms T        D/C/E/F  93  90  88  86  komut 1000/ 952  yon   +736 rota   +734 hata   +2  rota 12104 mm
    +917 ms T        D/C/E/F  95  89  88  82  komut 1000/ 908  yon   +736 rota   +734 hata   +2  rota 12104 mm
    +930 ms T        D/C/E/F  93  89  89  80  komut 1000/ 876  yon   +737 rota   +734 hata   +2  rota 12104 mm
    +942 ms T        D/C/E/F  94  87  89  80  komut 1000/ 893  yon   +737 rota   +734 hata   +3  rota 12104 mm
    +955 ms T        D/C/E/F  90  85  87  81  komut 1000/ 947  yon   +738 rota   +734 hata   +3  rota 12104 mm
    +967 ms T        D/C/E/F  90  87  93  89  komut 1000/ 964  yon   +738 rota   +734 hata   +4  rota 12104 mm
    +979 ms T        D/C/E/F  90  89  95  91  komut 1000/ 968  yon   +738 rota   +734 hata   +4  rota 12104 mm
    +989 ms T        D/C/E/F  85  90  95  86  komut 1000/ 972  yon   +738 rota   +734 hata   +4  rota 12104 mm
   +1001 ms T        D/C/E/F  83  90  94  85  komut 1000/ 970  yon   +739 rota   +734 hata   +4  rota 12104 mm
   +1012 ms T        D/C/E/F  82  91  97  85  komut  995/1000  yon   +739 rota   +734 hata   +4  rota 12104 mm
   +1022 ms T        D/C/E/F  84  91  99  82  komut  996/1000  yon   +739 rota   +734 hata   +4  rota 12104 mm
   +1032 ms T        D/C/E/F  85  95  98  79  komut 1000/ 934  yon   +739 rota   +734 hata   +4  rota 12104 mm
   +1043 ms T        D/C/E/F  84  94  97  81  komut 1000/ 920  yon   +739 rota   +734 hata   +5  rota 12104 mm
   +1069 ms T        D/C/E/F  91 100 100  89  komut 1000/ 965  yon   +740 rota   +734 hata   +5  rota 12104 mm
   +1082 ms T        D/C/E/F  87  99 100  88  komut 1000/ 967  yon   +740 rota   +745 hata   -5  rota 12112 mm
   +1092 ms T        D/C/E/F  86  98 100  81  komut 1000/ 963  yon   +740 rota   +745 hata   -5  rota 12112 mm
   +1104 ms T        D/C/E/F  88 100 100  80  komut 1000/ 963  yon   +740 rota   +745 hata   -5  rota 12112 mm
   +1116 ms T        D/C/E/F  89 100 100  81  komut 1000/ 973  yon   +740 rota   +745 hata   -5  rota 12112 mm
   +1128 ms T        D/C/E/F  95  97  95  83  komut 1000/ 973  yon   +741 rota   +745 hata   -5  rota 12112 mm
   +1139 ms T        D/C/E/F  94  88  93  91  komut 1000/ 953  yon   +741 rota   +745 hata   -5  rota 12112 mm
   +1152 ms T        D/C/E/F  92  88  98  96  komut 1000/ 996  yon   +741 rota   +745 hata   -4  rota 12112 mm
   +1162 ms T        D/C/E/F  92  89 100 100  komut 1000/ 996  yon   +741 rota   +745 hata   -4  rota 12112 mm
   +1175 ms T        D/C/E/F  95  94 100 100  komut 1000/ 931  yon   +741 rota   +745 hata   -4  rota 12112 mm
   +1189 ms T        D/C/E/F 100  99 100 100  komut 1000/ 944  yon   +742 rota   +745 hata   -4  rota 12112 mm
   +1202 ms T        D/C/E/F 100  99 100  44  komut 1000/ 826  yon   +742 rota   +745 hata   -3  rota 12112 mm
   +1210 ms SAG_BAS  D/C/E/F  97  95 100   2  komut  880/-1000  yon   +742 rota   +745 hata   -3  rota 12112 mm
   +1220 ms SAG      D/C/E/F  89  89 100   3  komut  880/-1000  yon   +742 rota   +745 hata   -3  rota 12112 mm
   +1225 ms SAG_BIT  D/C/E/F  33  89  65   3  komut 1000/1000  yon   +743 rota   +745 hata   -3  rota 12112 mm
   +1236 ms T        D/C/E/F   0  84   6  83  komut 1000/ 851  yon   +743 rota   +745 hata   -3  rota 12112 mm
   +1247 ms T        D/C/E/F   4   0   1  89  komut  837/1000  yon   +743 rota   +745 hata   -3  rota 12112 mm
   +1259 ms T        D/C/E/F 100   7  23  90  komut  893/1000  yon   +743 rota   +745 hata   -3  rota 12112 mm
   +1272 ms T        D/C/E/F 100  61  72  95  komut  810/1000  yon   +743 rota   +745 hata   -3  rota 12112 mm
   +1285 ms T        D/C/E/F 100  82  96 100  komut  998/1000  yon   +742 rota   +745 hata   -3  rota 12112 mm
   +1297 ms T        D/C/E/F 100  84  96 100  komut  910/1000  yon   +742 rota   +745 hata   -3  rota 12112 mm
   +1310 ms T        D/C/E/F 100  89  97 100  komut  936/1000  yon   +742 rota   +745 hata   -3  rota 12112 mm
   +1322 ms T        D/C/E/F  98  93  92 100  komut  996/1000  yon   +742 rota   +745 hata   -4  rota 12112 mm
   +1335 ms T        D/C/E/F  98  90  86  98  komut 1000/ 942  yon   +742 rota   +745 hata   -4  rota 12112 mm
   +1348 ms T        D/C/E/F  96  80  81  89  komut 1000/ 914  yon   +742 rota   +745 hata   -3  rota 12112 mm
   +1359 ms T        D/C/E/F  97  83  85  94  komut 1000/ 914  yon   +743 rota   +745 hata   -3  rota 12112 mm
   +1371 ms T        D/C/E/F 100  86  83  85  komut 1000/ 934  yon   +743 rota   +745 hata   -2  rota 12112 mm
   +1384 ms T        D/C/E/F  94  85  82  87  komut 1000/ 955  yon   +743 rota   +745 hata   -2  rota 12112 mm
   +1397 ms T        D/C/E/F 100  88  84  88  komut 1000/ 939  yon   +744 rota   +745 hata   -2  rota 12112 mm
   +1410 ms T        D/C/E/F 100  90  86  90  komut 1000/ 942  yon   +744 rota   +745 hata   -1  rota 12112 mm
   +1422 ms T        D/C/E/F 100  91  89  90  komut 1000/ 958  yon   +744 rota   +745 hata   -1  rota 12112 mm
   +1432 ms T        D/C/E/F 100  93  90  88  komut 1000/ 965  yon   +744 rota   +745 hata   -1  rota 12112 mm
   +1444 ms T        D/C/E/F 100  99  93  87  komut 1000/ 989  yon   +744 rota   +745 hata   -1  rota 12112 mm
   +1454 ms T        D/C/E/F 100 100  93  91  komut 1000/ 984  yon   +745 rota   +745 hata   -1  rota 12112 mm
   +1464 ms T        D/C/E/F 100 100 100  95  komut 1000/ 966  yon   +745 rota   +745 hata   -1  rota 12112 mm
   +1476 ms T        D/C/E/F 100  98  96  89  komut 1000/ 953  yon   +745 rota   +745 hata   -1  rota 12112 mm
   +1489 ms T        D/C/E/F  94  97  98  91  komut 1000/ 958  yon   +745 rota   +745 hata   -0  rota 12112 mm
   +1502 ms T        D/C/E/F  97 100 100  94  komut 1000/ 972  yon   +745 rota   +745 hata   -0  rota 12112 mm
   +1514 ms T        D/C/E/F 100 100 100  96  komut 1000/ 967  yon   +745 rota   +745 hata   -0  rota 12112 mm
   +1525 ms T        D/C/E/F 100 100 100  98  komut 1000/ 960  yon   +746 rota   +745 hata   +0  rota 12112 mm
   +1535 ms T        D/C/E/F 100 100 100 100  komut 1000/ 967  yon   +746 rota   +745 hata   +0  rota 12112 mm
   +1547 ms T        D/C/E/F 100 100 100 100  komut 1000/ 967  yon   +746 rota   +745 hata   +0  rota 12112 mm
   +1559 ms T        D/C/E/F 100 100 100 100  komut 1000/ 965  yon   +746 rota   +745 hata   +1  rota 12112 mm
   +1571 ms T        D/C/E/F 100  98 100  98  komut 1000/ 968  yon   +746 rota   +745 hata   +1  rota 12112 mm
   +1584 ms T        D/C/E/F 100  97 100  97  komut 1000/ 955  yon   +746 rota   +745 hata   +1  rota 12112 mm
   +1597 ms T        D/C/E/F 100  94 100  96  komut 1000/ 960  yon   +747 rota   +745 hata   +1  rota 12112 mm
   +1610 ms T        D/C/E/F 100  94 100  96  komut 1000/ 976  yon   +747 rota   +745 hata   +1  rota 12112 mm
   +1622 ms T        D/C/E/F 100  94 100 100  komut 1000/ 983  yon   +747 rota   +745 hata   +2  rota 12112 mm
   +1635 ms T        D/C/E/F 100  93 100 100  komut 1000/ 959  yon   +747 rota   +745 hata   +2  rota 12112 mm
   +1648 ms T        D/C/E/F 100  92 100  98  komut 1000/ 991  yon   +747 rota   +745 hata   +2  rota 12112 mm
   +1660 ms T        D/C/E/F  94  93  99 100  komut 1000/ 955  yon   +748 rota   +745 hata   +2  rota 12112 mm
   +1672 ms T        D/C/E/F  95  94  97  99  komut 1000/ 978  yon   +748 rota   +745 hata   +2  rota 12112 mm
   +1684 ms T        D/C/E/F  97  96  96  95  komut 1000/ 960  yon   +748 rota   +745 hata   +2  rota 12112 mm
   +1697 ms T        D/C/E/F 100  96  95  95  komut 1000/ 961  yon   +748 rota   +745 hata   +3  rota 12112 mm
   +1708 ms T        D/C/E/F 100  95  96  93  komut 1000/ 956  yon   +748 rota   +745 hata   +3  rota 12112 mm
   +1721 ms T        D/C/E/F 100  93  95  93  komut 1000/ 951  yon   +748 rota   +745 hata   +3  rota 12112 mm
   +1734 ms T        D/C/E/F 100  93  92  92  komut 1000/ 961  yon   +749 rota   +745 hata   +3  rota 12112 mm
   +1746 ms T        D/C/E/F  95  92  92  84  komut 1000/ 963  yon   +749 rota   +745 hata   +3  rota 12112 mm
   +1757 ms T        D/C/E/F  92  88  96  84  komut 1000/ 981  yon   +749 rota   +745 hata   +4  rota 12112 mm
   +1770 ms T        D/C/E/F  89  87  96  81  komut 1000/ 977  yon   +749 rota   +745 hata   +4  rota 12112 mm
   +1783 ms T        D/C/E/F  88  91  98  82  komut 1000/ 940  yon   +750 rota   +745 hata   +4  rota 12112 mm
   +1793 ms T        D/C/E/F  90  95  95  87  komut 1000/ 961  yon   +750 rota   +745 hata   +4  rota 12112 mm
   +1805 ms T        D/C/E/F  90  91  90  84  komut 1000/ 955  yon   +750 rota   +745 hata   +5  rota 12112 mm
   +1818 ms T        D/C/E/F  94  88  93  85  komut 1000/ 949  yon   +750 rota   +745 hata   +5  rota 12112 mm
   +1848 ms T        D/C/E/F  92  90  99  92  komut  996/1000  yon   +751 rota   +745 hata   +5  rota 12112 mm
   +1860 ms T        D/C/E/F  86  90  95  99  komut 1000/ 938  yon   +751 rota   +745 hata   +6  rota 12112 mm
   +1873 ms T        D/C/E/F  88  89 100  93  komut  999/1000  yon   +751 rota   +745 hata   +6  rota 12112 mm
   +1884 ms T        D/C/E/F  87  99 100  57  komut 1000/ 877  yon   +752 rota   +745 hata   +6  rota 12112 mm
   +1893 ms SAG_BAS  D/C/E/F  88  99 100   7  komut  880/-1000  yon   +752 rota   +745 hata   +6  rota 12112 mm
   +1904 ms SAG      D/C/E/F  88  97 100   0  komut  880/-1000  yon   +752 rota   +745 hata   +7  rota 12112 mm
   +1914 ms SAG      D/C/E/F  92  96  98  15  komut  880/-1000  yon   +752 rota   +745 hata   +7  rota 12112 mm
   +1925 ms SAG      D/C/E/F  96  98  61  70  komut  880/-1000  yon   +752 rota   +745 hata   +7  rota 12112 mm
   +1936 ms SAG      D/C/E/F 100 100  10  96  komut  880/   0  yon   +753 rota   +745 hata   +7  rota 12112 mm
   +1947 ms SAG      D/C/E/F 100  97   0 100  komut  880/   0  yon   +753 rota   +746 hata   +7  rota 12112 mm
   +1959 ms SAG      D/C/E/F  90  58   6 100  komut  880/   0  yon   +752 rota   +745 hata   +7  rota 12112 mm
   +1969 ms SAG      D/C/E/F  86  11  56 100  komut  880/   0  yon   +752 rota   +746 hata   +7  rota 12112 mm
   +1981 ms SAG      D/C/E/F  83   6 100 100  komut  880/   0  yon   +752 rota   +745 hata   +6  rota 12112 mm
   +1992 ms SAG      D/C/E/F  28  53 100 100  komut  880/   0  yon   +751 rota   +745 hata   +6  rota 12112 mm
   +2003 ms SAG      D/C/E/F   0  87 100  97  komut  880/   0  yon   +751 rota   +745 hata   +5  rota 12112 mm
   +2014 ms SAG      D/C/E/F  31  96 100 100  komut  880/   0  yon   +750 rota   +745 hata   +5  rota 12112 mm
   +2025 ms SAG      D/C/E/F  81 100 100 100  komut  880/   0  yon   +749 rota   +745 hata   +4  rota 12112 mm
   +2037 ms SAG      D/C/E/F  87  97 100  95  komut  880/   0  yon   +748 rota   +746 hata   +3  rota 12112 mm
   +2048 ms SAG      D/C/E/F  81  92  99  91  komut  880/   0  yon   +748 rota   +746 hata   +2  rota 12112 mm
   +2059 ms SAG      D/C/E/F  87  94 100  98  komut  880/   0  yon   +747 rota   +745 hata   +1  rota 12112 mm
   +2070 ms SAG      D/C/E/F  92  94 100 100  komut  880/   0  yon   +745 rota   +745 hata   +0  rota 12112 mm
   +2081 ms SAG      D/C/E/F  85  88 100  94  komut  880/   0  yon   +744 rota   +745 hata   -1  rota 12112 mm
   +2092 ms SAG      D/C/E/F  88  88 100  92  komut  880/   0  yon   +743 rota   +746 hata   -3  rota 12112 mm
   +2103 ms SAG      D/C/E/F  92  89  99 100  komut  880/   0  yon   +741 rota   +746 hata   -4  rota 12112 mm
   +2113 ms SAG      D/C/E/F  94  89 100 100  komut  880/   0  yon   +740 rota   +745 hata   -6  rota 12112 mm
   +2123 ms SAG      D/C/E/F  96  89 100 100  komut  880/   0  yon   +738 rota   +746 hata   -8  rota 12112 mm
   +2134 ms SAG      D/C/E/F  96  87  97  96  komut  880/   0  yon   +736 rota   +745 hata   -9  rota 12112 mm
   +2144 ms SAG      D/C/E/F  94  86  99  97  komut  880/   0  yon   +734 rota   +745 hata  -11  rota 12112 mm
   +2156 ms SAG      D/C/E/F  92  88  98  97  komut  880/   0  yon   +732 rota   +746 hata  -13  rota 12112 mm
   +2167 ms SAG      D/C/E/F  89  88  99  95  komut  880/   0  yon   +730 rota   +746 hata  -15  rota 12112 mm
   +2177 ms SAG      D/C/E/F  87  89  96  90  komut  880/   0  yon   +728 rota   +746 hata  -18  rota 12112 mm
   +2189 ms SAG      D/C/E/F  88  91  96  92  komut  880/   0  yon   +726 rota   +745 hata  -20  rota 12112 mm
   +2199 ms SAG      D/C/E/F  86  89  93  91  komut  880/   0  yon   +724 rota   +745 hata  -22  rota 12112 mm
   +2209 ms SAG      D/C/E/F  89  91  93  91  komut  880/   0  yon   +722 rota   +745 hata  -24  rota 12112 mm
   +2220 ms SAG      D/C/E/F  92  91  94  89  komut  880/   0  yon   +719 rota   +744 hata  -25  rota 12112 mm
   +2231 ms SAG      D/C/E/F 100  90  92  90  komut  880/   0  yon   +717 rota   +741 hata  -25  rota 12112 mm
   +2242 ms SAG      D/C/E/F  99  91  90  89  komut  880/   0  yon   +714  (ROTADAN KOPUK)
   +2254 ms SAG      D/C/E/F  99  94  91  88  komut  880/   0  yon   +712  (ROTADAN KOPUK)
   +2264 ms SAG      D/C/E/F  98  94  94  88  komut  880/   0  yon   +709  (ROTADAN KOPUK)
   +2275 ms SAG      D/C/E/F  98  96  95  90  komut  880/   0  yon   +706  (ROTADAN KOPUK)
   +2286 ms SAG      D/C/E/F  99  97  98  92  komut  880/   0  yon   +704  (ROTADAN KOPUK)
   +2297 ms SAG      D/C/E/F  97  96  97  90  komut  880/   0  yon   +701  (ROTADAN KOPUK)
   +2307 ms SAG      D/C/E/F  99  98  97  92  komut  880/   0  yon   +699  (ROTADAN KOPUK)
   +2319 ms SAG      D/C/E/F 100 100  98  95  komut  880/   0  yon   +696  (ROTADAN KOPUK)
   +2330 ms SAG      D/C/E/F 100  99  93  96  komut  880/   0  yon   +694  (ROTADAN KOPUK)
   +2340 ms SAG      D/C/E/F  99  97  93  95  komut  880/   0  yon   +691  (ROTADAN KOPUK)
   +2351 ms SAG      D/C/E/F 100  99  93  94  komut  880/   0  yon   +688  (ROTADAN KOPUK)
   +2362 ms SAG      D/C/E/F 100 100  96  93  komut  880/   0  yon   +686  (ROTADAN KOPUK)
   +2374 ms SAG      D/C/E/F 100 100  96  92  komut  880/   0  yon   +683  (ROTADAN KOPUK)
   +2385 ms SAG      D/C/E/F 100 100  98  92  komut  880/   0  yon   +680  (ROTADAN KOPUK)
   +2397 ms SAG      D/C/E/F 100 100 100  92  komut  880/   0  yon   +677  (ROTADAN KOPUK)
   +2407 ms SAG      D/C/E/F 100 100 100  94  komut  880/   0  yon   +675  (ROTADAN KOPUK)
   +2418 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +672  (ROTADAN KOPUK)
   +2428 ms SAG      D/C/E/F 100 100 100  87  komut  880/   0  yon   +670  (ROTADAN KOPUK)
   +2441 ms SAG      D/C/E/F 100 100 100  88  komut  880/   0  yon   +667  (ROTADAN KOPUK)
   +2453 ms SAG      D/C/E/F 100 100 100  88  komut  880/   0  yon   +664  (ROTADAN KOPUK)
   +2464 ms SAG      D/C/E/F 100 100  99  89  komut  880/   0  yon   +661  (ROTADAN KOPUK)
   +2475 ms SAG      D/C/E/F 100 100  98  91  komut  880/   0  yon   +659  (ROTADAN KOPUK)
   +2485 ms SAG      D/C/E/F  97  99  98  93  komut  880/   0  yon   +657  (ROTADAN KOPUK)
   +2497 ms SAG      D/C/E/F  98  97  98  97  komut  880/   0  yon   +654  (ROTADAN KOPUK)
   +2509 ms SAG      D/C/E/F  97  99  98 100  komut  880/   0  yon   +651  (ROTADAN KOPUK)
   +2519 ms SAG      D/C/E/F  95  95  97 100  komut  880/   0  yon   +649  (ROTADAN KOPUK)
   +2530 ms SAG      D/C/E/F  95  93  95 100  komut  880/   0  yon   +646  (ROTADAN KOPUK)
   +2542 ms SAG      D/C/E/F  95  93  94 100  komut  880/   0  yon   +643  (ROTADAN KOPUK)
   +2552 ms SAG      D/C/E/F  94  93  95 100  komut  880/   0  yon   +641  (ROTADAN KOPUK)
   +2563 ms SAG      D/C/E/F  92  91  96  94  komut  880/   0  yon   +639  (ROTADAN KOPUK)
   +2575 ms SAG      D/C/E/F  90  88  97  89  komut  880/   0  yon   +636  (ROTADAN KOPUK)
   +2585 ms SAG      D/C/E/F  88  84  99  75  komut  880/   0  yon   +633  (ROTADAN KOPUK)
   +2596 ms SAG      D/C/E/F  85  82  97  49  komut  880/   0  yon   +631  (ROTADAN KOPUK)
   +2607 ms SAG      D/C/E/F  87  82  96  21  komut  880/   0  yon   +628  (ROTADAN KOPUK)
   +2617 ms SAG      D/C/E/F  87  84  95   4  komut  880/   0  yon   +626  (ROTADAN KOPUK)
   +2630 ms SAG      D/C/E/F  87  82  95   0  komut  880/   0  yon   +624  (ROTADAN KOPUK)
   +2640 ms SAG      D/C/E/F  86  81  92   0  komut  880/   0  yon   +621  (ROTADAN KOPUK)
   +2651 ms SAG      D/C/E/F  87  81  87  29  komut  880/   0  yon   +618  (ROTADAN KOPUK)
   +2676 ms SAG      D/C/E/F  85  44   5  83  komut  880/   0  yon   +613  (ROTADAN KOPUK)
   +2678 ms SAG      D/C/E/F  85  44   5  83  komut  880/   0  yon   +613  (ROTADAN KOPUK)
   +2690 ms SAG_BIT  D/C/E/F  10  10   0  85  komut    0/1000  yon   +609  (ROTADAN KOPUK)
   +2700 ms T        D/C/E/F   0   0   0  85  komut    0/1000  yon   +607  (ROTADAN KOPUK)
   +2710 ms T        D/C/E/F   5   0  17  81  komut    0/1000  yon   +605  (ROTADAN KOPUK)
   +2720 ms T        D/C/E/F  43  11  37  81  komut    0/1000  yon   +603  (ROTADAN KOPUK)
   +2732 ms T        D/C/E/F  79  38  60  83  komut    0/1000  yon   +601  (ROTADAN KOPUK)
   +2743 ms T        D/C/E/F  91  64  77  85  komut  591/1000  yon   +600  (ROTADAN KOPUK)
   +2755 ms T        D/C/E/F  88  80  81  86  komut  878/ 961  yon   +599  (ROTADAN KOPUK)
   +2767 ms T        D/C/E/F  92  82  80  79  komut 1000/ 948  yon   +599  (ROTADAN KOPUK)
   +2779 ms T        D/C/E/F  91  84  83  83  komut 1000/ 929  yon   +599  (ROTADAN KOPUK)
   +2789 ms T        D/C/E/F  94  90  87  87  komut 1000/ 870  yon   +600  (ROTADAN KOPUK)
   +2802 ms T        D/C/E/F  98  91  83  85  komut 1000/ 858  yon   +600  (ROTADAN KOPUK)
   +2815 ms T        D/C/E/F  79  83  81  83  komut 1000/ 865  yon   +601  (ROTADAN KOPUK)
   +2826 ms T        D/C/E/F  90  90  86  79  komut 1000/ 912  yon   +602  (ROTADAN KOPUK)
   +2839 ms T        D/C/E/F  93  92  91  81  komut 1000/ 935  yon   +602  (ROTADAN KOPUK)
   +2852 ms T        D/C/E/F  91  92  94  90  komut 1000/ 922  yon   +602  (ROTADAN KOPUK)
   +2864 ms T        D/C/E/F  92  89  89  84  komut 1000/ 954  yon   +603  (ROTADAN KOPUK)
   +2877 ms T        D/C/E/F  83  85  88  85  komut 1000/ 919  yon   +603  (ROTADAN KOPUK)
   +2889 ms T        D/C/E/F  86  84  90  81  komut 1000/ 953  yon   +603  (ROTADAN KOPUK)
   +2902 ms T        D/C/E/F  87  93  95  94  komut 1000/ 960  yon   +604  (ROTADAN KOPUK)
   +2915 ms T        D/C/E/F  91  97 100  97  komut 1000/ 967  yon   +604  (ROTADAN KOPUK)
   +2927 ms T        D/C/E/F  87  96 100  94  komut 1000/ 970  yon   +604  (ROTADAN KOPUK)
   +2940 ms T        D/C/E/F  88  95  99  96  komut 1000/ 963  yon   +604  (ROTADAN KOPUK)
   +2951 ms T        D/C/E/F  94  96 100  99  komut 1000/ 976  yon   +604  (ROTADAN KOPUK)
   +2963 ms T        D/C/E/F  95  97 100 100  komut 1000/ 961  yon   +604  (ROTADAN KOPUK)
   +2976 ms T        D/C/E/F  97  98 100  97  komut 1000/ 965  yon   +605  (ROTADAN KOPUK)
   +2987 ms T        D/C/E/F  98 100 100  92  komut 1000/ 967  yon   +605  (ROTADAN KOPUK)
   +2999 ms T        D/C/E/F  98 100 100  90  komut 1000/ 969  yon   +605  (ROTADAN KOPUK)
   +3012 ms T        D/C/E/F 100  97 100  87  komut 1000/ 971  yon   +605  (ROTADAN KOPUK)
   +3024 ms T        D/C/E/F 100  96 100  85  komut 1000/ 958  yon   +605  (ROTADAN KOPUK)
   +3035 ms T        D/C/E/F 100  94 100  85  komut 1000/ 956  yon   +606  (ROTADAN KOPUK)
   +3048 ms T        D/C/E/F 100  95  96  85  komut 1000/ 970  yon   +606  (ROTADAN KOPUK)
   +3060 ms T        D/C/E/F 100  96  95  86  komut 1000/ 966  yon   +606  (ROTADAN KOPUK)
   +3073 ms T        D/C/E/F 100  96  94  88  komut 1000/ 949  yon   +606  (ROTADAN KOPUK)
   +3086 ms T        D/C/E/F 100  92  96  92  komut 1000/ 947  yon   +606  (ROTADAN KOPUK)
   +3096 ms T        D/C/E/F 100  89  97  96  komut 1000/ 981  yon   +607  (ROTADAN KOPUK)
   +3108 ms T        D/C/E/F 100  90  98 100  komut  993/1000  yon   +607  (ROTADAN KOPUK)
   +3120 ms T        D/C/E/F 100  91  96 100  komut 1000/ 960  yon   +607  (ROTADAN KOPUK)
   +3131 ms T        D/C/E/F 100  90  95 100  komut 1000/ 948  yon   +607  (ROTADAN KOPUK)
   +3143 ms T        D/C/E/F 100  90  94 100  komut 1000/ 950  yon   +607  (ROTADAN KOPUK)
   +3155 ms T        D/C/E/F 100  89  96 100  komut 1000/ 946  yon   +608  (ROTADAN KOPUK)
   +3168 ms T        D/C/E/F 100  85  95 100  komut 1000/ 974  yon   +608  (ROTADAN KOPUK)
   +3180 ms T        D/C/E/F  99  80  91 100  komut 1000/ 994  yon   +608  (ROTADAN KOPUK)
   +3192 ms T        D/C/E/F  99  79  90 100  komut 1000/ 992  yon   +608  (ROTADAN KOPUK)
   +3204 ms T        D/C/E/F 100  86  93 100  komut 1000/ 928  yon   +609  (ROTADAN KOPUK)
   +3217 ms T        D/C/E/F 100  89  93 100  komut 1000/ 950  yon   +609  (ROTADAN KOPUK)
   +3229 ms T        D/C/E/F 100  88  93  99  komut 1000/ 952  yon   +609  (ROTADAN KOPUK)
   +3242 ms T        D/C/E/F  94  90  93  98  komut 1000/ 960  yon   +609  (ROTADAN KOPUK)
   +3252 ms T        D/C/E/F  93  89  94 100  komut 1000/ 958  yon   +610  (ROTADAN KOPUK)
   +3264 ms T        D/C/E/F  94  87  95 100  komut 1000/ 998  yon   +610  (ROTADAN KOPUK)
   +3275 ms T        D/C/E/F  94  89  95  99  komut 1000/ 953  yon   +610  (ROTADAN KOPUK)
   +3289 ms T        D/C/E/F  92  89  95 100  komut 1000/ 936  yon   +610  (ROTADAN KOPUK)
   +3300 ms T        D/C/E/F  91  91  95 100  komut 1000/ 935  yon   +611  (ROTADAN KOPUK)
   +3312 ms T        D/C/E/F  91  89  95  96  komut 1000/ 954  yon   +611  (ROTADAN KOPUK)
   +3324 ms T        D/C/E/F  89  95  97  97  komut 1000/ 963  yon   +611  (ROTADAN KOPUK)
   +3335 ms T        D/C/E/F  92  95 100 100  komut 1000/ 970  yon   +611  (ROTADAN KOPUK)
   +3347 ms T        D/C/E/F  93  98 100 100  komut 1000/ 972  yon   +611  (ROTADAN KOPUK)
   +3360 ms T        D/C/E/F  94  97 100 100  komut 1000/ 963  yon   +612  (ROTADAN KOPUK)
   +3372 ms T        D/C/E/F  95  97 100  96  komut 1000/ 956  yon   +612  (ROTADAN KOPUK)
   +3384 ms T        D/C/E/F  96  96 100  97  komut 1000/ 957  yon   +612  (ROTADAN KOPUK)
   +3397 ms T        D/C/E/F  97  98 100  99  komut 1000/ 953  yon   +612  (ROTADAN KOPUK)
   +3408 ms T        D/C/E/F 100  97 100  96  komut 1000/ 957  yon   +612  (ROTADAN KOPUK)
   +3419 ms T        D/C/E/F 100  99 100  96  komut 1000/ 955  yon   +613  (ROTADAN KOPUK)
   +3432 ms T        D/C/E/F 100  98 100 100  komut 1000/ 947  yon   +613  (ROTADAN KOPUK)
   +3452 ms T        D/C/E/F 100  98 100 100  komut 1000/ 948  yon   +613  (ROTADAN KOPUK)
   +3463 ms T        D/C/E/F 100  97 100 100  komut 1000/ 960  yon   +614  (ROTADAN KOPUK)
   +3476 ms T        D/C/E/F 100  95 100 100  komut 1000/ 964  yon   +614  (ROTADAN KOPUK)
   +3488 ms T        D/C/E/F 100  97 100 100  komut 1000/ 958  yon   +614  (ROTADAN KOPUK)
   +3499 ms T        D/C/E/F 100  93 100 100  komut 1000/ 959  yon   +614  (ROTADAN KOPUK)
   +3512 ms T        D/C/E/F 100  92 100 100  komut  989/1000  yon   +614  (ROTADAN KOPUK)
   +3523 ms T        D/C/E/F  97  91  99 100  komut  994/1000  yon   +614  (ROTADAN KOPUK)
   +3535 ms T        D/C/E/F  96  90 100 100  komut 1000/ 980  yon   +615  (ROTADAN KOPUK)
   +3547 ms T        D/C/E/F  97  89 100 100  komut 1000/ 979  yon   +615  (ROTADAN KOPUK)
   +3559 ms T        D/C/E/F  95  89  98 100  komut 1000/ 982  yon   +615  (ROTADAN KOPUK)
   +3570 ms T        D/C/E/F  94  88  96 100  komut 1000/ 970  yon   +615  (ROTADAN KOPUK)
   +3582 ms T        D/C/E/F  91  86  96 100  komut 1000/ 993  yon   +616  (ROTADAN KOPUK)
   +3592 ms T        D/C/E/F  90  84  93 100  komut 1000/ 975  yon   +616  (ROTADAN KOPUK)
   +3605 ms T        D/C/E/F  91  82  90  93  komut 1000/ 986  yon   +616  (ROTADAN KOPUK)
   +3617 ms T        D/C/E/F  93  79  89  92  komut 1000/ 979  yon   +616  (ROTADAN KOPUK)
   +3631 ms T        D/C/E/F  94  82  89  93  komut 1000/ 901  yon   +617  (ROTADAN KOPUK)
   +3643 ms T        D/C/E/F 100  84  92  96  komut 1000/ 954  yon   +617  (ROTADAN KOPUK)
   +3656 ms T        D/C/E/F 100  87  91  99  komut 1000/ 900  yon   +618  (ROTADAN KOPUK)
   +3668 ms T        D/C/E/F  98  88  93 100  komut 1000/ 921  yon   +618  (ROTADAN KOPUK)
   +3681 ms T        D/C/E/F  98  89  97 100  komut 1000/ 949  yon   +618  (ROTADAN KOPUK)
   +3692 ms T        D/C/E/F  96  88  95  98  komut 1000/ 946  yon   +619  (ROTADAN KOPUK)
   +3705 ms T        D/C/E/F  94  84  93  93  komut 1000/ 962  yon   +619  (ROTADAN KOPUK)
   +3717 ms T        D/C/E/F  93  84  93  91  komut 1000/ 961  yon   +620  (ROTADAN KOPUK)
   +3730 ms T        D/C/E/F  96  85  88  86  komut 1000/ 921  yon   +620  (ROTADAN KOPUK)
   +3742 ms T        D/C/E/F  97  87  87  84  komut 1000/ 930  yon   +620  (ROTADAN KOPUK)
   +3755 ms T        D/C/E/F  94  89  86  84  komut 1000/ 926  yon   +621  (ROTADAN KOPUK)
   +3767 ms T        D/C/E/F  97  89  91  87  komut 1000/ 938  yon   +621  (ROTADAN KOPUK)
   +3779 ms T        D/C/E/F  97  92  89  91  komut 1000/ 939  yon   +621  (ROTADAN KOPUK)
   +3789 ms T        D/C/E/F  94  91  89  91  komut 1000/ 945  yon   +621  (ROTADAN KOPUK)
   +3801 ms T        D/C/E/F  94  86  90  88  komut 1000/ 944  yon   +622  (ROTADAN KOPUK)
   +3814 ms SAG_BAS  D/C/E/F  90  19  26  17  komut  880/-1000  yon   +622  (ROTADAN KOPUK)
   +3825 ms SAG      D/C/E/F  89  11   0   0  komut  880/-1000  yon   +622  (ROTADAN KOPUK)
   +3836 ms SAG      D/C/E/F  91  41   9  19  komut  880/-1000  yon   +623  (ROTADAN KOPUK)
   +3847 ms SAG      D/C/E/F  92  83  66  74  komut  880/-1000  yon   +623  (ROTADAN KOPUK)
   +3858 ms SAG      D/C/E/F  96  92  95  87  komut  880/   0  yon   +623  (ROTADAN KOPUK)
   +3871 ms SAG      D/C/E/F 100 100 100  99  komut  880/   0  yon   +623  (ROTADAN KOPUK)
   +3883 ms SAG      D/C/E/F  98  89  94  86  komut  880/   0  yon   +623  (ROTADAN KOPUK)
   +3894 ms SAG      D/C/E/F  90  89  94  88  komut  880/   0  yon   +622  (ROTADAN KOPUK)
   +3905 ms SAG      D/C/E/F 100 100 100 100  komut  880/   0  yon   +622  (ROTADAN KOPUK)
   +3916 ms SAG      D/C/E/F  75  99 100  99  komut  880/   0  yon   +622  (ROTADAN KOPUK)
   +3928 ms SAG      D/C/E/F  15  87 100  88  komut  880/   0  yon   +621  (ROTADAN KOPUK)
   +3938 ms SAG      D/C/E/F   0  83 100 100  komut  880/   0  yon   +620  (ROTADAN KOPUK)
   +3949 ms SAG      D/C/E/F   0  59 100 100  komut  880/   0  yon   +620  (ROTADAN KOPUK)
   +3960 ms SAG      D/C/E/F   0   3  74  76  komut  880/   0  yon   +619  (ROTADAN KOPUK)
   +3972 ms SAG      D/C/E/F   0   0  25  35  komut  880/   0  yon   +618  (ROTADAN KOPUK)
   +3984 ms SAG      D/C/E/F   0   0   2  14  komut  880/   0  yon   +617  (ROTADAN KOPUK)
   +3995 ms SAG      D/C/E/F   0   0   0   6  komut  880/   0  yon   +616  (ROTADAN KOPUK)
   +4005 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +615  (ROTADAN KOPUK)
   +4015 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +613  (ROTADAN KOPUK)
   +4025 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +612  (ROTADAN KOPUK)
   +4036 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +610  (ROTADAN KOPUK)
   +4046 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +609  (ROTADAN KOPUK)
   +4056 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +607  (ROTADAN KOPUK)
   +4066 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +605  (ROTADAN KOPUK)
   +4077 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +603  (ROTADAN KOPUK)
   +4089 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +601  (ROTADAN KOPUK)
   +4101 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +599  (ROTADAN KOPUK)
   +4111 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +597  (ROTADAN KOPUK)
   +4122 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +595  (ROTADAN KOPUK)
   +4133 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +593  (ROTADAN KOPUK)
   +4144 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +591  (ROTADAN KOPUK)
   +4155 ms SAG      D/C/E/F   0   0   0  14  komut  880/   0  yon   +589  (ROTADAN KOPUK)
   +4165 ms SAG      D/C/E/F   0   0   0  36  komut  880/   0  yon   +587  (ROTADAN KOPUK)
   +4173 ms SAG      D/C/E/F   0   0   0  64  komut  880/   0  yon   +585  (ROTADAN KOPUK)
   +4183 ms SAG_BIT  D/C/E/F   0   0   0  92  komut  150/1000  yon   +583  (ROTADAN KOPUK)
   +4193 ms T        D/C/E/F   0   0   0 100  komut  150/1000  yon   +581  (ROTADAN KOPUK)
   +4203 ms T        D/C/E/F   0   0   0 100  komut  150/1000  yon   +579  (ROTADAN KOPUK)
   +4213 ms T        D/C/E/F   0   0   0 100  komut  150/1000  yon   +577  (ROTADAN KOPUK)
   +4223 ms T        D/C/E/F   0   0   0 100  komut  150/1000  yon   +576  (ROTADAN KOPUK)
   +4253 ms T        D/C/E/F   0   0   0  89  komut  506/1000  yon   +575  (ROTADAN KOPUK)
   +4263 ms T        D/C/E/F   0   0   0  99  komut  772/1000  yon   +574  (ROTADAN KOPUK)
   +4268 ms SOL_BAS  D/C/E/F   0   0   0 100  komut -1000/ 880  yon   +575  (ROTADAN KOPUK)
   +4279 ms SOL      D/C/E/F   0   0   0  98  komut    0/ 880  yon   +575  (ROTADAN KOPUK)
   +4290 ms SOL      D/C/E/F   0   0   0  89  komut    0/ 880  yon   +576  (ROTADAN KOPUK)
   +4301 ms SOL      D/C/E/F   0   0   0 100  komut    0/ 880  yon   +577  (ROTADAN KOPUK)
   +4312 ms SOL      D/C/E/F   0   0   0  83  komut    0/ 880  yon   +578  (ROTADAN KOPUK)
   +4317 ms SOL_BIT  D/C/E/F   0   0   0  35  komut 1000/1000  yon   +579  (ROTADAN KOPUK)
   +4330 ms K        D/C/E/F   0   0   0   1  komut 1000/1000  yon   +580  (ROTADAN KOPUK)
   +4341 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +582  (ROTADAN KOPUK)
   +4352 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +584  (ROTADAN KOPUK)
   +4364 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +586  (ROTADAN KOPUK)
   +4375 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +587  (ROTADAN KOPUK)
   +4385 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +589  (ROTADAN KOPUK)
   +4396 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +590  (ROTADAN KOPUK)
   +4406 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +591  (ROTADAN KOPUK)
   +4416 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +591  (ROTADAN KOPUK)
   +4427 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +592  (ROTADAN KOPUK)
   +4438 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +593  (ROTADAN KOPUK)
   +4448 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +593  (ROTADAN KOPUK)
   +4458 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +594  (ROTADAN KOPUK)
   +4469 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +593  (ROTADAN KOPUK)
   +4479 ms K        D/C/E/F   0   0   2   8  komut 1000/1000  yon   +592  (ROTADAN KOPUK)
   +4491 ms K        D/C/E/F   0   2   7  13  komut 1000/1000  yon   +590  (ROTADAN KOPUK)
   +4502 ms K        D/C/E/F   0   1   9  21  komut 1000/1000  yon   +588  (ROTADAN KOPUK)
   +4512 ms K        D/C/E/F   0   1  13  27  komut 1000/1000  yon   +587  (ROTADAN KOPUK)
   +4522 ms K        D/C/E/F   0   0  14  25  komut 1000/1000  yon   +586  (ROTADAN KOPUK)
   +4533 ms K        D/C/E/F   0   0  16  24  komut 1000/1000  yon   +585  (ROTADAN KOPUK)
   +4544 ms K        D/C/E/F   0   0  16  22  komut 1000/1000  yon   +585  (ROTADAN KOPUK)
   +4555 ms K        D/C/E/F   0   0  14  22  komut 1000/1000  yon   +586  (ROTADAN KOPUK)
   +4565 ms K        D/C/E/F   0   0  12  20  komut 1000/1000  yon   +587  (ROTADAN KOPUK)
   +4575 ms K        D/C/E/F   0   0   8  14  komut 1000/1000  yon   +588  (ROTADAN KOPUK)
   +4586 ms K        D/C/E/F   0   0   4   3  komut 1000/1000  yon   +589  (ROTADAN KOPUK)
   +4596 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +590  (ROTADAN KOPUK)
   +4606 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +591  (ROTADAN KOPUK)
   +4617 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +592  (ROTADAN KOPUK)
   +4627 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +594  (ROTADAN KOPUK)
   +4638 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +595  (ROTADAN KOPUK)
   +4648 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +596  (ROTADAN KOPUK)
   +4658 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +596  (ROTADAN KOPUK)
   +4668 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +596  (ROTADAN KOPUK)
   +4679 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +596  (ROTADAN KOPUK)
   +4690 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +596  (ROTADAN KOPUK)
   +4702 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +596  (ROTADAN KOPUK)
   +4712 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +595  (ROTADAN KOPUK)
   +4723 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +595  (ROTADAN KOPUK)
   +4734 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +595  (ROTADAN KOPUK)
   +4745 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +594  (ROTADAN KOPUK)
   +4755 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +594  (ROTADAN KOPUK)
   +4765 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +594  (ROTADAN KOPUK)
   +4776 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +595  (ROTADAN KOPUK)
   +4789 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +595  (ROTADAN KOPUK)
   +4800 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +597  (ROTADAN KOPUK)
   +4810 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +598  (ROTADAN KOPUK)
   +4820 ms T        D/C/E/F   0   0  42   0  komut 1000/ 793  yon   +600  (ROTADAN KOPUK)
   +4830 ms T        D/C/E/F   0   0  42   0  komut 1000/ 940  yon   +601  (ROTADAN KOPUK)
   +4842 ms T        D/C/E/F   0   0  55   0  komut  877/1000  yon   +602  (ROTADAN KOPUK)
   +4853 ms T        D/C/E/F   0   0  55   0  komut  841/1000  yon   +603  (ROTADAN KOPUK)
   +4861 ms DUR      D/C/E/F   0   0  58   0  komut    0/   0  yon   +603  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X, 18.0 sn: K algisi yok, donus -, yon degisimi +9 -> duz gecti
- eleman 23 X, 20.7 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 17 X, 26.3 sn: K algisi yok, donus [('SOL', 2)], yon degisimi +10 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  699 |  4.8 /  1.3 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  710 |  6.6 /  1.8 |  6.6 | 3 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  474 | 34.1 / 12.4 |  3.7 | 1 |  54% | 1
 2 R90S  ->  1 L90S  |  316 |  663 | 21.2 /  6.5 |  5.1 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  529 | 40.5 / 13.0 |  4.1 | 3 |  66% | 1
33 L45S  -> 32 R90S  |  324 |  383 |  9.9 /  3.3 | 20.0 | 0 |  33% | 0
32 R90S  -> 31 L90S  |  316 |  621 |  3.8 /  1.3 | 11.5 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  410 | 17.1 /  4.8 |  9.2 | 0 |  20% | 1
30 R90S  -> 29 L45S  |  324 |  574 | 19.3 /  6.4 |  5.3 | 0 | 100% | 0
28 L90S  -> 27 X     |  344 |  398 | 39.2 / 14.9 |  4.6 | 2 |  38% | 2
24 L90C  -> 23 X     |  280 |  726 |  1.3 /  0.3 |  0.0 | 0 | 100% | 0
23 X     -> 22 R90C  |  452 |  725 |  0.5 /  0.1 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  716 |  1.7 /  0.5 |  0.0 | 0 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  433 | 39.2 / 14.2 |  4.9 | 1 |  53% | 1
17 X     -> 16 L90S  |  292 |  712 |  0.7 /  0.2 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.72 | SOL |  +87 |  451 | 10 L90C (-23) | kose | 1/81/94/92
  3.08 | SAG |  -81 |  467 | 9 R90C (-8) | kose | 93/90/90/3
  3.75 | SAG |  -67 |  377 | 8 R90C (-14) | kose | 91/92/80/20
  5.10 | SOL |  +79 |  415 | 7 L90C (-15) | kose | 0/88/91/87
  6.58 | SOL |  +83 |  415 | 5 L90C (-23) | kose | 33/0/97/100
  7.44 | SOL |  +62 |  369 | 4 L60S (-16) | kose | 31/3/83/85
  8.12 | SAG |  -24 |  247 | 4 L60S (+245) | ters_kipirti | 92/89/96/28
  8.64 | SAG |  -58 |  391 | 3 R60S (+11) | kose | 92/82/63/1
  9.37 | SAG | -103 |  616 | 2 R90S (-15) | kose | 91/92/34/14
 10.43 | SOL | +104 |  552 | 1 L90S (-40) | kose | 16/84/37/94
 11.19 | SAG |  -29 |  294 | 1 L90S (+188) | ters_kipirti | 83/87/90/22
 12.20 | SOL |  +98 |  519 | 34 L90S (-16) | kose | 17/88/67/83
 13.06 | SOL |  +29 |  238 | 33 L45S (+36) | kose | 23/100/94/88
 13.39 | SAG |  -80 |  413 | 32 R90S (-36) | kose | 77/77/0/32
 14.14 | SOL |  +84 |  483 | 31 L90S (-38) | kose | 21/37/0/82
 14.81 | SAG | -120 |  684 | 31 L90S (+176) | TERS | 95/85/83/0
 15.91 | SOL |  +47 |  293 | 29 L45S (-35) | kose | 12/79/100/100
 16.72 | SOL | +104 |  548 | 28 L90S (-16) | kose | 14/75/87/100
 17.50 | SAG |  -29 |  279 | 28 L90S (+160) | ters_kipirti | 83/82/98/33
 17.92 | SOL |   +4 |   43 | 27 X (-107) | kavsakta | 16/0/100/100
 18.43 | SOL |  +79 |  400 | 26 L90C (-13) | kose | 5/75/100/90
 19.02 | SOL |  +68 |  347 | 25 L90C (-86) | kose | 26/36/97/97
 19.57 | SOL |  +74 |  366 | 24 L90C (-62) | kose | 18/51/82/97
 20.18 | SOL |   +2 |   30 | 24 L90C (+147) | kose | 12/2/100/89
 21.41 | SAG |  -76 |  440 | 22 R90C (-11) | kose | 98/95/82/14
 22.37 | SOL |  +89 |  463 | 21 L90C (-16) | kose | 19/44/93/90
 23.00 | SOL |  +50 |  264 | 20 L90C (+30) | kose | 12/58/100/100
 24.29 | SOL | +107 |  576 | 19 L90S (-47) | kose | 24/78/40/90
 25.00 | SAG |  -28 |  208 | 19 L90S (+154) | ters_kipirti | 89/85/93/20
 25.50 | SAG | -101 |  617 | 18 R90S (-37) | kose | 100/98/42/10
 26.35 | SOL |   +2 |   21 | 17 X (-70) | kavsakta | 2/10/100/92
 26.91 | SOL | +105 |  556 | 16 L90S (-8) | kose | 17/85/67/97
 27.62 | SAG |  -23 |  206 | 16 L90S (+155) | ters_kipirti | 78/82/88/33
 28.87 | SAG |   +1 |   36 | 15 L90S (+24) | ters_kipirti | 96/92/95/18
 29.30 | SAG |   +0 |   15 | 15 L90S (+32) | ters_kipirti | 97/95/100/2
 29.98 | SAG | -142 |  797 | 15 L90S (+32) | TERS | 88/99/100/7
 31.90 | SAG |  -39 |  369 | - | kopukken | 90/19/26/17
 32.36 | SOL |   +4 |   49 | - | kopukken | 0/0/0/100

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 38 tetik, 13 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.72 | Sol | 1 | 81 | Yay | S viraj sonu |
| 2 | 3.08 | Sağ | 3 | 90 | Yay | S viraj 2 |
| 3 | 3.75 | Sağ | 20 | 80 | Yay | S viraj 1 |
| 4 | 5.10 | Sol | 0 | 88 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.58 | Sol | 33 | 0 | Keskin | sağ üst yuvarlak köşe |
| 6 | 7.44 | Sol | 31 | 3 | Keskin | çapraz sonu |
| 7 | 8.12 | Sağ | 28 | 96 | Yay | çapraz sonu |
| 8 | 8.64 | Sağ | 1 | 63 | Yay | çapraz başlangıcı |
| 9 | 9.37 | Sağ | 14 | 34 | Keskin | iç basamak |
| 10 | 10.43 | Sol | 16 | 84 | Yay | üst kenar sonu köşesi |
| 11 | 11.19 | Sağ | 22 | 90 | Yay | üst kenar sonu köşesi |
| 12 | 12.20 | Sol | 17 | 88 | Yay | sol üst köşe (bitişten önce) |
| 13 | 13.06 | Sol | 23 | 100 | Yay | zikzak çıkışı |
| 14 | 13.39 | Sağ | 32 | 0 | Keskin | zikzak 3. köşe |
| 15 | 14.14 | Sol | 21 | 37 | Keskin | zikzak 2. köşe |
| 16 | 14.81 | Sağ | 0 | 83 | Yay | zikzak 2. köşe |
| 17 | 15.91 | Sol | 12 | 79 | Yay | zikzak girişi |
| 18 | 16.72 | Sol | 14 | 75 | Yay | sol kenar köşesi |
| 19 | 17.50 | Sağ | 33 | 98 | Yay | sol kenar köşesi |
| 20 | 17.92 | Sol | 16 | 0 | Keskin | yuvarlak kare kavşağı (2. geçiş) |
| 21 | 18.43 | Sol | 5 | 75 | Yay | yuvarlak kare 3. köşe |
| 22 | 19.02 | Sol | 26 | 36 | Keskin | yuvarlak kare 2. köşe |
| 23 | 19.57 | Sol | 18 | 51 | Yay | yuvarlak kare 1. köşe |
| 24 | 20.18 | Sol | 12 | 2 | Keskin | yuvarlak kare 1. köşe |
| 25 | 21.41 | Sağ | 14 | 82 | Yay | yuvarlak kare girişi |
| 26 | 22.37 | Sol | 19 | 44 | Keskin | sol alt yuvarlak köşe 2 |
| 27 | 23.00 | Sol | 12 | 58 | Yay | sol alt yuvarlak köşe |
| 28 | 24.29 | Sol | 24 | 78 | Yay | alt basamak |
| 29 | 25.00 | Sağ | 20 | 93 | Yay | alt basamak |
| 30 | 25.50 | Sağ | 10 | 42 | Keskin | kare çıkışı |
| 31 | 26.35 | Sol | 2 | 10 | Keskin | sağ kare kavşağı (2. geçiş) |
| 32 | 26.91 | Sol | 17 | 85 | Yay | sağ kare 3. köşe |
| 33 | 27.62 | Sağ | 33 | 88 | Yay | sağ kare 3. köşe |
| 34 | 28.87 | Sağ | 18 | 95 | Yay | sağ kare 2. köşe |
| 35 | 29.30 | Sağ | 2 | 100 | Yay | sağ kare 2. köşe |
| 36 | 29.98 | Sağ | 7 | 100 | Yay | sağ kare 2. köşe |
| 37 | 31.90 | Sağ | 17 | 26 | Keskin | Konum belirsiz |
| 38 | 32.36 | Sol | 0 | 0 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.08 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.08 | 0.08 | Sol | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.71 | 1.71 | Sol | 39 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.75 | 1.75 | Sol | 36 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.09 | 2.10 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.13 | 2.13 | Sol | 66 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.08 | 3.08 | Sağ | 35 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.11 | 3.11 | Sağ | 43 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.44 | 3.46 | Sağ | 9 | altı | S viraj 1 | Yeni dönüş yok |
| 3.48 | 3.50 | Sağ | 8 | altı | S viraj 1 | Yeni dönüş yok |
| 3.69 | 3.69 | Sağ | 74 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.74 | 3.75 | Sağ | 20 | altı | S viraj 1 | 3.75 sn dönüş başladı (okuma 20), 67° / 377 ms |
| 3.79 | 3.80 | Sağ | 34 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.02 | 4.03 | Sağ | 15 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.07 | 4.08 | Sağ | 25 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.12 | 5.13 | Sol | 28 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.24 | 5.25 | Sağ | 10 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.46 | 5.47 | Sol | 27 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.50 | 5.51 | Sol | 19 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.55 | 5.55 | Sağ | 45 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.64 | 5.66 | Sol | 73 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.58 | 6.58 | Sol | 33 | altı | sağ üst yuvarlak köşe | 6.58 sn dönüş başladı (okuma 33), 83° / 415 ms |
| 6.62 | 6.62 | Sol | 67 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.91 | 6.91 | Sol | 61 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.95 | 6.96 | Sol | 10 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.21 | 7.22 | Sağ | 74 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.21 | 7.25 | Sol | 70 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.25 | 7.25 | Sağ | 74 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.37 | 7.42 | Sağ | 66 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.42 | 7.44 | Sol | 31 | altı | çapraz sonu | 7.44 sn dönüş başladı (okuma 31), 62° / 369 ms, keskin köşe |
| 7.48 | 7.48 | Sol | 46 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.72 | 7.73 | Sol | 23 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.76 | 7.77 | Sol | 21 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.10 | 8.13 | Sağ | 16 | altı | çapraz sonu | 8.12 sn dönüş başladı (okuma 28), 24° / 247 ms, keskin köşe |
| 8.26 | 8.30 | Sağ | 8 | altı | çapraz sonu ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.63 | 8.63 | Sağ | 42 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.66 | 8.67 | Sağ | 14 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.93 | 8.94 | Sağ | 23 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.98 | 8.98 | Sağ | 61 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.20 | 9.21 | Sağ | 72 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.36 | 9.37 | Sağ | 14 | altı | iç basamak | 9.37 sn dönüş başladı (okuma 14), 103° / 616 ms, keskin köşe |
| 9.39 | 9.39 | Sağ | 26 | altı | iç basamak | Yeni dönüş yok |
| 9.90 | 9.90 | Sağ | 50 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.93 | 9.93 | Sağ | 45 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 10.10 | 10.10 | Sağ | 74 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 10.12 | 10.12 | Sağ | 73 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 10.43 | 10.43 | Sol | 16 | altı | üst kenar sonu köşesi | 10.43 sn dönüş başladı (okuma 16), 104° / 552 ms, keskin köşe |
| 10.45 | 10.46 | Sol | 11 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.91 | 10.91 | Sol | 36 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.10 | 11.20 | Sağ | 9 | altı | üst kenar sonu köşesi | 11.19 sn dönüş başladı (okuma 22), 29° / 294 ms, keskin köşe |
| 11.26 | 11.35 | Sağ | 15 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.40 | 11.49 | Sağ | 9 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.46 | 11.51 | Sol | 71 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.87 | 11.87 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.03 | 12.03 | Sol | 74 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.05 | 12.10 | Sağ | 69 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.20 | 12.20 | Sol | 17 | altı | sol üst köşe (bitişten önce) | 12.20 sn dönüş başladı (okuma 17), 98° / 519 ms, keskin köşe |
| 12.22 | 12.23 | Sol | 8 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.27 | 12.27 | Sağ | 69 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.46 | 12.48 | Sağ | 71 | üstü veya eşit | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 12.49 | 12.49 | Sol | 73 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 12.64 | 12.64 | Sol | 49 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 12.67 | 12.67 | Sol | 16 | altı | zikzak çıkışı | Yeni dönüş yok |
| 13.04 | 13.07 | Sol | 9 | altı | zikzak çıkışı | 13.06 sn dönüş başladı (okuma 23), 29° / 238 ms, keskin köşe |
| 13.21 | 13.23 | Sol | 9 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 13.37 | 13.40 | Sağ | 12 | altı | zikzak 3. köşe | 13.39 sn dönüş başladı (okuma 32), 80° / 413 ms, keskin köşe |
| 13.43 | 13.46 | Sağ | 9 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 13.68 | 13.71 | Sağ | 12 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.74 | 13.76 | Sağ | 13 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.93 | 13.93 | Sol | 73 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 14.14 | 14.14 | Sol | 21 | altı | zikzak 2. köşe | 14.14 sn dönüş başladı (okuma 21), 84° / 483 ms, keskin köşe |
| 14.16 | 14.17 | Sol | 10 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 14.54 | 14.54 | Sol | 56 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.58 | 14.58 | Sol | 12 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 14.80 | 14.80 | Sağ | 34 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 14.83 | 14.84 | Sağ | 17 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 15.39 | 15.40 | Sağ | 33 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.44 | 15.44 | Sağ | 42 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.72 | 15.72 | Sağ | 74 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.76 | 15.76 | Sağ | 73 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 15.90 | 15.91 | Sol | 12 | altı | zikzak girişi | 15.91 sn dönüş başladı (okuma 12), 47° / 293 ms, keskin köşe |
| 15.97 | 15.98 | Sol | 22 | altı | zikzak girişi | Yeni dönüş yok |
| 16.07 | 16.14 | Sol | 14 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 16.72 | 16.72 | Sol | 14 | altı | sol kenar köşesi | 16.72 sn dönüş başladı (okuma 14), 104° / 548 ms, keskin köşe |
| 16.74 | 16.75 | Sol | 11 | altı | sol kenar köşesi | Yeni dönüş yok |
| 17.19 | 17.19 | Sol | 69 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.21 | 17.23 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.49 | 17.51 | Sağ | 11 | altı | sol kenar köşesi | 17.50 sn dönüş başladı (okuma 33), 29° / 279 ms, keskin köşe |
| 17.57 | 17.67 | Sağ | 10 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.71 | 17.73 | Sağ | 29 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.90 | 17.92 | Sol | 16 | altı | yuvarlak kare kavşağı (2. geçiş) | 17.92 sn dönüş başladı (okuma 16), 4° / 43 ms |
| 17.95 | 17.96 | Sağ | 28 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.96 | 17.97 | Sol | 31 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 18.00 | 18.01 | Sağ | 29 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 18.42 | 18.42 | Sol | 41 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 18.46 | 18.47 | Sol | 17 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.73 | 18.74 | Sol | 16 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.78 | 18.78 | Sol | 37 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 19.01 | 19.02 | Sol | 26 | altı | yuvarlak kare 2. köşe | 19.02 sn dönüş başladı (okuma 26), 68° / 347 ms |
| 19.07 | 19.08 | Sol | 44 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 19.26 | 19.27 | Sol | 19 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 19.31 | 19.34 | Sol | 9 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 19.57 | 19.57 | Sol | 18 | altı | yuvarlak kare 1. köşe | 19.57 sn dönüş başladı (okuma 18), 74° / 366 ms |
| 19.62 | 19.64 | Sol | 32 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 19.85 | 19.87 | Sol | 12 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.90 | 19.90 | Sol | 33 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.17 | 20.18 | Sol | 12 | altı | yuvarlak kare 1. köşe | 20.18 sn dönüş başladı (okuma 12), 2° / 30 ms |
| 20.20 | 20.21 | Sağ | 10 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.21 | 20.21 | Sol | 43 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.23 | 20.24 | Sağ | 19 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 21.05 | 21.05 | Sağ | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 21.40 | 21.41 | Sağ | 14 | altı | yuvarlak kare girişi | 21.41 sn dönüş başladı (okuma 14), 76° / 440 ms |
| 21.44 | 21.45 | Sağ | 20 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.75 | 21.76 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.80 | 21.80 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.99 | 21.99 | Sağ | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 22.36 | 22.37 | Sol | 19 | altı | sol alt yuvarlak köşe 2 | 22.37 sn dönüş başladı (okuma 19), 89° / 463 ms |
| 22.40 | 22.41 | Sol | 16 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 22.73 | 22.75 | Sol | 33 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.80 | 22.82 | Sol | 18 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.99 | 23.00 | Sol | 12 | altı | sol alt yuvarlak köşe | 23.00 sn dönüş başladı (okuma 12), 50° / 264 ms |
| 23.04 | 23.06 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 23.15 | 23.18 | Sol | 13 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 23.22 | 23.22 | Sol | 46 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 24.29 | 24.29 | Sol | 24 | altı | alt basamak | 24.29 sn dönüş başladı (okuma 24), 107° / 576 ms, keskin köşe |
| 24.32 | 24.32 | Sol | 63 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 24.79 | 24.79 | Sol | 31 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 24.82 | 24.82 | Sol | 35 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 24.95 | 25.01 | Sağ | 11 | altı | alt basamak | 25.00 sn dönüş başladı (okuma 20), 28° / 208 ms, keskin köşe |
| 25.12 | 25.14 | Sağ | 13 | altı | alt basamak sonrası | Yeni dönüş yok |
| 25.49 | 25.50 | Sağ | 10 | altı | kare çıkışı | 25.50 sn dönüş başladı (okuma 10), 101° / 617 ms, keskin köşe |
| 25.52 | 25.52 | Sağ | 23 | altı | kare çıkışı | Yeni dönüş yok |
| 26.03 | 26.03 | Sağ | 9 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 26.06 | 26.06 | Sağ | 34 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 26.37 | 26.37 | Sağ | 18 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 26.37 | 26.38 | Sol | 12 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 26.39 | 26.41 | Sağ | 9 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 26.91 | 26.91 | Sol | 17 | altı | sağ kare 3. köşe | 26.91 sn dönüş başladı (okuma 17), 105° / 556 ms, keskin köşe |
| 26.94 | 26.94 | Sol | 20 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 27.38 | 27.39 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 27.41 | 27.43 | Sol | 13 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 27.57 | 27.64 | Sağ | 14 | altı | sağ kare 3. köşe | 27.62 sn dönüş başladı (okuma 33), 23° / 206 ms, keskin köşe |
| 27.75 | 27.77 | Sağ | 17 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 27.80 | 27.80 | Sol | 42 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 27.82 | 27.83 | Sol | 10 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 28.85 | 28.87 | Sağ | 18 | altı | sağ kare 2. köşe | 28.87 sn dönüş başladı (okuma 18), 1° / 36 ms, keskin köşe |
| 28.89 | 28.89 | Sağ | 20 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 28.90 | 28.90 | Sol | 22 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 28.93 | 28.93 | Sol | 48 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 29.29 | 29.29 | Sağ | 44 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 29.32 | 29.32 | Sol | 33 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 29.97 | 29.97 | Sağ | 57 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 30.00 | 30.02 | Sağ | 15 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 30.08 | 30.08 | Sol | 28 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 30.10 | 30.10 | Sol | 31 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 30.69 | 30.70 | Sağ | 21 | altı | Konum belirsiz | Yeni dönüş yok |
| 30.74 | 30.74 | Sağ | 29 | altı | Konum belirsiz | Yeni dönüş yok |
| 30.78 | 30.78 | Sol | 10 | altı | Konum belirsiz | Yeni dönüş yok |
| 30.81 | 30.81 | Sol | 43 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 31.90 | 31.90 | Sağ | 17 | altı | Konum belirsiz | 31.90 sn dönüş başladı (okuma 17), 39° / 369 ms |
| 31.93 | 31.94 | Sağ | 19 | altı | Konum belirsiz | Yeni dönüş yok |
| 32.02 | 32.02 | Sol | 15 | altı | Konum belirsiz | Yeni dönüş yok |
| 32.06 | 32.07 | Sağ | 14 | altı | Konum belirsiz | Yeni dönüş yok |
| 32.24 | 32.26 | Sağ | 14 | altı | Konum belirsiz | Yeni dönüş yok |
| 32.41 | 32.41 | Sağ | 35 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 32.57 | 32.66 | Sağ | 8 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.1, 8 R90C 3.8, 7 L90C 5.1, 6 GAP 6.0, 5 L90C 6.6, 4 L60S 7.5, 3 R60S 8.6, 2 R90S 9.4, 1 L90S 10.5, 34 L90S 12.3, 33 L45S 12.7, 32 R90S 13.5, 31 L90S 14.2, 30 R90S 15.0, 29 L45S 16.0, 28 L90S 16.8, 27 X 18.1, 26 L90C 18.4, 25 L90C 19.1, 24 L90C 19.7, 23 X 20.8, 22 R90C 21.4, 21 L90C 22.4, 20 L90C 23.0, 19 L90S 24.4, 18 R90S 25.6, 17 X 26.5, 16 L90S 27.0, 15 L90S 28.0

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test13/2026-12-01-kuzeyking-yarisma-saha-gap-test13_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test13/2026-12-01-kuzeyking-yarisma-saha-gap-test13_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test13/2026-12-01-kuzeyking-yarisma-saha-gap-test13_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test13/2026-12-01-kuzeyking-yarisma-saha-gap-test13_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test13/2026-12-01-kuzeyking-yarisma-saha-gap-test13_olay1.png
- docs/analiz/kuzeyking_yarisma_gap_test13/2026-12-01-kuzeyking-yarisma-saha-gap-test13_olay2.png
