# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test18

Kaynak: YOGUN bellek kaydi (2454 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 98, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 4.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 12480 / 14096 mm ilerledi).
Son durum: DUR. Donus 33 (kose 25, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 5, TERS 1), donuslerde toplam 12.3 sn. Ani teker komut degisimi 139 (5.0/sn).

## Kritik olaylar

### 1. TERS_DONUS  (13.30 - 13.81 sn)
Yer: rota 6505 mm: onceki eleman 31 L90S (149 mm geride), sonraki 30 R90S (167 mm ileride)
- robot SAG dondu (-89 derece, 507 ms); burada beklenen eleman 31 L90S (+91 derece)
- donusu tetikleyen okuma D/C/E/F = 100/97/100/27
- olaydan once cizgi: -136 ms robotun SAGINDA 14 mm, -125 ms robotun SAGINDA 19 mm, -28 ms robotun SAGINDA 40 mm, -16 ms robotun SAGINDA 40 mm, -4 ms robotun SAGINDA 40 mm
- olaydan onceki 10 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -113 ms T        D/C/E/F 100 100  88  91  komut  957/ 922  yon   +239 rota   +228 hata  +12  rota  6430 mm
    -100 ms T        D/C/E/F 100 100  94  94  komut  936/ 943  yon   +239 rota   +228 hata  +11  rota  6438 mm
     -89 ms T        D/C/E/F 100 100 100  90  komut  915/ 964  yon   +239 rota   +228 hata  +11  rota  6444 mm
     -75 ms T        D/C/E/F 100 100 100  93  komut  941/ 938  yon   +239 rota   +228 hata  +11  rota  6454 mm
     -64 ms T        D/C/E/F 100 100 100  89  komut  961/ 918  yon   +239 rota   +228 hata  +11  rota  6461 mm
     -52 ms T        D/C/E/F 100 100 100  91  komut  966/ 913  yon   +239 rota   +228 hata  +11  rota  6469 mm
     -41 ms T        D/C/E/F 100 100 100  85  komut  961/ 918  yon   +239 rota   +228 hata  +12  rota  6478 mm
     -28 ms T        D/C/E/F 100 100 100  72  komut 1000/ 849  yon   +239 rota   +228 hata  +12  rota  6485 mm
     -16 ms T        D/C/E/F 100 100 100  58  komut 1000/ 823  yon   +240 rota   +228 hata  +12  rota  6495 mm
      -4 ms T        D/C/E/F 100 100 100  39  komut 1000/ 793  yon   +240 rota   +228 hata  +12  rota  6502 mm
      +0 ms SAG_BAS  D/C/E/F 100  97 100  27  komut  880/-1000  yon   +240 rota   +228 hata  +12  rota  6505 mm
     +11 ms SAG      D/C/E/F 100  94 100  14  komut  880/-1000  yon   +240 rota   +228 hata  +12  rota  6511 mm
     +23 ms SAG      D/C/E/F  99  93 100   4  komut  880/-1000  yon   +240 rota   +228 hata  +12  rota  6520 mm
     +33 ms SAG      D/C/E/F  99  93 100   0  komut  880/-1000  yon   +240 rota   +228 hata  +12  rota  6526 mm
     +43 ms SAG      D/C/E/F 100  91 100   2  komut  880/   0  yon   +240 rota   +228 hata  +12  rota  6530 mm
     +54 ms SAG      D/C/E/F 100  92 100   1  komut  880/   0  yon   +240 rota   +228 hata  +12  rota  6531 mm
     +65 ms SAG      D/C/E/F  99  92  99   2  komut  880/   0  yon   +239 rota   +228 hata  +11  rota  6535 mm
     +75 ms SAG      D/C/E/F 100  91  99   2  komut  880/   0  yon   +239 rota   +228 hata  +11  rota  6539 mm
     +87 ms SAG      D/C/E/F  97  89 100  26  komut  880/   0  yon   +238 rota   +228 hata  +10  rota  6542 mm
    +100 ms SAG      D/C/E/F 100  91  98  59  komut  880/   0  yon   +237 rota   +228 hata   +9  rota  6547 mm
    +112 ms SAG      D/C/E/F 100  93 100  84  komut  880/   0  yon   +235 rota   +228 hata   +8  rota  6550 mm
    +124 ms SAG      D/C/E/F  96  91 100  91  komut  880/   0  yon   +234 rota   +228 hata   +6  rota  6556 mm
    +135 ms SAG      D/C/E/F 100  91 100  89  komut  880/   0  yon   +233 rota   +228 hata   +5  rota  6559 mm
    +145 ms SAG      D/C/E/F  99  93 100  92  komut  880/   0  yon   +232 rota   +228 hata   +4  rota  6574 mm
    +157 ms SAG      D/C/E/F  94  94  99  91  komut  880/   0  yon   +230 rota   +228 hata   +2  rota  6602 mm
    +168 ms SAG      D/C/E/F 100  95 100  90  komut  880/   0  yon   +228 rota   +228 hata   +0  rota  6630 mm
    +179 ms SAG      D/C/E/F  98  94  99  91  komut  880/   0  yon   +227 rota   +228 hata   -1  rota  6651 mm
    +189 ms SAG      D/C/E/F 100  98 100  89  komut  880/   0  yon   +225 rota   +227 hata   -2  rota  6672 mm
    +200 ms SAG      D/C/E/F  97  99 100  90  komut  880/   0  yon   +223 rota   +226 hata   -3  rota  6675 mm
    +210 ms SAG      D/C/E/F 100  98 100  89  komut  880/   0  yon   +221 rota   +225 hata   -4  rota  6678 mm
    +222 ms SAG      D/C/E/F 100 100 100  90  komut  880/   0  yon   +218 rota   +224 hata   -5  rota  6681 mm
    +232 ms SAG      D/C/E/F  99 100 100  88  komut  880/   0  yon   +216 rota   +222 hata   -5  rota  6684 mm
    +242 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +214 rota   +220 hata   -5  rota  6687 mm
    +253 ms SAG      D/C/E/F 100 100 100  88  komut  880/   0  yon   +212 rota   +216 hata   -4  rota  6692 mm
    +264 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +209 rota   +212 hata   -2  rota  6695 mm
    +275 ms SAG      D/C/E/F 100 100 100  88  komut  880/   0  yon   +207 rota   +208 hata   -1  rota  6698 mm
    +286 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +204 rota   +203 hata   +2  rota  6701 mm
    +296 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +202 rota   +198 hata   +4  rota  6704 mm
    +306 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +199 rota   +198 hata   +1  rota  6704 mm
    +317 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +197 rota   +198 hata   -1  rota  6704 mm
    +328 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +194 rota   +192 hata   +2  rota  6708 mm
    +339 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +191 rota   +186 hata   +5  rota  6711 mm
    +349 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +189 rota   +184 hata   +5  rota  6712 mm
    +359 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +187 rota   +184 hata   +2  rota  6712 mm
    +370 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +184 rota   +184 hata   +0  rota  6712 mm
    +380 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +182 rota   +184 hata   -2  rota  6712 mm
    +391 ms SAG      D/C/E/F 100 100 100  88  komut  880/   0  yon   +179 rota   +184 hata   -5  rota  6712 mm
    +401 ms SAG      D/C/E/F 100 100 100  87  komut  880/   0  yon   +176 rota   +180 hata   -4  rota  6714 mm
    +411 ms SAG      D/C/E/F 100 100 100  74  komut  880/   0  yon   +174 rota   +174 hata   -0  rota  6717 mm
    +422 ms SAG      D/C/E/F  98 100 100  16  komut  880/   0  yon   +171 rota   +170 hata   +1  rota  6720 mm
    +434 ms SAG      D/C/E/F  98  98 100   2  komut  880/   0  yon   +169 rota   +169 hata   -1  rota  6720 mm
    +444 ms SAG      D/C/E/F  98  96 100   2  komut  880/   0  yon   +166 rota   +169 hata   -3  rota  6720 mm
    +456 ms SAG      D/C/E/F  97  95 100  18  komut  880/   0  yon   +163 rota   +166 hata   -3  rota  6722 mm
    +469 ms SAG      D/C/E/F  97  92 100  49  komut  880/   0  yon   +160 rota   +159 hata   +1  rota  6727 mm
    +479 ms SAG      D/C/E/F  97  92 100  84  komut  880/   0  yon   +158 rota   +156 hata   +1  rota  6728 mm
    +489 ms SAG      D/C/E/F  98  90  72  86  komut  880/   0  yon   +156 rota   +157 hata   -1  rota  6728 mm
    +497 ms SAG      D/C/E/F  98  90  33  86  komut  880/   0  yon   +154 rota   +157 hata   -3  rota  6728 mm
    +507 ms SAG_BIT  D/C/E/F  97  89   4  84  komut    0/1000  yon   +151 rota   +154 hata   -4  rota  6730 mm
    +519 ms T        D/C/E/F  96  89   1  84  komut    0/1000  yon   +148 rota   +150 hata   -2  rota  6733 mm
    +532 ms T        D/C/E/F  95  88  10  85  komut    0/1000  yon   +145 rota   +146 hata   -1  rota  6737 mm
    +542 ms T        D/C/E/F  95  88  44  84  komut    0/1000  yon   +143 rota   +144 hata   -0  rota  6740 mm
    +552 ms T        D/C/E/F  95  79  79  85  komut  632/1000  yon   +142 rota   +142 hata   -0  rota  6742 mm
```

### 2. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA  (25.38 - 27.66 sn)
Yer: rota 12401 mm: onceki eleman 15 L90S (245 mm geride), sonraki 13 X (359 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +82 derece farkli
- 300 mm robot yolunda rota 24 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -149 ms robotun SAGINDA 17 mm, -138 ms robotun SAGINDA 21 mm, -125 ms robotun SAGINDA 20 mm, -112 ms robotun SAGINDA 25 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -125 ms T        D/C/E/F 100  91  96  85  komut  864/1000  yon   +826 rota   +813 hata  +13  rota 12324 mm
    -112 ms T        D/C/E/F  98  93  96  83  komut  881/ 998  yon   +826 rota   +813 hata  +13  rota 12330 mm
    -100 ms T        D/C/E/F 100  96  96  86  komut  931/ 948  yon   +825 rota   +813 hata  +12  rota 12338 mm
     -89 ms T        D/C/E/F 100  99  96  85  komut  969/ 910  yon   +825 rota   +813 hata  +13  rota 12346 mm
     -76 ms T        D/C/E/F 100 100  96  83  komut  995/ 884  yon   +826 rota   +813 hata  +13  rota 12352 mm
     -62 ms T        D/C/E/F 100 100 100  84  komut  990/ 889  yon   +826 rota   +812 hata  +14  rota 12360 mm
     -49 ms T        D/C/E/F 100 100 100  85  komut  978/ 901  yon   +827 rota   +812 hata  +14  rota 12368 mm
     -37 ms T        D/C/E/F 100 100 100  90  komut  968/ 911  yon   +827 rota   +812 hata  +15  rota 12376 mm
     -24 ms T        D/C/E/F 100 100 100  86  komut  965/ 914  yon   +827 rota   +812 hata  +15  rota 12384 mm
     -12 ms T        D/C/E/F  99 100 100  86  komut  953/ 926  yon   +827 rota   +812 hata  +15  rota 12392 mm
      +0 ms T        D/C/E/F 100 100 100  88  komut  953/ 926  yon   +827 rota   +814 hata  +14  rota 12401 mm
     +11 ms T        D/C/E/F 100 100 100  87  komut  952/ 927  yon   +827 rota   +816 hata  +12  rota 12407 mm
     +23 ms T        D/C/E/F 100 100 100  87  komut  954/ 925  yon   +828 rota   +821 hata   +6  rota 12416 mm
     +37 ms T        D/C/E/F 100 100 100  86  komut  953/ 926  yon   +828 rota   +830 hata   -2  rota 12424 mm
     +49 ms T        D/C/E/F 100 100 100  88  komut  964/ 915  yon   +828 rota   +830 hata   -2  rota 12424 mm
     +61 ms T        D/C/E/F 100 100 100  87  komut  967/ 912  yon   +828 rota   +830 hata   -2  rota 12424 mm
     +74 ms T        D/C/E/F 100 100 100  87  komut  965/ 914  yon   +828 rota   +830 hata   -2  rota 12424 mm
     +86 ms T        D/C/E/F 100 100 100  87  komut  959/ 920  yon   +828 rota   +830 hata   -1  rota 12424 mm
     +98 ms T        D/C/E/F 100 100 100  87  komut  965/ 914  yon   +829 rota   +830 hata   -1  rota 12424 mm
    +126 ms T        D/C/E/F 100 100 100  89  komut  963/ 916  yon   +829 rota   +830 hata   -1  rota 12424 mm
    +138 ms T        D/C/E/F 100 100 100  89  komut  956/ 923  yon   +829 rota   +830 hata   -1  rota 12424 mm
    +150 ms T        D/C/E/F 100 100 100  87  komut  957/ 922  yon   +829 rota   +830 hata   -1  rota 12424 mm
    +162 ms T        D/C/E/F 100 100 100  87  komut  959/ 920  yon   +829 rota   +830 hata   -0  rota 12424 mm
    +175 ms T        D/C/E/F 100 100 100  87  komut  959/ 920  yon   +830 rota   +830 hata   -0  rota 12424 mm
    +188 ms T        D/C/E/F 100  95 100  87  komut  965/ 914  yon   +830 rota   +830 hata   -0  rota 12424 mm
    +200 ms T        D/C/E/F 100  94 100  87  komut  945/ 934  yon   +830 rota   +830 hata   +0  rota 12424 mm
    +213 ms T        D/C/E/F  99  94 100  88  komut  926/ 953  yon   +830 rota   +830 hata   +0  rota 12424 mm
    +225 ms T        D/C/E/F  98  92 100  88  komut  930/ 949  yon   +830 rota   +830 hata   +1  rota 12424 mm
    +239 ms T        D/C/E/F 100  91 100  88  komut  933/ 946  yon   +831 rota   +830 hata   +1  rota 12424 mm
    +251 ms T        D/C/E/F 100  92 100  88  komut  930/ 949  yon   +831 rota   +830 hata   +1  rota 12424 mm
    +264 ms T        D/C/E/F 100  92  99  87  komut  944/ 935  yon   +831 rota   +830 hata   +1  rota 12424 mm
    +274 ms T        D/C/E/F  99  91  97  86  komut  958/ 921  yon   +832 rota   +830 hata   +2  rota 12424 mm
    +285 ms T        D/C/E/F  99  92  97  85  komut  998/ 881  yon   +832 rota   +830 hata   +2  rota 12424 mm
    +298 ms T        D/C/E/F  98  90  98  84  komut  947/ 932  yon   +832 rota   +830 hata   +2  rota 12424 mm
    +308 ms T        D/C/E/F  99  92  97  85  komut  968/ 911  yon   +832 rota   +830 hata   +3  rota 12424 mm
    +320 ms T        D/C/E/F 100  92  97  86  komut  996/ 883  yon   +833 rota   +830 hata   +3  rota 12424 mm
    +333 ms T        D/C/E/F 100  93  98  86  komut  978/ 901  yon   +833 rota   +830 hata   +3  rota 12424 mm
    +343 ms T        D/C/E/F 100  94  97  86  komut  971/ 908  yon   +833 rota   +830 hata   +4  rota 12424 mm
    +356 ms T        D/C/E/F 100  96  98  85  komut  969/ 910  yon   +834 rota   +830 hata   +4  rota 12424 mm
    +367 ms T        D/C/E/F 100  97  97  85  komut  966/ 913  yon   +834 rota   +830 hata   +4  rota 12424 mm
    +380 ms T        D/C/E/F 100  97  96  84  komut  973/ 906  yon   +834 rota   +830 hata   +4  rota 12424 mm
    +393 ms T        D/C/E/F 100  98  97  83  komut  973/ 906  yon   +834 rota   +830 hata   +5  rota 12424 mm
    +405 ms T        D/C/E/F 100 100  97  83  komut  973/ 906  yon   +835 rota   +830 hata   +5  rota 12424 mm
    +418 ms T        D/C/E/F 100 100  99  84  komut  979/ 900  yon   +835 rota   +830 hata   +5  rota 12424 mm
    +430 ms T        D/C/E/F 100 100 100  83  komut  978/ 901  yon   +835 rota   +830 hata   +6  rota 12424 mm
    +444 ms T        D/C/E/F 100 100 100  84  komut  973/ 906  yon   +836 rota   +830 hata   +6  rota 12424 mm
    +456 ms T        D/C/E/F 100 100 100  85  komut  976/ 903  yon   +836 rota   +830 hata   +6  rota 12424 mm
    +469 ms T        D/C/E/F 100 100 100  85  komut  966/ 913  yon   +836 rota   +842 hata   -6  rota 12432 mm
    +482 ms T        D/C/E/F  99 100 100  85  komut  963/ 916  yon   +836 rota   +842 hata   -6  rota 12432 mm
    +494 ms T        D/C/E/F 100 100 100  85  komut  960/ 919  yon   +837 rota   +842 hata   -6  rota 12432 mm
    +507 ms T        D/C/E/F 100 100 100  85  komut  961/ 918  yon   +837 rota   +842 hata   -6  rota 12432 mm
    +519 ms T        D/C/E/F  99 100 100  85  komut  958/ 921  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +532 ms T        D/C/E/F  98 100 100  86  komut  960/ 919  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +545 ms T        D/C/E/F  99 100 100  86  komut  958/ 921  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +558 ms T        D/C/E/F  97 100 100  84  komut  962/ 917  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +569 ms T        D/C/E/F  97 100 100  84  komut  963/ 916  yon   +838 rota   +842 hata   -5  rota 12432 mm
    +582 ms T        D/C/E/F  97 100 100  83  komut  968/ 911  yon   +838 rota   +842 hata   -4  rota 12432 mm
    +594 ms T        D/C/E/F  97 100 100  66  komut 1000/ 832  yon   +838 rota   +842 hata   -4  rota 12432 mm
    +606 ms SAG_BAS  D/C/E/F  98 100 100  24  komut  880/-1000  yon   +838 rota   +842 hata   -4  rota 12432 mm
    +616 ms SAG      D/C/E/F  94 100 100   1  komut  880/-1000  yon   +839 rota   +842 hata   -4  rota 12432 mm
    +626 ms SAG      D/C/E/F  94  98 100   5  komut  880/-1000  yon   +839 rota   +842 hata   -3  rota 12432 mm
    +637 ms SAG      D/C/E/F  96  96  65  43  komut  880/-1000  yon   +839 rota   +842 hata   -3  rota 12432 mm
    +647 ms SAG      D/C/E/F  94  94  14  79  komut  880/   0  yon   +839 rota   +842 hata   -3  rota 12432 mm
    +658 ms SAG      D/C/E/F  93  56   3  79  komut  880/   0  yon   +839 rota   +842 hata   -3  rota 12432 mm
    +669 ms SAG      D/C/E/F  92  10  17  86  komut  880/   0  yon   +839 rota   +842 hata   -3  rota 12432 mm
    +679 ms SAG      D/C/E/F  80   0  63  82  komut  880/   0  yon   +839 rota   +842 hata   -4  rota 12432 mm
    +689 ms SAG_BIT  D/C/E/F   2  13  99  84  komut  940/ 940  yon   +838 rota   +842 hata   -4  rota 12432 mm
    +700 ms T        D/C/E/F   0  55  98  83  komut  340/1000  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +713 ms T        D/C/E/F  29  88  97  86  komut  747/1000  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +726 ms T        D/C/E/F  73  89  96  86  komut  814/1000  yon   +836 rota   +842 hata   -7  rota 12432 mm
    +736 ms T        D/C/E/F  91  89  96  88  komut  803/1000  yon   +835 rota   +842 hata   -7  rota 12432 mm
    +746 ms T        D/C/E/F  93  90  96  88  komut  822/1000  yon   +834 rota   +842 hata   -8  rota 12432 mm
    +758 ms T        D/C/E/F  97  91  96  88  komut  886/ 993  yon   +834 rota   +842 hata   -9  rota 12432 mm
    +770 ms T        D/C/E/F 100  92  96  86  komut  967/ 912  yon   +833 rota   +842 hata   -9  rota 12432 mm
    +783 ms T        D/C/E/F 100  93  95  87  komut  978/ 901  yon   +834 rota   +842 hata   -9  rota 12432 mm
    +795 ms T        D/C/E/F 100  95  96  86  komut 1000/ 877  yon   +834 rota   +842 hata   -8  rota 12432 mm
    +808 ms T        D/C/E/F  96  92  97  87  komut  991/ 888  yon   +834 rota   +842 hata   -8  rota 12432 mm
    +820 ms T        D/C/E/F  98  94  97  86  komut  983/ 896  yon   +835 rota   +842 hata   -7  rota 12432 mm
    +832 ms T        D/C/E/F  97  95  98  90  komut  970/ 909  yon   +835 rota   +842 hata   -7  rota 12432 mm
    +842 ms T        D/C/E/F  97  96  99  89  komut  964/ 915  yon   +835 rota   +842 hata   -7  rota 12432 mm
    +853 ms T        D/C/E/F  95 100  98  90  komut  958/ 921  yon   +836 rota   +842 hata   -7  rota 12432 mm
    +873 ms T        D/C/E/F  95  97  99  91  komut  959/ 920  yon   +836 rota   +842 hata   -6  rota 12432 mm
    +885 ms T        D/C/E/F  97  98 100  89  komut  959/ 920  yon   +836 rota   +842 hata   -6  rota 12432 mm
    +898 ms T        D/C/E/F  95  98 100  90  komut  956/ 923  yon   +836 rota   +842 hata   -6  rota 12432 mm
    +911 ms T        D/C/E/F  95 100 100  89  komut  964/ 915  yon   +836 rota   +842 hata   -6  rota 12432 mm
    +923 ms T        D/C/E/F  94 100 100  89  komut  965/ 914  yon   +837 rota   +842 hata   -6  rota 12432 mm
    +935 ms T        D/C/E/F  95 100 100  90  komut  963/ 916  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +947 ms T        D/C/E/F  95 100 100  89  komut  970/ 909  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +957 ms T        D/C/E/F  93 100 100  90  komut  963/ 916  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +969 ms T        D/C/E/F  94 100 100  89  komut  959/ 920  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +982 ms T        D/C/E/F  93 100 100  88  komut  965/ 914  yon   +837 rota   +842 hata   -5  rota 12432 mm
    +994 ms T        D/C/E/F  95 100 100  87  komut  979/ 900  yon   +838 rota   +842 hata   -4  rota 12432 mm
   +1004 ms T        D/C/E/F  93 100 100  87  komut  970/ 909  yon   +838 rota   +842 hata   -4  rota 12432 mm
   +1017 ms T        D/C/E/F  93 100 100  88  komut  968/ 911  yon   +838 rota   +842 hata   -4  rota 12432 mm
   +1029 ms T        D/C/E/F  93 100 100  87  komut  972/ 907  yon   +838 rota   +842 hata   -4  rota 12432 mm
   +1042 ms T        D/C/E/F  94 100 100  88  komut  972/ 907  yon   +839 rota   +842 hata   -3  rota 12432 mm
   +1055 ms T        D/C/E/F  95 100 100  88  komut  962/ 917  yon   +839 rota   +842 hata   -3  rota 12432 mm
   +1067 ms T        D/C/E/F  96 100 100  87  komut  963/ 916  yon   +839 rota   +842 hata   -3  rota 12432 mm
   +1079 ms T        D/C/E/F  97 100 100  87  komut  970/ 909  yon   +839 rota   +842 hata   -3  rota 12432 mm
   +1092 ms T        D/C/E/F  98 100 100  87  komut  969/ 910  yon   +840 rota   +842 hata   -2  rota 12432 mm
   +1104 ms T        D/C/E/F  98 100 100  87  komut  962/ 917  yon   +840 rota   +842 hata   -2  rota 12432 mm
   +1115 ms T        D/C/E/F  98 100 100  87  komut  969/ 910  yon   +840 rota   +842 hata   -2  rota 12432 mm
   +1128 ms T        D/C/E/F  99  98 100  87  komut  977/ 902  yon   +840 rota   +842 hata   -2  rota 12432 mm
   +1141 ms T        D/C/E/F  99  96 100  87  komut  960/ 919  yon   +841 rota   +842 hata   -1  rota 12432 mm
   +1153 ms T        D/C/E/F  99  94 100  87  komut  936/ 943  yon   +841 rota   +842 hata   -1  rota 12432 mm
   +1166 ms T        D/C/E/F  96  94 100  88  komut  925/ 954  yon   +841 rota   +842 hata   -1  rota 12432 mm
   +1177 ms T        D/C/E/F  81  91 100  88  komut  908/ 971  yon   +841 rota   +842 hata   -1  rota 12432 mm
   +1189 ms T        D/C/E/F  51  92 100  86  komut  851/1000  yon   +841 rota   +842 hata   -1  rota 12432 mm
   +1194 ms SOL_BAS  D/C/E/F  21  92  98  86  komut -1000/ 880  yon   +841 rota   +842 hata   -1  rota 12432 mm
   +1205 ms SOL      D/C/E/F   3  92  95  85  komut -1000/ 880  yon   +842 rota   +842 hata   -0  rota 12432 mm
   +1215 ms SOL      D/C/E/F   2  93  94  85  komut -1000/ 880  yon   +842 rota   +842 hata   -0  rota 12432 mm
   +1225 ms SOL      D/C/E/F   5  93  93  86  komut -1000/ 880  yon   +842 rota   +842 hata   +0  rota 12432 mm
   +1236 ms SOL      D/C/E/F  24  91  96  89  komut    0/ 880  yon   +843 rota   +842 hata   +1  rota 12432 mm
   +1246 ms SOL      D/C/E/F  49  94  94  88  komut    0/ 880  yon   +844 rota   +842 hata   +2  rota 12432 mm
   +1257 ms SOL      D/C/E/F  76  93  97  86  komut    0/ 880  yon   +844 rota   +842 hata   +2  rota 12432 mm
   +1268 ms SOL      D/C/E/F  92  94  98  89  komut    0/ 880  yon   +845 rota   +842 hata   +3  rota 12432 mm
   +1280 ms SOL      D/C/E/F  97  90  98  89  komut    0/ 880  yon   +847 rota   +842 hata   +5  rota 12432 mm
   +1291 ms SOL      D/C/E/F  99  88 100  91  komut    0/ 880  yon   +848 rota   +842 hata   +6  rota 12432 mm
   +1301 ms SOL      D/C/E/F 100  76  98  90  komut    0/ 880  yon   +849 rota   +846 hata   +4  rota 12434 mm
   +1313 ms SOL      D/C/E/F 100  24  99  88  komut    0/ 880  yon   +851 rota   +856 hata   -5  rota 12440 mm
   +1323 ms SOL      D/C/E/F  99   6 100  92  komut    0/ 880  yon   +853 rota   +856 hata   -4  rota 12440 mm
   +1333 ms SOL      D/C/E/F 100   2 100  91  komut    0/ 880  yon   +854 rota   +856 hata   -2  rota 12440 mm
   +1343 ms SOL      D/C/E/F 100   3  98  89  komut    0/ 880  yon   +856 rota   +857 hata   -1  rota 12440 mm
   +1353 ms SOL      D/C/E/F  98  20 100  89  komut    0/ 880  yon   +858 rota   +856 hata   +2  rota 12440 mm
   +1365 ms SOL      D/C/E/F 100  53 100  89  komut    0/ 880  yon   +860 rota   +861 hata   -1  rota 12443 mm
   +1376 ms SOL      D/C/E/F 100  89  89  92  komut    0/ 880  yon   +863 rota   +866 hata   -3  rota 12445 mm
   +1387 ms SOL      D/C/E/F 100 100  53  87  komut    0/ 880  yon   +865 rota   +871 hata   -6  rota 12448 mm
   +1398 ms SOL      D/C/E/F  98 100  14  91  komut    0/ 880  yon   +867 rota   +870 hata   -3  rota 12448 mm
   +1410 ms SOL      D/C/E/F 100 100   3  89  komut    0/ 880  yon   +870 rota   +871 hata   -1  rota 12448 mm
   +1421 ms SOL      D/C/E/F 100 100   8  91  komut    0/ 880  yon   +873 rota   +871 hata   +2  rota 12448 mm
   +1431 ms SOL      D/C/E/F 100 100  45  87  komut    0/ 880  yon   +875 rota   +872 hata   +3  rota 12449 mm
   +1443 ms SOL      D/C/E/F 100 100 100  89  komut    0/ 880  yon   +878 rota   +881 hata   -3  rota 12455 mm
   +1454 ms SOL      D/C/E/F 100 100 100  85  komut    0/ 880  yon   +881 rota   +884 hata   -3  rota 12456 mm
   +1465 ms SOL      D/C/E/F 100 100 100  61  komut    0/ 880  yon   +884 rota   +884 hata   +1  rota 12456 mm
   +1476 ms SOL      D/C/E/F 100 100 100  23  komut    0/ 880  yon   +887 rota   +886 hata   +1  rota 12458 mm
   +1488 ms SOL      D/C/E/F 100 100 100   2  komut    0/ 880  yon   +890 rota   +891 hata   -1  rota 12462 mm
   +1498 ms SOL      D/C/E/F 100 100 100  31  komut    0/ 880  yon   +893 rota   +895 hata   -2  rota 12467 mm
   +1508 ms SOL      D/C/E/F 100 100 100  72  komut    0/ 880  yon   +896 rota   +897 hata   -1  rota 12470 mm
   +1519 ms SOL      D/C/E/F 100 100 100  85  komut    0/ 880  yon   +899 rota   +900 hata   -1  rota 12473 mm
   +1530 ms SOL      D/C/E/F 100 100 100  88  komut    0/ 880  yon   +903 rota   +900 hata   +2  rota 12477 mm
   +1542 ms SOL      D/C/E/F 100 100 100  87  komut    0/ 880  yon   +906 rota   +902 hata   +4  rota 12480 mm
   +1553 ms SOL      D/C/E/F 100 100 100  86  komut    0/ 880  yon   +909 rota   +902 hata   +7  rota 12486 mm
   +1563 ms SOL      D/C/E/F 100 100 100  85  komut    0/ 880  yon   +912 rota   +903 hata   +9  rota 12489 mm
   +1575 ms SOL      D/C/E/F 100 100 100  84  komut    0/ 880  yon   +915 rota   +902 hata  +13  rota 12493 mm
   +1586 ms SOL      D/C/E/F 100  99 100  85  komut    0/ 880  yon   +918 rota   +903 hata  +16  rota 12496 mm
   +1597 ms SOL      D/C/E/F 100  95 100  85  komut    0/ 880  yon   +922 rota   +902 hata  +19  rota 12502 mm
   +1609 ms SOL      D/C/E/F 100  95 100  85  komut    0/ 880  yon   +925 rota   +903 hata  +22  rota 12506 mm
   +1633 ms SOL      D/C/E/F 100  93 100  86  komut    0/ 880  yon   +928 rota   +903 hata  +25  rota 12509 mm
   +1646 ms SOL      D/C/E/F 100  91 100  86  komut    0/ 880  yon   +935 rota   +903 hata  +32  rota 12518 mm
   +1657 ms SOL      D/C/E/F 100  90 100  86  komut    0/ 880  yon   +938 rota   +905 hata  +33  rota 12520 mm
   +1668 ms SOL      D/C/E/F 100  91 100  86  komut    0/ 880  yon   +941 rota   +908 hata  +33  rota 12520 mm
   +1680 ms SOL      D/C/E/F  99  89 100  86  komut    0/ 880  yon   +944  (ROTADAN KOPUK)
   +1692 ms SOL      D/C/E/F  98  90 100  86  komut    0/ 880  yon   +948  (ROTADAN KOPUK)
   +1704 ms SOL      D/C/E/F  97  91  98  86  komut    0/ 880  yon   +951  (ROTADAN KOPUK)
   +1715 ms SOL      D/C/E/F  97  92  98  87  komut    0/ 880  yon   +954  (ROTADAN KOPUK)
   +1726 ms SOL      D/C/E/F  97  91  98  87  komut    0/ 880  yon   +957  (ROTADAN KOPUK)
   +1736 ms SOL      D/C/E/F  97  90  98  87  komut    0/ 880  yon   +959  (ROTADAN KOPUK)
   +1748 ms SOL      D/C/E/F  94  90 100  91  komut    0/ 880  yon   +960  (ROTADAN KOPUK)
   +1759 ms SOL      D/C/E/F 100  93 100  91  komut    0/ 880  yon   +961  (ROTADAN KOPUK)
   +1771 ms SOL      D/C/E/F  95  92 100  93  komut    0/ 880  yon   +963  (ROTADAN KOPUK)
   +1783 ms SOL      D/C/E/F  97  94 100  91  komut    0/ 880  yon   +964  (ROTADAN KOPUK)
   +1793 ms SOL      D/C/E/F  95  96 100  93  komut    0/ 880  yon   +965  (ROTADAN KOPUK)
   +1803 ms SOL      D/C/E/F  96  97 100  91  komut    0/ 880  yon   +966  (ROTADAN KOPUK)
   +1815 ms SOL      D/C/E/F  94  96 100  89  komut    0/ 880  yon   +968  (ROTADAN KOPUK)
   +1826 ms SOL      D/C/E/F  95  98  98  88  komut    0/ 880  yon   +969  (ROTADAN KOPUK)
   +1836 ms SOL      D/C/E/F  94  98  99  88  komut    0/ 880  yon   +970  (ROTADAN KOPUK)
   +1847 ms SOL      D/C/E/F  96 100 100  87  komut    0/ 880  yon   +971  (ROTADAN KOPUK)
   +1858 ms SOL      D/C/E/F  96 100 100  87  komut    0/ 880  yon   +973  (ROTADAN KOPUK)
   +1869 ms SOL      D/C/E/F  97 100 100  85  komut    0/ 880  yon   +974  (ROTADAN KOPUK)
   +1881 ms SOL      D/C/E/F  97 100 100  87  komut    0/ 880  yon   +976  (ROTADAN KOPUK)
   +1891 ms SOL      D/C/E/F  97 100 100  86  komut    0/ 880  yon   +978  (ROTADAN KOPUK)
   +1901 ms SOL      D/C/E/F  96 100 100  87  komut    0/ 880  yon   +979  (ROTADAN KOPUK)
   +1911 ms SOL      D/C/E/F  96 100 100  87  komut    0/ 880  yon   +981  (ROTADAN KOPUK)
   +1923 ms SOL      D/C/E/F  97 100 100  87  komut    0/ 880  yon   +983  (ROTADAN KOPUK)
   +1934 ms SOL      D/C/E/F  98 100 100  88  komut    0/ 880  yon   +984  (ROTADAN KOPUK)
   +1945 ms SOL      D/C/E/F  97 100 100  89  komut    0/ 880  yon   +986  (ROTADAN KOPUK)
   +1956 ms SOL      D/C/E/F  94 100 100  90  komut    0/ 880  yon   +987  (ROTADAN KOPUK)
   +1966 ms SOL      D/C/E/F  87 100 100  90  komut    0/ 880  yon   +988  (ROTADAN KOPUK)
   +1978 ms SOL      D/C/E/F  71 100 100  88  komut    0/ 880  yon   +989  (ROTADAN KOPUK)
   +1990 ms SOL      D/C/E/F  60 100 100  85  komut    0/ 880  yon   +990  (ROTADAN KOPUK)
   +2001 ms SOL      D/C/E/F  57 100 100  81  komut    0/ 880  yon   +990  (ROTADAN KOPUK)
   +2012 ms SOL      D/C/E/F  67 100 100  76  komut    0/ 880  yon   +989  (ROTADAN KOPUK)
   +2024 ms SOL      D/C/E/F 100 100 100  73  komut    0/ 880  yon   +987  (ROTADAN KOPUK)
   +2037 ms SOL      D/C/E/F 100 100 100  71  komut    0/ 880  yon   +985  (ROTADAN KOPUK)
   +2048 ms SOL      D/C/E/F 100 100 100  70  komut    0/ 880  yon   +982  (ROTADAN KOPUK)
   +2059 ms SOL      D/C/E/F 100 100 100  73  komut    0/ 880  yon   +979  (ROTADAN KOPUK)
   +2070 ms SOL      D/C/E/F 100 100 100  74  komut    0/ 880  yon   +976  (ROTADAN KOPUK)
   +2081 ms SOL      D/C/E/F 100 100 100  69  komut    0/ 880  yon   +974  (ROTADAN KOPUK)
   +2093 ms SOL      D/C/E/F 100 100 100  59  komut    0/ 880  yon   +971  (ROTADAN KOPUK)
   +2103 ms SOL      D/C/E/F 100  96  83  45  komut    0/ 880  yon   +969  (ROTADAN KOPUK)
   +2113 ms SOL      D/C/E/F 100  71  47  34  komut    0/ 880  yon   +967  (ROTADAN KOPUK)
   +2118 ms SOL      D/C/E/F 100  52  47  26  komut    0/ 880  yon   +966  (ROTADAN KOPUK)
   +2131 ms SOL_BIT  D/C/E/F  86  38  36  21  komut  776/ 863  yon   +964  (ROTADAN KOPUK)
   +2141 ms T        D/C/E/F  79  35  28  16  komut  874/ 885  yon   +963  (ROTADAN KOPUK)
   +2154 ms T        D/C/E/F  74  29  15   9  komut  993/ 886  yon   +962  (ROTADAN KOPUK)
   +2165 ms T        D/C/E/F  68  22   9   6  komut  955/ 924  yon   +960  (ROTADAN KOPUK)
   +2175 ms T        D/C/E/F  46   9   4   3  komut  846/1000  yon   +959  (ROTADAN KOPUK)
   +2187 ms T        D/C/E/F  38   4   0   0  komut  803/1000  yon   +957  (ROTADAN KOPUK)
   +2195 ms K        D/C/E/F  29   0   0   0  komut  940/ 940  yon   +956  (ROTADAN KOPUK)
   +2207 ms K        D/C/E/F  23   0   0   0  komut  940/ 940  yon   +954  (ROTADAN KOPUK)
   +2219 ms K        D/C/E/F  16   0   0   0  komut  940/ 940  yon   +952  (ROTADAN KOPUK)
   +2231 ms K        D/C/E/F   7   0   0   0  komut  940/ 940  yon   +949  (ROTADAN KOPUK)
   +2242 ms K        D/C/E/F   2   0   0   0  komut  940/ 940  yon   +947  (ROTADAN KOPUK)
   +2253 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon   +943  (ROTADAN KOPUK)
   +2266 ms T        D/C/E/F   0   0   0   0  komut  540/1000  yon   +940  (ROTADAN KOPUK)
   +2279 ms T        D/C/E/F   0   0   0   0  komut  530/1000  yon   +936  (ROTADAN KOPUK)
   +2282 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   +935  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X, 15.7 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 18.2 sn: K algisi yok, donus -, yon degisimi -9 -> duz gecti
- eleman 17 X, 23.3 sn: K algisi yok, donus -, yon degisimi -8 -> duz gecti
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  649 |  9.8 /  3.4 |  9.9 | 3 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  657 | 13.1 /  4.3 |  8.5 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  630 | 14.4 /  5.0 |  7.7 | 3 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  621 | 22.8 /  7.3 |  6.9 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  535 | 34.8 / 10.8 |  4.3 | 3 |  65% | 2
33 L45S  -> 32 R90S  |  324 |  620 | 10.1 /  3.2 |  8.8 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  522 | 18.2 /  6.5 |  5.6 | 2 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  509 | 10.1 /  2.7 |  0.0 | 0 |  44% | 1
30 R90S  -> 29 L45S  |  324 |  628 | 12.5 /  4.5 | 10.1 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  587 | 11.2 /  3.5 |  4.5 | 0 |  73% | 1
24 L90C  -> 23 X     |  280 |  617 | 12.7 /  4.0 |  6.5 | 2 |  81% | 1
23 X     -> 22 R90C  |  452 |  645 | 11.8 /  4.0 |  9.3 | 4 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  637 | 14.9 /  4.6 |  7.2 | 5 |  98% | 1
19 L90S  -> 18 R90S  |  340 |  413 | 24.5 /  7.3 |  8.6 | 0 |  19% | 1
17 X     -> 16 L90S  |  292 |  659 |  7.6 /  2.4 |  8.5 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.70 | SOL |  +86 |  420 | 10 L90C (+8) | kose | 2/66/100/89
  2.85 | SAG |  -84 |  466 | 9 R90C (-26) | kose | 100/100/47/27
  3.54 | SAG |  -72 |  386 | 8 R90C (-29) | kose | 100/97/97/11
  4.69 | SOL |  +75 |  358 | 7 L90C (-46) | kose | 30/74/100/87
  6.01 | SOL |  +80 |  392 | 5 L90C (+16) | kose | 3/82/100/91
  6.74 | SOL |  +46 |  231 | 4 L60S (-21) | kose | 33/2/100/89
  7.61 | SAG |  -56 |  360 | 3 R60S (-37) | kose | 100/100/58/14
  8.21 | SAG | -104 |  603 | 2 R90S (-66) | kose | 100/89/83/9
  9.18 | SOL |  +91 |  483 | 1 L90S (-51) | kose | 33/94/4/92
  9.95 | SAG |  -24 |  227 | 1 L90S (+243) | ters_kipirti | 100/100/100/23
 10.61 | SOL |  +89 |  410 | 34 L90S (-110) | kose | 26/25/100/86
 11.67 | SAG |  -87 |  514 | 32 R90S (-39) | kose | 100/15/86/28
 12.55 | SOL |  +92 |  484 | 31 L90S (-52) | kose | 9/72/18/91
 13.30 | SAG |  -89 |  507 | 31 L90S (+225) | TERS | 100/97/100/27
 14.39 | SOL |  +32 |  189 | 29 L45S (-3) | kose | 16/94/99/91
 14.75 | SOL |  +93 |  453 | 28 L90S (-50) | kose | 9/2/97/90
 15.50 | SAG |   -1 |   73 | 28 L90S (+239) | ters_kipirti | 100/100/100/25
 16.04 | SOL | +100 |  508 | 26 L90C (-48) | kose | 6/5/80/89
 16.86 | SOL |  +80 |  432 | 25 L90C (+48) | kose | 2/4/100/92
 17.48 | SOL |  +58 |  314 | 24 L90C (+52) | kose | 4/36/100/86
 18.12 | SOL |   +1 |   11 | 23 X (-120) | kavsakta | 30/72/96/64
 18.96 | SAG |  -82 |  442 | 22 R90C (-39) | kose | 100/96/100/4
 19.81 | SOL |  +76 |  371 | 21 L90C (-16) | kose | 25/74/100/87
 20.36 | SOL |  +83 |  405 | 20 L90C (-21) | kose | 18/7/100/89
 21.59 | SOL | +101 |  525 | 19 L90S (-61) | kose | 2/60/39/88
 22.30 | SAG |  -28 |  240 | 19 L90S (+173) | ters_kipirti | 100/95/100/25
 22.65 | SAG |  -53 |  344 | 18 R90S (-2) | kose | 100/2/16/32
 23.17 | SAG |   +0 |   51 | 17 X (-140) | kavsakta | 99/100/19/11
 23.70 | SOL |  +98 |  480 | 16 L90S (-53) | kose | 30/33/100/86
 24.44 | SOL |  +92 |  497 | 15 L90S (-106) | kose | 32/63/1/89
 25.13 | SAG |   -1 |   68 | 14 L90S (-133) | ters_kipirti | 100/93/100/21
 25.99 | SAG |   -0 |   83 | 14 L90S (+32) | ters_kipirti | 98/100/100/24
 26.58 | SOL | +123 |  937 | 14 L90S (+32) | kose | 21/92/98/86

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 33 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.70 | Sol | 2 | 66 | Yay | S viraj sonu |
| 2 | 2.85 | Sağ | 27 | 47 | Keskin | S viraj 2 |
| 3 | 3.54 | Sağ | 11 | 97 | Yay | S viraj 1 |
| 4 | 4.69 | Sol | 30 | 74 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.01 | Sol | 3 | 82 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.74 | Sol | 33 | 2 | Keskin | çapraz sonu |
| 7 | 7.61 | Sağ | 14 | 58 | Yay | çapraz başlangıcı |
| 8 | 8.21 | Sağ | 9 | 83 | Yay | iç basamak |
| 9 | 9.18 | Sol | 33 | 94 | Yay | üst kenar sonu köşesi |
| 10 | 9.95 | Sağ | 23 | 100 | Yay | üst kenar sonu köşesi |
| 11 | 10.61 | Sol | 26 | 25 | Keskin | sol üst köşe (bitişten önce) |
| 12 | 11.67 | Sağ | 28 | 86 | Yay | zikzak 3. köşe |
| 13 | 12.55 | Sol | 9 | 72 | Yay | zikzak 2. köşe |
| 14 | 13.30 | Sağ | 27 | 100 | Yay | zikzak 2. köşe |
| 15 | 14.39 | Sol | 16 | 94 | Yay | zikzak girişi |
| 16 | 14.75 | Sol | 9 | 2 | Keskin | sol kenar köşesi |
| 17 | 15.50 | Sağ | 25 | 100 | Yay | sol kenar köşesi |
| 18 | 16.04 | Sol | 6 | 5 | Keskin | yuvarlak kare 3. köşe |
| 19 | 16.86 | Sol | 2 | 4 | Keskin | yuvarlak kare 2. köşe |
| 20 | 17.48 | Sol | 4 | 36 | Keskin | yuvarlak kare 1. köşe |
| 21 | 18.12 | Sol | 30 | 72 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 18.96 | Sağ | 4 | 100 | Yay | yuvarlak kare girişi |
| 23 | 19.81 | Sol | 25 | 74 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 20.36 | Sol | 18 | 7 | Keskin | sol alt yuvarlak köşe |
| 25 | 21.59 | Sol | 2 | 60 | Yay | alt basamak |
| 26 | 22.30 | Sağ | 25 | 100 | Yay | alt basamak |
| 27 | 22.65 | Sağ | 32 | 16 | Keskin | kare çıkışı |
| 28 | 23.17 | Sağ | 11 | 19 | Keskin | sağ kare kavşağı (2. geçiş) |
| 29 | 23.70 | Sol | 30 | 33 | Keskin | sağ kare 3. köşe |
| 30 | 24.44 | Sol | 32 | 63 | Yay | sağ kare 2. köşe |
| 31 | 25.13 | Sağ | 21 | 100 | Yay | sağ kare 1. köşe |
| 32 | 25.99 | Sağ | 24 | 100 | Yay | sağ kare 1. köşe |
| 33 | 26.58 | Sol | 21 | 92 | Yay | sağ kare 1. köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.69 | 1.69 | Sol | 37 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.72 | 1.72 | Sol | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.03 | 2.04 | Sol | 23 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.07 | 2.07 | Sol | 33 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.85 | 2.85 | Sağ | 27 | altı | S viraj 2 | 2.85 sn dönüş başladı (okuma 27), 84° / 466 ms |
| 2.88 | 2.88 | Sağ | 40 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.23 | 3.23 | Sağ | 30 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.26 | 3.27 | Sağ | 11 | altı | S viraj 1 | Yeni dönüş yok |
| 3.54 | 3.54 | Sağ | 11 | altı | S viraj 1 | 3.54 sn dönüş başladı (okuma 11), 72° / 386 ms |
| 3.57 | 3.59 | Sağ | 22 | altı | S viraj 1 | Yeni dönüş yok |
| 3.82 | 3.84 | Sağ | 8 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.88 | 3.89 | Sağ | 15 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.68 | 4.69 | Sol | 30 | altı | kesikli bölümün alt köşesi | 4.69 sn dönüş başladı (okuma 30), 75° / 358 ms |
| 4.74 | 4.74 | Sol | 30 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.95 | 4.96 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.99 | 5.00 | Sol | 18 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.00 | 6.00 | Sol | 39 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.03 | 6.03 | Sol | 45 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.33 | 6.33 | Sol | 34 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.35 | 6.36 | Sol | 21 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.74 | 6.75 | Sol | 8 | altı | çapraz sonu | 6.74 sn dönüş başladı (okuma 33), 46° / 231 ms, keskin köşe |
| 6.79 | 6.87 | Sol | 8 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.92 | 6.93 | Sol | 26 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.61 | 7.61 | Sağ | 14 | altı | çapraz başlangıcı | 7.61 sn dönüş başladı (okuma 14), 56° / 360 ms, keskin köşe |
| 7.63 | 7.64 | Sağ | 16 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.87 | 7.89 | Sağ | 8 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.92 | 7.92 | Sağ | 43 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.21 | 8.21 | Sağ | 9 | altı | iç basamak | 8.21 sn dönüş başladı (okuma 9), 104° / 603 ms, keskin köşe |
| 8.23 | 8.23 | Sağ | 36 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.72 | 8.73 | Sağ | 29 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.76 | 8.78 | Sağ | 32 | altı | iç basamak sonrası | Yeni dönüş yok |
| 9.18 | 9.18 | Sol | 33 | altı | üst kenar sonu köşesi | 9.18 sn dönüş başladı (okuma 33), 91° / 483 ms, keskin köşe |
| 9.20 | 9.21 | Sol | 11 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.59 | 9.60 | Sol | 23 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.62 | 9.62 | Sol | 49 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.92 | 9.96 | Sağ | 10 | altı | üst kenar sonu köşesi | 9.95 sn dönüş başladı (okuma 23), 24° / 227 ms, keskin köşe |
| 10.08 | 10.12 | Sağ | 12 | altı | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.61 | 10.63 | Sol | 9 | altı | sol üst köşe (bitişten önce) | 10.61 sn dönüş başladı (okuma 26), 89° / 410 ms, keskin köşe |
| 10.94 | 10.95 | Sol | 30 | altı | zikzak çıkışı | Yeni dönüş yok |
| 10.99 | 11.01 | Sol | 19 | altı | zikzak çıkışı | Yeni dönüş yok |
| 11.66 | 11.67 | Sağ | 28 | altı | zikzak 3. köşe | 11.67 sn dönüş başladı (okuma 28), 87° / 514 ms, keskin köşe |
| 11.70 | 11.70 | Sağ | 41 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.08 | 12.09 | Sağ | 13 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.12 | 12.12 | Sağ | 37 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 12.55 | 12.55 | Sol | 9 | altı | zikzak 2. köşe | 12.55 sn dönüş başladı (okuma 9), 92° / 484 ms, keskin köşe |
| 12.57 | 12.57 | Sol | 32 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.96 | 12.97 | Sol | 20 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.99 | 12.99 | Sol | 55 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.28 | 13.31 | Sağ | 14 | altı | zikzak 2. köşe | 13.30 sn dönüş başladı (okuma 27), 89° / 507 ms, keskin köşe |
| 13.39 | 13.40 | Sağ | 26 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 13.71 | 13.73 | Sağ | 16 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.76 | 13.77 | Sağ | 18 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.38 | 14.39 | Sol | 16 | altı | zikzak girişi | 14.39 sn dönüş başladı (okuma 16), 32° / 189 ms, keskin köşe |
| 14.51 | 14.53 | Sol | 8 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.75 | 14.76 | Sol | 9 | altı | sol kenar köşesi | 14.75 sn dönüş başladı (okuma 9), 93° / 453 ms, keskin köşe |
| 15.13 | 15.14 | Sol | 17 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.16 | 15.16 | Sol | 60 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.46 | 15.51 | Sağ | 14 | altı | sol kenar köşesi | 15.50 sn dönüş başladı (okuma 25), 1° / 73 ms, keskin köşe |
| 15.63 | 15.68 | Sağ | 22 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.77 | 15.94 | Sağ | 50 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.03 | 16.03 | Sol | 61 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.06 | 16.06 | Sol | 38 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.47 | 16.47 | Sol | 32 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.50 | 16.50 | Sol | 49 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.88 | 16.88 | Sol | 46 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.20 | 17.20 | Sol | 44 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.23 | 17.23 | Sol | 32 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.50 | 17.52 | Sol | 23 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.72 | 17.73 | Sol | 10 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.75 | 17.75 | Sol | 37 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.12 | 18.12 | Sol | 30 | altı | yuvarlak kare kavşağı (1. geçiş) | 18.12 sn dönüş başladı (okuma 30), 1° / 11 ms |
| 18.12 | 18.14 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.16 | 18.16 | Sağ | 32 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 18.16 | 18.16 | Sol | 30 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 18.98 | 19.00 | Sağ | 10 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 19.31 | 19.32 | Sağ | 26 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.35 | 19.36 | Sağ | 12 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.80 | 19.81 | Sol | 25 | altı | sol alt yuvarlak köşe 2 | 19.81 sn dönüş başladı (okuma 25), 76° / 371 ms |
| 19.84 | 19.85 | Sol | 25 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 20.09 | 20.10 | Sol | 12 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.14 | 20.14 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.35 | 20.36 | Sol | 18 | altı | sol alt yuvarlak köşe | 20.36 sn dönüş başladı (okuma 18), 83° / 405 ms |
| 20.39 | 20.40 | Sol | 33 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.69 | 20.69 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.72 | 20.72 | Sol | 58 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.59 | 21.59 | Sol | 37 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 21.61 | 21.61 | Sol | 52 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 22.04 | 22.07 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.27 | 22.31 | Sağ | 11 | altı | alt basamak | 22.30 sn dönüş başladı (okuma 25), 28° / 240 ms, keskin köşe |
| 22.46 | 22.48 | Sağ | 10 | altı | alt basamak sonrası | Yeni dönüş yok |
| 22.64 | 22.66 | Sağ | 9 | altı | kare çıkışı | 22.65 sn dönüş başladı (okuma 32), 53° / 344 ms, keskin köşe |
| 22.69 | 22.71 | Sağ | 19 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.89 | 22.91 | Sağ | 18 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.94 | 22.95 | Sağ | 22 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.17 | 23.17 | Sağ | 11 | altı | sağ kare kavşağı (2. geçiş) | 23.17 sn dönüş başladı (okuma 11), 0° / 51 ms |
| 23.20 | 23.20 | Sağ | 41 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.21 | 23.22 | Sol | 25 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.25 | 23.25 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.70 | 23.70 | Sol | 30 | altı | sağ kare 3. köşe | 23.70 sn dönüş başladı (okuma 30), 98° / 480 ms, keskin köşe |
| 23.73 | 23.74 | Sol | 9 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 24.11 | 24.11 | Sol | 17 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.14 | 24.14 | Sol | 53 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.44 | 24.44 | Sol | 32 | altı | sağ kare 2. köşe | 24.44 sn dönüş başladı (okuma 32), 92° / 497 ms, keskin köşe |
| 24.46 | 24.47 | Sol | 10 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 24.86 | 24.86 | Sol | 53 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.89 | 24.89 | Sol | 18 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.10 | 25.14 | Sağ | 8 | altı | sağ kare 1. köşe | 25.13 sn dönüş başladı (okuma 21), 1° / 68 ms, keskin köşe |
| 25.16 | 25.17 | Sağ | 10 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 25.19 | 25.20 | Sol | 17 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 25.22 | 25.22 | Sol | 12 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 25.98 | 25.99 | Sağ | 24 | altı | sağ kare 1. köşe | 25.99 sn dönüş başladı (okuma 24), 0° / 83 ms, keskin köşe |
| 26.02 | 26.02 | Sağ | 43 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.10 | 26.11 | Sol | 29 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.57 | 26.58 | Sol | 21 | altı | sağ kare 1. köşe | 26.58 sn dönüş başladı (okuma 21), 123° / 937 ms, keskin köşe |
| 26.62 | 26.63 | Sol | 24 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.85 | 26.86 | Sağ | 23 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.88 | 26.89 | Sağ | 31 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 27.36 | 27.39 | Sol | 57 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 27.41 | 27.54 | Sağ | 9 | altı | Konum belirsiz | Yeni dönüş yok |
| 27.54 | 27.60 | Sol | 16 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.5, 9 R90C 2.9, 8 R90C 3.6, 7 L90C 4.7, 6 GAP 5.2, 5 L90C 5.9, 4 L60S 6.8, 3 R60S 7.7, 2 R90S 8.4, 1 L90S 9.3, 34 L90S 10.7, 33 L45S 11.1, 32 R90S 11.8, 31 L90S 12.7, 30 R90S 13.5, 29 L45S 14.4, 28 L90S 14.9, 27 X 15.8, 26 L90C 16.1, 25 L90C 16.5, 24 L90C 17.3, 23 X 18.3, 22 R90C 19.1, 21 L90C 19.8, 20 L90C 20.4, 19 L90S 21.7, 18 R90S 22.7, 17 X 23.4, 16 L90S 23.8, 15 L90S 24.6, 14 L90S 25.4

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test18/2026-12-01-kuzeyking-yarisma-saha-gap-test18_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test18/2026-12-01-kuzeyking-yarisma-saha-gap-test18_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test18/2026-12-01-kuzeyking-yarisma-saha-gap-test18_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test18/2026-12-01-kuzeyking-yarisma-saha-gap-test18_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test18/2026-12-01-kuzeyking-yarisma-saha-gap-test18_olay1.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test18/2026-12-01-kuzeyking-yarisma-saha-gap-test18_olay2.png
