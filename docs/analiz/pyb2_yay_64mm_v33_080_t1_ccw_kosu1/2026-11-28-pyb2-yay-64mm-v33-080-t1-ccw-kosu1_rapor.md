# Kosu analizi: 2026-11-28-pyb2-yay-64mm-v33-080-t1-ccw-kosu1

Kaynak: YOGUN bellek kaydi (2069 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 22.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-64. Beyaz 95, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 5.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 7194 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 34 (kose 23, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 3, TERS 4), donuslerde toplam 8.7 sn. Ani teker komut degisimi 101 (4.5/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (13.12 - 18.95 sn)
Yer: rota 5896 mm: onceki eleman 33 L45S (328 mm geride), sonraki 31 L90S (384 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan +94 derece farkli
- geri girdigi yer: rota 7296 mm, eleman 29 L45S'den 164 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SOL dondu (+112 derece, 450 ms); burada beklenen eleman 32 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 2/100/99/90
- olaydan once cizgi: -134 ms robotun SAGINDA 18 mm, -55 ms robotun SAGINDA 4 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
- TESHIS: cizgi az once robotun SAG tarafindaydi ama robot SOL dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -111 ms T        D/C/E/F  98 100  94  90  komut  842/ 797  yon   +225 rota   +227 hata   -2  rota  5865 mm
    -100 ms T        D/C/E/F  93 100  92  91  komut  853/ 786  yon   +225 rota   +228 hata   -2  rota  5871 mm
     -88 ms T        D/C/E/F  91  99  94  93  komut  849/ 790  yon   +226 rota   +228 hata   -2  rota  5880 mm
     -76 ms T        D/C/E/F  93 100  96  96  komut  827/ 812  yon   +226 rota   +227 hata   -1  rota  5889 mm
     -66 ms T        D/C/E/F  96 100  96  94  komut  828/ 811  yon   +226 rota   +226 hata   +0  rota  5896 mm
     -55 ms T        D/C/E/F  88  96  90  88  komut  824/ 815  yon   +226 rota   +226 hata   +0  rota  5896 mm
     -45 ms T        D/C/E/F  90  97  91  90  komut  819/ 820  yon   +226 rota   +226 hata   +0  rota  5896 mm
     -34 ms T        D/C/E/F  97 100  97  94  komut  793/ 846  yon   +226 rota   +226 hata   +0  rota  5896 mm
     -23 ms T        D/C/E/F 100 100  99  95  komut  796/ 843  yon   +226 rota   +226 hata   -0  rota  5896 mm
     -12 ms T        D/C/E/F  97 100  95  95  komut  799/ 840  yon   +225 rota   +225 hata   -0  rota  5896 mm
      +0 ms T        D/C/E/F  93 100  95  91  komut  800/ 839  yon   +225 rota   +226 hata   -0  rota  5896 mm
     +11 ms T        D/C/E/F 100 100  97  96  komut  790/ 849  yon   +225 rota   +226 hata   -1  rota  5896 mm
     +23 ms T        D/C/E/F 100 100 100  96  komut  804/ 835  yon   +225 rota   +225 hata   -1  rota  5896 mm
     +36 ms T        D/C/E/F  94 100  93  92  komut  814/ 825  yon   +225 rota   +226 hata   -1  rota  5896 mm
     +47 ms T        D/C/E/F  93 100  93  88  komut  822/ 817  yon   +225 rota   +225 hata   -1  rota  5896 mm
     +57 ms T        D/C/E/F 100 100  99  96  komut  818/ 821  yon   +225 rota   +226 hata   -1  rota  5896 mm
     +67 ms T        D/C/E/F 100 100 100  98  komut  825/ 814  yon   +225 rota   +226 hata   -1  rota  5896 mm
     +78 ms T        D/C/E/F 100 100 100  96  komut  832/ 807  yon   +225 rota   +225 hata   -1  rota  5896 mm
     +88 ms T        D/C/E/F 100 100 100  96  komut  832/ 807  yon   +225 rota   +226 hata   -1  rota  5896 mm
    +101 ms T        D/C/E/F 100 100 100  99  komut  833/ 806  yon   +225 rota   +226 hata   -1  rota  5896 mm
    +113 ms T        D/C/E/F 100 100 100  96  komut  838/ 801  yon   +225 rota   +226 hata   -1  rota  5896 mm
    +124 ms T        D/C/E/F 100 100 100  94  komut  836/ 803  yon   +225 rota   +226 hata   -1  rota  5896 mm
    +136 ms T        D/C/E/F 100 100 100  96  komut  831/ 808  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +146 ms T        D/C/E/F 100 100 100  98  komut  826/ 813  yon   +225 rota   +226 hata   -0  rota  5896 mm
    +157 ms T        D/C/E/F 100 100 100  99  komut  826/ 813  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +168 ms T        D/C/E/F 100 100 100 100  komut  815/ 824  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +179 ms T        D/C/E/F 100 100 100 100  komut  816/ 823  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +191 ms T        D/C/E/F 100 100 100 100  komut  808/ 831  yon   +225 rota   +226 hata   -0  rota  5896 mm
    +202 ms T        D/C/E/F  96 100  98  95  komut  798/ 841  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +213 ms T        D/C/E/F  95 100  98  93  komut  808/ 831  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +224 ms T        D/C/E/F  97 100 100  97  komut  798/ 841  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +235 ms T        D/C/E/F 100 100 100  97  komut  799/ 840  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +246 ms T        D/C/E/F  98 100 100  94  komut  802/ 837  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +257 ms T        D/C/E/F  98 100 100  98  komut  810/ 829  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +269 ms T        D/C/E/F 100 100 100 100  komut  814/ 825  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +279 ms T        D/C/E/F 100 100 100  97  komut  817/ 822  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +289 ms T        D/C/E/F  97 100  98  94  komut  820/ 819  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +300 ms T        D/C/E/F  93 100  97  90  komut  825/ 814  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +310 ms T        D/C/E/F  93 100 100  92  komut  830/ 809  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +321 ms T        D/C/E/F 100 100 100  94  komut  831/ 808  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +334 ms T        D/C/E/F  99 100 100  95  komut  832/ 807  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +345 ms T        D/C/E/F 100 100 100  96  komut  831/ 808  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +359 ms T        D/C/E/F 100 100 100  97  komut  829/ 810  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +371 ms T        D/C/E/F 100 100 100  97  komut  826/ 813  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +382 ms T        D/C/E/F  98 100 100  94  komut  827/ 812  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +393 ms T        D/C/E/F  99 100 100  92  komut  822/ 817  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +404 ms T        D/C/E/F 100 100 100  97  komut  819/ 820  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +416 ms T        D/C/E/F 100 100 100  99  komut  817/ 822  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +426 ms T        D/C/E/F 100 100 100 100  komut  811/ 828  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +439 ms T        D/C/E/F 100 100 100 100  komut  814/ 825  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +450 ms T        D/C/E/F 100 100 100 100  komut  807/ 832  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +462 ms T        D/C/E/F 100 100 100  96  komut  807/ 832  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +472 ms T        D/C/E/F 100 100 100  96  komut  811/ 828  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +482 ms T        D/C/E/F 100 100 100  98  komut  809/ 830  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +494 ms T        D/C/E/F 100 100 100  99  komut  810/ 829  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +504 ms T        D/C/E/F  98 100 100  97  komut  816/ 823  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +515 ms T        D/C/E/F 100 100 100  98  komut  814/ 825  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +525 ms T        D/C/E/F 100 100 100 100  komut  819/ 820  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +536 ms T        D/C/E/F 100 100 100 100  komut  814/ 825  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +558 ms T        D/C/E/F  98 100 100 100  komut  823/ 816  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +571 ms T        D/C/E/F  97 100 100  99  komut  811/ 828  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +583 ms T        D/C/E/F 100 100 100  97  komut  811/ 828  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +594 ms T        D/C/E/F  96 100 100  93  komut  815/ 824  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +604 ms T        D/C/E/F  97 100 100  98  komut  813/ 826  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +615 ms T        D/C/E/F 100 100 100 100  komut  817/ 822  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +626 ms T        D/C/E/F 100 100 100 100  komut  819/ 820  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +637 ms T        D/C/E/F  89 100 100  95  komut  819/ 820  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +648 ms T        D/C/E/F  46  99  97  90  komut  820/ 819  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +652 ms SOL_BAS  D/C/E/F   2 100  99  90  komut    0/ 840  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +662 ms SOL      D/C/E/F   0 100 100  94  komut    0/ 840  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +674 ms SOL      D/C/E/F  32 100 100  96  komut    0/ 840  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +684 ms SOL      D/C/E/F  89 100 100  96  komut    0/ 840  yon   +224 rota   +225 hata   -1  rota  5896 mm
    +694 ms SOL      D/C/E/F 100  98 100  97  komut  201/ 840  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +704 ms SOL      D/C/E/F 100  44 100  99  komut  201/ 840  yon   +225 rota   +225 hata   -1  rota  5896 mm
    +714 ms SOL      D/C/E/F 100   0 100  97  komut  201/ 840  yon   +225 rota   +225 hata   -0  rota  5896 mm
    +724 ms SOL      D/C/E/F 100   7 100  95  komut  201/ 840  yon   +226 rota   +225 hata   +0  rota  5896 mm
    +734 ms SOL      D/C/E/F 100  69  72  91  komut  201/ 840  yon   +227 rota   +225 hata   +1  rota  5896 mm
    +744 ms SOL      D/C/E/F 100 100   6  95  komut  201/ 840  yon   +228 rota   +225 hata   +3  rota  5896 mm
    +754 ms SOL      D/C/E/F 100 100   0  98  komut  201/ 840  yon   +230 rota   +225 hata   +4  rota  5896 mm
    +764 ms SOL      D/C/E/F 100 100  74  97  komut  201/ 840  yon   +232 rota   +225 hata   +7  rota  5896 mm
    +774 ms SOL      D/C/E/F 100 100 100  14  komut  201/ 840  yon   +234 rota   +225 hata   +9  rota  5896 mm
    +786 ms SOL      D/C/E/F 100 100 100   7  komut  201/ 840  yon   +238 rota   +225 hata  +13  rota  5896 mm
    +797 ms SOL      D/C/E/F 100 100 100 100  komut  201/ 840  yon   +241 rota   +225 hata  +16  rota  5896 mm
    +809 ms SOL      D/C/E/F 100 100 100 100  komut  201/ 840  yon   +245 rota   +225 hata  +20  rota  5896 mm
    +821 ms SOL      D/C/E/F 100 100 100  94  komut  201/ 840  yon   +250 rota   +224 hata  +26  rota  5899 mm
    +831 ms SOL      D/C/E/F 100 100 100  90  komut  201/ 840  yon   +253 rota   +223 hata  +31  rota  5906 mm
    +841 ms SOL      D/C/E/F 100 100 100  99  komut  201/ 840  yon   +257 rota   +227 hata  +30  rota  5918 mm
    +851 ms SOL      D/C/E/F 100 100 100 100  komut  201/ 840  yon   +261  (ROTADAN KOPUK)
    +861 ms SOL      D/C/E/F 100 100 100 100  komut  201/ 840  yon   +264  (ROTADAN KOPUK)
    +871 ms SOL      D/C/E/F 100 100 100  97  komut  201/ 840  yon   +268  (ROTADAN KOPUK)
    +881 ms SOL      D/C/E/F 100 100 100  98  komut  201/ 840  yon   +272  (ROTADAN KOPUK)
    +891 ms SOL      D/C/E/F 100 100 100  96  komut  201/ 840  yon   +275  (ROTADAN KOPUK)
    +901 ms SOL      D/C/E/F 100 100 100  97  komut  201/ 840  yon   +278  (ROTADAN KOPUK)
    +911 ms SOL      D/C/E/F  99 100 100  98  komut  201/ 840  yon   +282  (ROTADAN KOPUK)
    +921 ms SOL      D/C/E/F  99 100  99  95  komut  201/ 840  yon   +285  (ROTADAN KOPUK)
    +931 ms SOL      D/C/E/F  97 100  94  89  komut  201/ 840  yon   +288  (ROTADAN KOPUK)
    +941 ms SOL      D/C/E/F  97  98  96  91  komut  201/ 840  yon   +290  (ROTADAN KOPUK)
    +953 ms SOL      D/C/E/F  98 100 100  97  komut  201/ 840  yon   +294  (ROTADAN KOPUK)
    +963 ms SOL      D/C/E/F  97 100 100  97  komut  201/ 840  yon   +296  (ROTADAN KOPUK)
    +975 ms SOL      D/C/E/F  92 100  95  90  komut  201/ 840  yon   +300  (ROTADAN KOPUK)
    +985 ms SOL      D/C/E/F  82  97  93  88  komut  201/ 840  yon   +302  (ROTADAN KOPUK)
    +995 ms SOL      D/C/E/F  79  98  94  88  komut  201/ 840  yon   +305  (ROTADAN KOPUK)
   +1005 ms SOL      D/C/E/F  91  98  95  86  komut  201/ 840  yon   +308  (ROTADAN KOPUK)
   +1015 ms SOL      D/C/E/F  99 100  94  86  komut  201/ 840  yon   +311  (ROTADAN KOPUK)
   +1025 ms SOL      D/C/E/F  72 100  96  91  komut  201/ 840  yon   +313  (ROTADAN KOPUK)
   +1035 ms SOL      D/C/E/F  11 100  99  93  komut  201/ 840  yon   +316  (ROTADAN KOPUK)
   +1045 ms SOL      D/C/E/F   0 100  98  90  komut  201/ 840  yon   +319  (ROTADAN KOPUK)
   +1055 ms SOL      D/C/E/F  33 100  96  88  komut  201/ 840  yon   +322  (ROTADAN KOPUK)
   +1067 ms SOL      D/C/E/F  92 100  96  92  komut  201/ 840  yon   +326  (ROTADAN KOPUK)
   +1078 ms SOL      D/C/E/F 100 100  99  93  komut  201/ 840  yon   +329  (ROTADAN KOPUK)
   +1088 ms SOL      D/C/E/F 100  68  98  93  komut  201/ 840  yon   +332  (ROTADAN KOPUK)
   +1092 ms SOL      D/C/E/F 100   2  98  93  komut  201/ 840  yon   +333  (ROTADAN KOPUK)
   +1102 ms SOL_BIT  D/C/E/F 100   0  96  98  komut  860/-360  yon   +337  (ROTADAN KOPUK)
   +1114 ms T        D/C/E/F 100  59  30  97  komut  860/-360  yon   +340  (ROTADAN KOPUK)
   +1125 ms T        D/C/E/F 100 100   0  93  komut  860/-360  yon   +343  (ROTADAN KOPUK)
   +1135 ms T        D/C/E/F  99 100  77   0  komut  860/-360  yon   +346  (ROTADAN KOPUK)
   +1147 ms T        D/C/E/F  90  99  92  48  komut  860/-360  yon   +349  (ROTADAN KOPUK)
   +1157 ms T        D/C/E/F  87  97  93  92  komut  860/-360  yon   +351  (ROTADAN KOPUK)
   +1170 ms T        D/C/E/F  89  94  93  94  komut  837/ 562  yon   +352  (ROTADAN KOPUK)
   +1182 ms T        D/C/E/F  89 100  97 100  komut  695/ 774  yon   +353  (ROTADAN KOPUK)
   +1192 ms T        D/C/E/F  92 100  98  99  komut  613/ 926  yon   +352  (ROTADAN KOPUK)
   +1204 ms T        D/C/E/F  93  98  96  95  komut  480/1000  yon   +351  (ROTADAN KOPUK)
   +1214 ms T        D/C/E/F  89  96  91  93  komut  480/1000  yon   +349  (ROTADAN KOPUK)
   +1227 ms T        D/C/E/F  89  94  90  90  komut  480/1000  yon   +347  (ROTADAN KOPUK)
   +1239 ms T        D/C/E/F  93  99  92  95  komut  480/1000  yon   +344  (ROTADAN KOPUK)
   +1250 ms T        D/C/E/F  98 100 100 100  komut  480/1000  yon   +342  (ROTADAN KOPUK)
   +1261 ms T        D/C/E/F  94 100 100  95  komut  480/1000  yon   +340  (ROTADAN KOPUK)
   +1273 ms T        D/C/E/F  88  89  81  83  komut  480/1000  yon   +338  (ROTADAN KOPUK)
   +1283 ms T        D/C/E/F  84  84  81  77  komut  569/1000  yon   +337  (ROTADAN KOPUK)
   +1294 ms T        D/C/E/F  89  92  93  83  komut  624/1000  yon   +336  (ROTADAN KOPUK)
   +1305 ms T        D/C/E/F  95 100 100 100  komut  615/1000  yon   +334  (ROTADAN KOPUK)
   +1316 ms T        D/C/E/F  95 100  95  93  komut  689/ 950  yon   +334  (ROTADAN KOPUK)
   +1327 ms T        D/C/E/F  88  89  86  81  komut  689/ 950  yon   +333  (ROTADAN KOPUK)
   +1338 ms T        D/C/E/F  84  88  83  84  komut  753/ 886  yon   +332  (ROTADAN KOPUK)
   +1350 ms T        D/C/E/F  88  92  86  85  komut  800/ 839  yon   +332  (ROTADAN KOPUK)
   +1360 ms T        D/C/E/F  94  94  87  85  komut  839/ 800  yon   +332  (ROTADAN KOPUK)
   +1370 ms T        D/C/E/F  92  93  88  86  komut  890/ 749  yon   +332  (ROTADAN KOPUK)
   +1390 ms T        D/C/E/F  87  90  87  86  komut  889/ 750  yon   +332  (ROTADAN KOPUK)
   +1400 ms T        D/C/E/F  85  90  87  86  komut  899/ 740  yon   +333  (ROTADAN KOPUK)
   +1411 ms T        D/C/E/F  84  89  85  84  komut  888/ 751  yon   +334  (ROTADAN KOPUK)
   +1423 ms T        D/C/E/F  83  89  84  82  komut  864/ 775  yon   +334  (ROTADAN KOPUK)
   +1433 ms T        D/C/E/F  85  88  84  83  komut  838/ 801  yon   +334  (ROTADAN KOPUK)
   +1445 ms T        D/C/E/F  86  92  85  83  komut  818/ 821  yon   +334  (ROTADAN KOPUK)
   +1459 ms T        D/C/E/F  86  93  87  88  komut  790/ 849  yon   +334  (ROTADAN KOPUK)
   +1471 ms T        D/C/E/F  88  93  86  86  komut  768/ 871  yon   +334  (ROTADAN KOPUK)
   +1482 ms T        D/C/E/F  89  94  88  87  komut  772/ 867  yon   +334  (ROTADAN KOPUK)
   +1492 ms T        D/C/E/F  90  94  90  90  komut  751/ 888  yon   +333  (ROTADAN KOPUK)
   +1504 ms T        D/C/E/F  92  95  89  88  komut  780/ 859  yon   +333  (ROTADAN KOPUK)
   +1514 ms T        D/C/E/F  93  98  90  90  komut  791/ 848  yon   +333  (ROTADAN KOPUK)
   +1525 ms T        D/C/E/F  95  99  91  90  komut  792/ 847  yon   +332  (ROTADAN KOPUK)
   +1536 ms T        D/C/E/F  96 100  93  88  komut  816/ 823  yon   +332  (ROTADAN KOPUK)
   +1548 ms T        D/C/E/F  97 100  93  93  komut  830/ 809  yon   +332  (ROTADAN KOPUK)
   +1558 ms T        D/C/E/F  99 100 100  99  komut  829/ 810  yon   +332  (ROTADAN KOPUK)
   +1570 ms T        D/C/E/F 100 100 100  97  komut  827/ 812  yon   +332  (ROTADAN KOPUK)
   +1580 ms T        D/C/E/F 100 100  98  95  komut  849/ 790  yon   +332  (ROTADAN KOPUK)
   +1593 ms T        D/C/E/F  92 100  93  91  komut  854/ 785  yon   +332  (ROTADAN KOPUK)
   +1605 ms T        D/C/E/F  94 100  98  94  komut  845/ 794  yon   +332  (ROTADAN KOPUK)
   +1615 ms T        D/C/E/F 100 100 100  97  komut  844/ 795  yon   +333  (ROTADAN KOPUK)
   +1627 ms T        D/C/E/F 100 100 100  96  komut  836/ 803  yon   +333  (ROTADAN KOPUK)
   +1638 ms T        D/C/E/F  95 100  98  96  komut  827/ 812  yon   +333  (ROTADAN KOPUK)
   +1648 ms T        D/C/E/F  96 100  98  94  komut  822/ 817  yon   +333  (ROTADAN KOPUK)
   +1659 ms T        D/C/E/F 100 100 100  99  komut  809/ 830  yon   +333  (ROTADAN KOPUK)
   +1670 ms T        D/C/E/F 100 100 100 100  komut  800/ 839  yon   +333  (ROTADAN KOPUK)
   +1680 ms T        D/C/E/F 100 100 100  99  komut  796/ 843  yon   +333  (ROTADAN KOPUK)
   +1690 ms T        D/C/E/F  99  91 100  95  komut  778/ 861  yon   +333  (ROTADAN KOPUK)
   +1701 ms T        D/C/E/F  97  77  96  95  komut  768/ 871  yon   +332  (ROTADAN KOPUK)
   +1713 ms T        D/C/E/F 100  78 100 100  komut  765/ 874  yon   +332  (ROTADAN KOPUK)
   +1724 ms T        D/C/E/F  92  79  99 100  komut  772/ 867  yon   +332  (ROTADAN KOPUK)
   +1732 ms SOL_BAS  D/C/E/F  28  74  95  95  komut    0/ 840  yon   +332  (ROTADAN KOPUK)
   +1742 ms SOL      D/C/E/F   0  89  93  91  komut    0/ 840  yon   +332  (ROTADAN KOPUK)
   +1754 ms SOL      D/C/E/F   5 100 100  95  komut    0/ 840  yon   +332  (ROTADAN KOPUK)
   +1765 ms SOL      D/C/E/F  54 100 100  97  komut    0/ 840  yon   +332  (ROTADAN KOPUK)
   +1777 ms SOL      D/C/E/F  92 100  98  92  komut  201/ 840  yon   +332  (ROTADAN KOPUK)
   +1787 ms SOL      D/C/E/F  92 100  94  88  komut  201/ 840  yon   +332  (ROTADAN KOPUK)
   +1797 ms SOL      D/C/E/F  97 100  97  91  komut  201/ 840  yon   +333  (ROTADAN KOPUK)
   +1807 ms SOL      D/C/E/F  99 100 100  95  komut  201/ 840  yon   +334  (ROTADAN KOPUK)
   +1817 ms SOL      D/C/E/F 100 100 100  95  komut  201/ 840  yon   +335  (ROTADAN KOPUK)
   +1827 ms SOL      D/C/E/F 100 100 100  94  komut  201/ 840  yon   +337  (ROTADAN KOPUK)
   +1840 ms SOL      D/C/E/F 100   8 100 100  komut  201/ 840  yon   +339 rota   +360 hata  -20  rota  7266 mm
   +1853 ms SOL      D/C/E/F 100   0 100 100  komut  201/ 840  yon   +343 rota   +360 hata  -17  rota  7258 mm
   +1860 ms SOL      D/C/E/F 100  50 100 100  komut  201/ 840  yon   +345 rota   +360 hata  -16  rota  7254 mm
   +1870 ms SOL_BIT  D/C/E/F 100 100  77 100  komut  860/-360  yon   +348 rota   +360 hata  -12  rota  7246 mm
   +1883 ms T        D/C/E/F 100 100   0 100  komut  860/-360  yon   +352 rota   +360 hata   -8  rota  7240 mm
   +1893 ms T        D/C/E/F 100 100  26  99  komut  860/-360  yon   +356 rota   +362 hata   -5  rota  7237 mm
   +1904 ms T        D/C/E/F  93 100  90  88  komut  860/-360  yon   +360 rota   +361 hata   -1  rota  7232 mm
   +1916 ms T        D/C/E/F  92 100 100  12  komut  860/-360  yon   +364 rota   +361 hata   +3  rota  7227 mm
   +1928 ms T        D/C/E/F  92 100 100   0  komut  860/   0  yon   +368 rota   +361 hata   +6  rota  7223 mm
   +1939 ms T        D/C/E/F  88 100 100  65  komut  957/ 442  yon   +369 rota   +361 hata   +8  rota  7219 mm
   +1949 ms T        D/C/E/F  80  94  95  91  komut  830/ 639  yon   +370 rota   +361 hata  +10  rota  7216 mm
   +1960 ms T        D/C/E/F  80  90  93  91  komut  703/ 836  yon   +371 rota   +361 hata  +10  rota  7212 mm
   +1970 ms T        D/C/E/F  82  93  94  89  komut  616/ 993  yon   +370 rota   +361 hata   +9  rota  7207 mm
   +1982 ms T        D/C/E/F  89  95  94  83  komut  480/1000  yon   +369 rota   +361 hata   +8  rota  7199 mm
   +1992 ms T        D/C/E/F  90  95  93  79  komut  480/1000  yon   +367 rota   +361 hata   +6  rota  7194 mm
   +2004 ms T        D/C/E/F  87  95  92  71  komut  480/1000  yon   +365 rota   +361 hata   +5  rota  7189 mm
   +2014 ms T        D/C/E/F  88  92  91  53  komut  480/1000  yon   +364 rota   +361 hata   +3  rota  7185 mm
   +2021 ms SAG_BAS  D/C/E/F  88  96  94  36  komut  840/   0  yon   +363 rota   +361 hata   +2  rota  7176 mm
   +2033 ms SAG      D/C/E/F  86  97  94  22  komut  840/   0  yon   +361 rota   +361 hata   -0  rota  7164 mm
   +2043 ms SAG      D/C/E/F  84  95  91  14  komut  840/   0  yon   +360 rota   +361 hata   -1  rota  7154 mm
   +2053 ms SAG      D/C/E/F  82  88  87   7  komut  840/   0  yon   +358 rota   +361 hata   -2  rota  7149 mm
   +2063 ms SAG      D/C/E/F  80  88  88   2  komut  840/ 201  yon   +357 rota   +361 hata   -3  rota  7144 mm
   +2073 ms SAG      D/C/E/F  83  96  97   0  komut  840/ 201  yon   +356 rota   +360 hata   -4  rota  7139 mm
   +2083 ms SAG      D/C/E/F  86  95  96   0  komut  840/ 201  yon   +355 rota   +359 hata   -4  rota  7136 mm
   +2094 ms SAG      D/C/E/F  86  92  91   0  komut  840/ 201  yon   +354 rota   +358 hata   -4  rota  7132 mm
   +2104 ms SAG      D/C/E/F  82  92  92   0  komut  840/ 201  yon   +352 rota   +356 hata   -4  rota  7128 mm
   +2115 ms SAG      D/C/E/F  82  98  96   2  komut  840/ 201  yon   +351 rota   +353 hata   -2  rota  7123 mm
   +2125 ms SAG      D/C/E/F  97 100 100  20  komut  840/ 201  yon   +349 rota   +350 hata   -1  rota  7119 mm
   +2135 ms SAG      D/C/E/F  97 100 100  47  komut  840/ 201  yon   +347 rota   +347 hata   +0  rota  7115 mm
   +2148 ms SAG      D/C/E/F  89 100  97  71  komut  840/ 201  yon   +345 rota   +345 hata   -0  rota  7112 mm
   +2158 ms SAG      D/C/E/F  89  99  96  91  komut  840/ 201  yon   +342 rota   +344 hata   -2  rota  7112 mm
   +2168 ms SAG      D/C/E/F  94 100  98  93  komut  840/ 201  yon   +340 rota   +343 hata   -2  rota  7110 mm
   +2185 ms SAG      D/C/E/F  94 100 100  93  komut  840/ 201  yon   +340 rota   +340 hata   -1  rota  7107 mm
   +2197 ms SAG      D/C/E/F  91 100  93  97  komut  840/ 201  yon   +333 rota   +330 hata   +3  rota  7096 mm
   +2201 ms SAG      D/C/E/F  93 100  50  97  komut  840/ 201  yon   +332 rota   +331 hata   +2  rota  7096 mm
   +2211 ms SAG_BIT  D/C/E/F  90 100   2  96  komut -360/ 860  yon   +329 rota   +331 hata   -2  rota  7096 mm
   +2223 ms T        D/C/E/F  90  99   0  94  komut -360/ 860  yon   +326 rota   +330 hata   -4  rota  7096 mm
   +2233 ms T        D/C/E/F  92 100  36  95  komut -360/ 860  yon   +323 rota   +329 hata   -6  rota  7096 mm
   +2243 ms T        D/C/E/F  98 100  93  95  komut -360/ 860  yon   +321 rota   +330 hata   -9  rota  7096 mm
   +2253 ms T        D/C/E/F  98  60  98  94  komut -360/ 860  yon   +318 rota   +329 hata  -11  rota  7096 mm
   +2263 ms T        D/C/E/F  95   4  97  92  komut -200/ 860  yon   +316 rota   +330 hata  -14  rota  7096 mm
   +2273 ms T        D/C/E/F  99   0  98  90  komut    0/ 860  yon   +314 rota   +329 hata  -15  rota  7096 mm
   +2283 ms T        D/C/E/F 100   7  98  88  komut  480/ 919  yon   +313 rota   +329 hata  -16  rota  7096 mm
   +2294 ms T        D/C/E/F  98  23  97  85  komut  687/ 782  yon   +313 rota   +330 hata  -17  rota  7096 mm
   +2305 ms T        D/C/E/F  97  22  96  86  komut  860/ 679  yon   +314 rota   +330 hata  -16  rota  7096 mm
   +2315 ms T        D/C/E/F  95   7  97  88  komut  965/ 644  yon   +315 rota   +330 hata  -15  rota  7096 mm
   +2326 ms T        D/C/E/F  89   0  94  85  komut 1000/ 587  yon   +316 rota   +330 hata  -14  rota  7096 mm
   +2338 ms T        D/C/E/F  83  13  85  80  komut 1000/ 480  yon   +319 rota   +330 hata  -11  rota  7096 mm
   +2350 ms T        D/C/E/F  82  46  88  85  komut 1000/ 480  yon   +321 rota   +331 hata  -10  rota  7096 mm
   +2363 ms T        D/C/E/F  95  88  95  89  komut 1000/ 480  yon   +323 rota   +330 hata   -7  rota  7096 mm
   +2373 ms T        D/C/E/F  92  99  93  92  komut 1000/ 480  yon   +325 rota   +330 hata   -5  rota  7096 mm
   +2385 ms T        D/C/E/F  82  91  68  83  komut 1000/ 480  yon   +326 rota   +330 hata   -3  rota  7096 mm
   +2396 ms T        D/C/E/F  76  84  40  80  komut 1000/ 506  yon   +328 rota   +330 hata   -2  rota  7096 mm
   +2406 ms T        D/C/E/F  80  86   5  79  komut 1000/ 480  yon   +329 rota   +330 hata   -1  rota  7096 mm
   +2416 ms T        D/C/E/F  95  95   0  83  komut 1000/ 480  yon   +330 rota   +330 hata   -0  rota  7096 mm
   +2426 ms T        D/C/E/F  93 100   0  88  komut 1000/ 518  yon   +331 rota   +330 hata   +1  rota  7096 mm
   +2436 ms T        D/C/E/F  86  89   0  85  komut 1000/ 574  yon   +331 rota   +330 hata   +1  rota  7096 mm
   +2447 ms T        D/C/E/F  81  86   0  79  komut 1000/ 637  yon   +332 rota   +330 hata   +2  rota  7096 mm
   +2457 ms T        D/C/E/F  82  88   6  80  komut  945/ 694  yon   +332 rota   +330 hata   +2  rota  7096 mm
   +2468 ms T        D/C/E/F  86  94  16  90  komut  892/ 747  yon   +332 rota   +330 hata   +2  rota  7096 mm
   +2479 ms T        D/C/E/F  90  97  20  87  komut  846/ 793  yon   +332 rota   +330 hata   +2  rota  7096 mm
   +2491 ms T        D/C/E/F  91  95  18  85  komut  800/ 839  yon   +332 rota   +330 hata   +2  rota  7096 mm
   +2501 ms T        D/C/E/F  86  91  14  86  komut  761/ 878  yon   +331 rota   +330 hata   +1  rota  7096 mm
   +2512 ms T        D/C/E/F  90  95   6  88  komut  769/ 870  yon   +330 rota   +330 hata   +0  rota  7096 mm
   +2524 ms T        D/C/E/F  95  98   0  86  komut  766/ 873  yon   +329 rota   +330 hata   -1  rota  7096 mm
   +2535 ms T        D/C/E/F  90  96   0  86  komut  775/ 864  yon   +328 rota   +330 hata   -2  rota  7096 mm
   +2546 ms T        D/C/E/F  87  91   0  84  komut  788/ 851  yon   +327 rota   +327 hata   -0  rota  7092 mm
   +2557 ms T        D/C/E/F  93  95   2  83  komut  824/ 815  yon   +326 rota   +324 hata   +2  rota  7088 mm
   +2568 ms T        D/C/E/F  95  98  11  85  komut  842/ 797  yon   +325 rota   +324 hata   +2  rota  7088 mm
   +2578 ms T        D/C/E/F  92  98  20  87  komut  848/ 791  yon   +325 rota   +324 hata   +1  rota  7088 mm
   +2590 ms T        D/C/E/F  93  96  27  84  komut  855/ 784  yon   +325 rota   +324 hata   +1  rota  7088 mm
   +2600 ms T        D/C/E/F  95  96  39  86  komut  858/ 781  yon   +324 rota   +324 hata   +1  rota  7088 mm
   +2610 ms T        D/C/E/F  95  99  46  91  komut  855/ 784  yon   +324 rota   +324 hata   +0  rota  7088 mm
   +2620 ms T        D/C/E/F  96  99  51  90  komut  851/ 788  yon   +324 rota   +324 hata   +0  rota  7088 mm
   +2630 ms T        D/C/E/F  95  99  56  88  komut  845/ 794  yon   +324 rota   +324 hata   +0  rota  7088 mm
   +2641 ms T        D/C/E/F  95  99  61  89  komut  845/ 794  yon   +324 rota   +324 hata   +0  rota  7088 mm
   +2652 ms T        D/C/E/F  96 100  67  92  komut  830/ 809  yon   +324 rota   +324 hata   -0  rota  7088 mm
   +2663 ms T        D/C/E/F  94  98  67  90  komut  820/ 819  yon   +324 rota   +324 hata   -0  rota  7088 mm
   +2674 ms T        D/C/E/F  94  98  69  87  komut  819/ 820  yon   +323 rota   +324 hata   -0  rota  7088 mm
   +2687 ms T        D/C/E/F  97 100  73  95  komut  803/ 836  yon   +323 rota   +324 hata   -1  rota  7088 mm
   +2698 ms T        D/C/E/F  97 100  74  97  komut  805/ 834  yon   +323 rota   +324 hata   -1  rota  7088 mm
   +2711 ms T        D/C/E/F  95 100  63  95  komut  814/ 825  yon   +322 rota   +319 hata   +3  rota  7078 mm
   +2721 ms T        D/C/E/F  91  97  25  92  komut  861/ 778  yon   +322 rota   +317 hata   +5  rota  7071 mm
   +2731 ms T        D/C/E/F  91  96   0  93  komut  900/ 739  yon   +322 rota   +316 hata   +6  rota  7063 mm
   +2742 ms T        D/C/E/F  93 100   6  91  komut  901/ 738  yon   +322 rota   +315 hata   +7  rota  7053 mm
   +2753 ms T        D/C/E/F  97 100  57  91  komut  833/ 806  yon   +321 rota   +315 hata   +7  rota  7045 mm
   +2764 ms T        D/C/E/F  97 100  95  73  komut  751/ 888  yon   +321 rota   +315 hata   +6  rota  7037 mm
   +2768 ms SAG_BAS  D/C/E/F  97 100 100  24  komut  840/   0  yon   +321 rota   +315 hata   +6  rota  7033 mm
   +2779 ms SAG      D/C/E/F  98 100 100   0  komut  840/   0  yon   +321 rota   +315 hata   +6  rota  7025 mm
   +2790 ms SAG      D/C/E/F  96 100  95   9  komut  840/   0  yon   +320 rota   +315 hata   +6  rota  7016 mm
   +2800 ms SAG      D/C/E/F  92 100  95  57  komut  840/   0  yon   +320 rota   +315 hata   +5  rota  7010 mm
   +2810 ms SAG      D/C/E/F  93 100 100  97  komut  840/ 201  yon   +320 rota   +315 hata   +5  rota  7002 mm
   +2820 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +320 rota   +315 hata   +4  rota  6995 mm
   +2831 ms SAG      D/C/E/F  99 100 100  98  komut  840/ 201  yon   +319 rota   +315 hata   +4  rota  6990 mm
   +2841 ms SAG      D/C/E/F  97 100 100  98  komut  840/ 201  yon   +318 rota   +315 hata   +3  rota  6984 mm
   +2853 ms SAG      D/C/E/F  98 100 100 100  komut  840/ 201  yon   +317 rota   +315 hata   +2  rota  6976 mm
   +2863 ms SAG      D/C/E/F 100 100 100 100  komut  840/ 201  yon   +315 rota   +315 hata   +0  rota  6971 mm
   +2873 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +314 rota   +315 hata   -2  rota  6965 mm
   +2883 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +311 rota   +315 hata   -4  rota  6959 mm
   +2893 ms SAG      D/C/E/F 100 100 100 100  komut  840/ 201  yon   +309 rota   +315 hata   -6  rota  6953 mm
   +2903 ms SAG      D/C/E/F 100 100 100 100  komut  840/ 201  yon   +306 rota   +315 hata   -9  rota  6947 mm
   +2914 ms SAG      D/C/E/F 100 100 100 100  komut  840/ 201  yon   +302 rota   +316 hata  -13  rota  6940 mm
   +2924 ms SAG      D/C/E/F  98 100 100 100  komut  840/ 201  yon   +299 rota   +315 hata  -16  rota  6936 mm
   +2936 ms SAG      D/C/E/F  96 100  96  89  komut  840/ 201  yon   +295 rota   +315 hata  -20  rota  6929 mm
   +2946 ms SAG      D/C/E/F  97 100  98   0  komut  840/ 201  yon   +291 rota   +315 hata  -24  rota  6924 mm
   +2956 ms SAG      D/C/E/F  97 100 100  22  komut  840/ 201  yon   +288 rota   +315 hata  -27  rota  6920 mm
   +2978 ms SAG      D/C/E/F  98 100  99  96  komut  840/ 201  yon   +285 rota   +316 hata  -30  rota  6915 mm
   +2990 ms SAG      D/C/E/F  95 100  98  98  komut  840/ 201  yon   +276  (ROTADAN KOPUK)
   +3000 ms SAG      D/C/E/F  95 100  87  98  komut  840/ 201  yon   +272  (ROTADAN KOPUK)
   +3004 ms SAG      D/C/E/F  95 100  14  95  komut  840/ 201  yon   +270  (ROTADAN KOPUK)
   +3014 ms SAG_BIT  D/C/E/F  98 100   0  90  komut -360/ 860  yon   +267  (ROTADAN KOPUK)
   +3025 ms T        D/C/E/F  94  99  58  89  komut -360/ 860  yon   +264  (ROTADAN KOPUK)
   +3035 ms T        D/C/E/F  93  65  92  89  komut -360/ 860  yon   +261  (ROTADAN KOPUK)
   +3047 ms T        D/C/E/F  92   5  92  88  komut -360/ 860  yon   +257  (ROTADAN KOPUK)
   +3057 ms T        D/C/E/F  90   2  89  84  komut -360/ 860  yon   +254  (ROTADAN KOPUK)
   +3068 ms T        D/C/E/F  87  42  88  83  komut -360/ 860  yon   +252  (ROTADAN KOPUK)
   +3079 ms T        D/C/E/F  92  80  89  84  komut  519/ 880  yon   +251  (ROTADAN KOPUK)
   +3091 ms T        D/C/E/F  97  94  91  86  komut  716/ 753  yon   +250  (ROTADAN KOPUK)
   +3103 ms T        D/C/E/F  97  97  91  88  komut  912/ 627  yon   +250 rota   +269 hata  -19  rota  4920 mm
   +3114 ms T        D/C/E/F  96  96  91  88  komut 1000/ 539  yon   +251 rota   +269 hata  -17  rota  4915 mm
   +3124 ms T        D/C/E/F  95  94  90  88  komut 1000/ 480  yon   +252 rota   +269 hata  -16  rota  4911 mm
   +3135 ms T        D/C/E/F  89  49  86  86  komut 1000/ 480  yon   +254 rota   +269 hata  -14  rota  4906 mm
   +3146 ms T        D/C/E/F  85  19  82  83  komut 1000/ 480  yon   +257 rota   +269 hata  -12  rota  4901 mm
   +3156 ms T        D/C/E/F  87   4  83  84  komut 1000/ 503  yon   +259 rota   +269 hata  -10  rota  4898 mm
   +3166 ms T        D/C/E/F  94   0  91  87  komut 1000/ 581  yon   +261 rota   +269 hata   -8  rota  4892 mm
   +3177 ms T        D/C/E/F  92   7  86  88  komut 1000/ 604  yon   +263 rota   +269 hata   -6  rota  4883 mm
   +3189 ms T        D/C/E/F  73  32  77  83  komut 1000/ 526  yon   +264 rota   +269 hata   -4  rota  4876 mm
   +3200 ms T        D/C/E/F  76  54  75  77  komut 1000/ 569  yon   +266 rota   +269 hata   -3  rota  4869 mm
   +3210 ms T        D/C/E/F  86  79  81  84  komut 1000/ 607  yon   +267 rota   +269 hata   -2  rota  4864 mm
   +3221 ms T        D/C/E/F  97  98  90  92  komut 1000/ 571  yon   +268 rota   +269 hata   -1  rota  4856 mm
   +3232 ms T        D/C/E/F  97 100  78  84  komut  986/ 653  yon   +269 rota   +269 hata   +0  rota  4850 mm
   +3243 ms T        D/C/E/F  89  91  47  63  komut  997/ 642  yon   +270 rota   +269 hata   +1  rota  4842 mm
   +3253 ms T        D/C/E/F  82  90  22  52  komut 1000/ 587  yon   +271 rota   +269 hata   +2  rota  4835 mm
   +3264 ms T        D/C/E/F  86  96   0  55  komut  992/ 647  yon   +271 rota   +269 hata   +2  rota  4828 mm
   +3274 ms T        D/C/E/F  94 100   0  59  komut  960/ 679  yon   +271 rota   +269 hata   +3  rota  4821 mm
   +3285 ms T        D/C/E/F  94 100   0  80  komut  927/ 712  yon   +271 rota   +269 hata   +3  rota  4815 mm
   +3297 ms T        D/C/E/F  85  92   4  86  komut  896/ 743  yon   +271 rota   +269 hata   +3  rota  4809 mm
   +3307 ms T        D/C/E/F  81  91  14  87  komut  844/ 795  yon   +271 rota   +269 hata   +2  rota  4802 mm
   +3318 ms T        D/C/E/F  85  94  30  85  komut  831/ 808  yon   +271 rota   +269 hata   +2  rota  4796 mm
   +3328 ms T        D/C/E/F  92  98  48  86  komut  792/ 847  yon   +270 rota   +269 hata   +2  rota  4790 mm
   +3340 ms T        D/C/E/F  87  93  67  88  komut  764/ 875  yon   +270 rota   +269 hata   +1  rota  4783 mm
   +3351 ms T        D/C/E/F  90  97  86  87  komut  752/ 887  yon   +269 rota   +269 hata   +1  rota  4776 mm
   +3363 ms T        D/C/E/F  95 100  95  52  komut  760/ 879  yon   +269 rota   +269 hata   +0  rota  4769 mm
   +3370 ms SAG_BAS  D/C/E/F  95 100  95   7  komut  840/   0  yon   +268 rota   +269 hata   -0  rota  4762 mm
   +3380 ms SAG      D/C/E/F  93 100  99   0  komut  840/   0  yon   +268 rota   +269 hata   -0  rota  4750 mm
   +3390 ms SAG      D/C/E/F  91 100  98  33  komut  840/   0  yon   +268 rota   +269 hata   -1  rota  4744 mm
   +3401 ms SAG      D/C/E/F  94 100  97  84  komut  840/   0  yon   +268 rota   +269 hata   -1  rota  4738 mm
   +3411 ms SAG      D/C/E/F  97 100  97  97  komut  840/ 201  yon   +267 rota   +269 hata   -1  rota  4733 mm
   +3421 ms SAG      D/C/E/F  98 100 100 100  komut  840/ 201  yon   +267 rota   +269 hata   -2  rota  4727 mm
   +3431 ms SAG      D/C/E/F  94 100  98  98  komut  840/ 201  yon   +267 rota   +269 hata   -2  rota  4721 mm
   +3441 ms SAG      D/C/E/F  94 100  98  96  komut  840/ 201  yon   +266 rota   +269 hata   -3  rota  4716 mm
   +3453 ms SAG      D/C/E/F  98 100 100 100  komut  840/ 201  yon   +265 rota   +269 hata   -3  rota  4709 mm
   +3465 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +264 rota   +268 hata   -4  rota  4703 mm
   +3475 ms SAG      D/C/E/F  97 100 100 100  komut  840/ 201  yon   +262 rota   +267 hata   -4  rota  4699 mm
   +3485 ms SAG      D/C/E/F  92 100 100 100  komut  840/ 201  yon   +260 rota   +265 hata   -4  rota  4693 mm
   +3495 ms SAG      D/C/E/F  91 100 100 100  komut  840/ 201  yon   +258 rota   +262 hata   -4  rota  4688 mm
   +3505 ms SAG      D/C/E/F  95 100 100 100  komut  840/ 201  yon   +256 rota   +255 hata   +0  rota  4682 mm
   +3516 ms SAG      D/C/E/F  97 100 100 100  komut  840/ 201  yon   +253 rota   +253 hata   -1  rota  4680 mm
   +3528 ms SAG      D/C/E/F  95 100 100 100  komut  840/ 201  yon   +249 rota   +248 hata   +1  rota  4676 mm
   +3540 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +245 rota   +241 hata   +4  rota  4672 mm
   +3552 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +241 rota   +241 hata   -1  rota  4672 mm
   +3562 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +237 rota   +241 hata   -4  rota  4672 mm
   +3573 ms SAG      D/C/E/F  96 100 100 100  komut  840/ 201  yon   +233 rota   +238 hata   -4  rota  4670 mm
   +3583 ms SAG      D/C/E/F  98 100 100 100  komut  840/ 201  yon   +230 rota   +231 hata   -1  rota  4666 mm
   +3593 ms SAG      D/C/E/F  98 100 100 100  komut  840/ 201  yon   +226 rota   +227 hata   -0  rota  4664 mm
   +3603 ms SAG      D/C/E/F  96 100 100 100  komut  840/ 201  yon   +223 rota   +227 hata   -4  rota  4664 mm
   +3613 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +220 rota   +222 hata   -2  rota  4661 mm
   +3623 ms SAG      D/C/E/F 100 100 100  98  komut  840/ 201  yon   +216 rota   +213 hata   +3  rota  4656 mm
   +3633 ms SAG      D/C/E/F 100 100 100  97  komut  840/ 201  yon   +213 rota   +213 hata   +0  rota  4656 mm
   +3643 ms SAG      D/C/E/F 100 100 100  99  komut  840/ 201  yon   +210 rota   +213 hata   -3  rota  4656 mm
   +3653 ms SAG      D/C/E/F  97 100 100  98  komut  840/ 201  yon   +207 rota   +207 hata   -0  rota  4653 mm
   +3663 ms SAG      D/C/E/F  97 100 100  96  komut  840/ 201  yon   +204 rota   +199 hata   +5  rota  4648 mm
   +3673 ms SAG      D/C/E/F  95 100 100  97  komut  840/ 201  yon   +201 rota   +199 hata   +2  rota  4648 mm
   +3683 ms SAG      D/C/E/F  96 100 100  98  komut  840/ 201  yon   +198 rota   +199 hata   -1  rota  4648 mm
   +3693 ms SAG      D/C/E/F  98 100 100  98  komut  840/ 201  yon   +195 rota   +194 hata   +1  rota  4644 mm
   +3703 ms SAG      D/C/E/F 100 100 100 100  komut  840/ 201  yon   +192 rota   +189 hata   +3  rota  4640 mm
   +3713 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +189 rota   +186 hata   +4  rota  4635 mm
   +3723 ms SAG      D/C/E/F 100 100 100 100  komut  840/ 201  yon   +186 rota   +183 hata   +4  rota  4632 mm
   +3733 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +184 rota   +181 hata   +3  rota  4627 mm
   +3743 ms SAG      D/C/E/F  99 100 100 100  komut  840/ 201  yon   +181 rota   +179 hata   +2  rota  4623 mm
   +3753 ms SAG      D/C/E/F  98 100 100 100  komut  840/ 201  yon   +178 rota   +178 hata   -0  rota  4619 mm
   +3763 ms SAG      D/C/E/F 100 100 100 100  komut  840/ 201  yon   +175 rota   +178 hata   -3  rota  4615 mm
   +3773 ms SAG      D/C/E/F 100  43 100 100  komut  840/ 201  yon   +172 rota   +178 hata   -6  rota  4611 mm
   +3785 ms SAG_BIT  D/C/E/F  96  25 100  97  komut -360/ 860  yon   +168 rota   +177 hata   -9  rota  4607 mm
   +3808 ms T        D/C/E/F  99 100 100 100  komut -360/ 860  yon   +166 rota   +176 hata  -10  rota  4605 mm
   +3818 ms T        D/C/E/F  68 100 100  96  komut -360/ 860  yon   +158 rota   +177 hata  -19  rota  4593 mm
   +3828 ms T        D/C/E/F   2 100 100  91  komut -360/ 860  yon   +156 rota   +177 hata  -22  rota  4590 mm
   +3838 ms T        D/C/E/F   9 100  95  83  komut -360/ 860  yon   +153 rota   +176 hata  -23  rota  4589 mm
   +3848 ms T        D/C/E/F  57  99  92  80  komut  506/ 893  yon   +152 rota   +176 hata  -24  rota  4587 mm
   +3858 ms T        D/C/E/F  86 100  91  83  komut  691/ 778  yon   +151 rota   +177 hata  -26  rota  4585 mm
   +3869 ms T        D/C/E/F  94 100  94  86  komut  870/ 669  yon   +151 rota   +177 hata  -26  rota  4580 mm
   +3879 ms T        D/C/E/F  96 100  93  85  komut 1000/ 546  yon   +152 rota   +178 hata  -26  rota  4576 mm
   +3889 ms T        D/C/E/F  86 100  89  84  komut 1000/ 480  yon   +153 rota   +177 hata  -24  rota  4570 mm
   +3902 ms SOL_BAS  D/C/E/F  26  88  86  81  komut    0/ 840  yon   +155 rota   +178 hata  -23  rota  4565 mm
   +3912 ms SOL      D/C/E/F   0  87  81  76  komut    0/ 840  yon   +157 rota   +178 hata  -20  rota  4559 mm
   +3922 ms SOL      D/C/E/F   0  90  82  76  komut    0/ 840  yon   +159 rota   +178 hata  -19  rota  4557 mm
   +3932 ms SOL      D/C/E/F   6  96  87  82  komut    0/ 840  yon   +161 rota   +179 hata  -17  rota  4554 mm
   +3943 ms SOL      D/C/E/F  32  96  90  82  komut  201/ 840  yon   +163 rota   +178 hata  -15  rota  4548 mm
   +3954 ms SOL      D/C/E/F  58  91  87  80  komut  201/ 840  yon   +165 rota   +178 hata  -13  rota  4544 mm
   +3964 ms SOL      D/C/E/F  76  87  84  78  komut  201/ 840  yon   +167 rota   +178 hata  -11  rota  4540 mm
   +3976 ms SOL      D/C/E/F  83  90  89  81  komut  201/ 840  yon   +169 rota   +178 hata   -9  rota  4537 mm
   +3987 ms SOL      D/C/E/F  90  95  92  84  komut  201/ 840  yon   +171 rota   +178 hata   -7  rota  4534 mm
   +3997 ms SOL      D/C/E/F  89  95  93  85  komut  201/ 840  yon   +173 rota   +179 hata   -6  rota  4532 mm
   +4007 ms SOL      D/C/E/F  88  92  90  79  komut  201/ 840  yon   +175 rota   +178 hata   -4  rota  4528 mm
   +4017 ms SOL      D/C/E/F  87  80  87  79  komut  201/ 840  yon   +176 rota   +178 hata   -2  rota  4525 mm
   +4022 ms SOL      D/C/E/F  87  46  87  79  komut  201/ 840  yon   +177 rota   +178 hata   -1  rota  4523 mm
   +4034 ms SOL_BIT  D/C/E/F  84  10  88  80  komut  860/-360  yon   +180 rota   +178 hata   +2  rota  4519 mm
   +4044 ms T        D/C/E/F  89   0  88  82  komut  860/-360  yon   +182 rota   +178 hata   +5  rota  4515 mm
   +4054 ms T        D/C/E/F  88  10  89  85  komut  860/-360  yon   +184 rota   +178 hata   +6  rota  4513 mm
   +4064 ms T        D/C/E/F  89  52  91  86  komut  860/-360  yon   +186 rota   +178 hata   +8  rota  4509 mm
   +4076 ms T        D/C/E/F  89  95  78  85  komut  860/-360  yon   +189 rota   +179 hata  +10  rota  4506 mm
   +4088 ms T        D/C/E/F  90  96  57  86  komut  860/   0  yon   +190 rota   +179 hata  +12  rota  4502 mm
   +4098 ms T        D/C/E/F  88  96  64  89  komut  830/ 569  yon   +191 rota   +179 hata  +12  rota  4500 mm
   +4110 ms T        D/C/E/F  85  96  89  91  komut  693/ 776  yon   +191 rota   +179 hata  +13  rota  4497 mm
   +4120 ms T        D/C/E/F  88  98  94  94  komut  582/ 957  yon   +191 rota   +179 hata  +12  rota  4493 mm
   +4131 ms T        D/C/E/F  87  98  95  91  komut  480/1000  yon   +190 rota   +178 hata  +11  rota  4489 mm
   +4143 ms T        D/C/E/F  86  97  94  89  komut  480/1000  yon   +188 rota   +178 hata   +9  rota  4483 mm
   +4153 ms T        D/C/E/F  85  94  91  86  komut  480/1000  yon   +186 rota   +179 hata   +7  rota  4476 mm
   +4164 ms T        D/C/E/F  86  94  95  86  komut  480/1000  yon   +184 rota   +178 hata   +5  rota  4473 mm
   +4174 ms T        D/C/E/F  89  99  99  90  komut  480/1000  yon   +182 rota   +178 hata   +3  rota  4468 mm
   +4184 ms T        D/C/E/F  94 100  97  92  komut  480/1000  yon   +180 rota   +178 hata   +1  rota  4462 mm
   +4194 ms T        D/C/E/F  91 100  89  85  komut  480/1000  yon   +178 rota   +178 hata   -0  rota  4456 mm
   +4205 ms T        D/C/E/F  87  87  86  77  komut  481/1000  yon   +176 rota   +178 hata   -2  rota  4449 mm
   +4215 ms T        D/C/E/F  87  90  88  81  komut  572/1000  yon   +175 rota   +178 hata   -4  rota  4442 mm
   +4227 ms T        D/C/E/F  92 100  97  89  komut  651/ 988  yon   +173 rota   +178 hata   -5  rota  4435 mm
   +4239 ms T        D/C/E/F  98 100 100  94  komut  670/ 969  yon   +172 rota   +178 hata   -6  rota  4425 mm
   +4250 ms T        D/C/E/F  92  99 100  86  komut  687/ 952  yon   +171 rota   +178 hata   -7  rota  4419 mm
   +4261 ms T        D/C/E/F  87  91  88  82  komut  708/ 931  yon   +170 rota   +177 hata   -7  rota  4412 mm
   +4272 ms T        D/C/E/F  87  88  90  86  komut  765/ 874  yon   +170 rota   +177 hata   -7  rota  4406 mm
   +4282 ms T        D/C/E/F  91  91  92  87  komut  811/ 828  yon   +170 rota   +176 hata   -7  rota  4399 mm
   +4293 ms T        D/C/E/F  92  93  90  85  komut  836/ 803  yon   +170 rota   +176 hata   -6  rota  4391 mm
   +4304 ms T        D/C/E/F  92  91  89  82  komut  895/ 744  yon   +170 rota   +176 hata   -6  rota  4385 mm
   +4315 ms T        D/C/E/F  91  94  90  84  komut  916/ 723  yon   +170 rota   +176 hata   -5  rota  4384 mm
   +4325 ms T        D/C/E/F  92  95  93  88  komut  933/ 706  yon   +171 rota   +176 hata   -5  rota  4384 mm
   +4336 ms T        D/C/E/F  91  93  91  85  komut  931/ 708  yon   +172 rota   +176 hata   -4  rota  4384 mm
   +4348 ms T        D/C/E/F  88  92  90  86  komut  908/ 731  yon   +172 rota   +176 hata   -4  rota  4384 mm
   +4358 ms T        D/C/E/F  90  93  95  89  komut  878/ 761  yon   +173 rota   +176 hata   -3  rota  4384 mm
   +4369 ms T        D/C/E/F  94  96  95  90  komut  839/ 800  yon   +173 rota   +176 hata   -3  rota  4384 mm
   +4379 ms T        D/C/E/F  94  96  91  88  komut  814/ 825  yon   +173 rota   +176 hata   -3  rota  4384 mm
   +4390 ms T        D/C/E/F  90  93  88  85  komut  785/ 854  yon   +173 rota   +176 hata   -3  rota  4384 mm
   +4400 ms T        D/C/E/F  86  90  86  84  komut  757/ 882  yon   +173 rota   +176 hata   -3  rota  4384 mm
   +4410 ms T        D/C/E/F  93  95  91  87  komut  750/ 889  yon   +172 rota   +176 hata   -3  rota  4384 mm
   +4421 ms T        D/C/E/F  93  94  91  87  komut  750/ 889  yon   +172 rota   +176 hata   -4  rota  4384 mm
   +4431 ms T        D/C/E/F  83  93  88  84  komut  754/ 885  yon   +171 rota   +176 hata   -4  rota  4384 mm
   +4442 ms T        D/C/E/F  85  93  86  83  komut  767/ 872  yon   +171 rota   +176 hata   -5  rota  4384 mm
   +4453 ms T        D/C/E/F  91  97  90  86  komut  773/ 866  yon   +171 rota   +176 hata   -5  rota  4384 mm
   +4464 ms T        D/C/E/F  95 100  95  92  komut  794/ 845  yon   +170 rota   +176 hata   -5  rota  4384 mm
   +4475 ms T        D/C/E/F  89  96  95  91  komut  795/ 844  yon   +170 rota   +176 hata   -5  rota  4384 mm
   +4485 ms T        D/C/E/F  77  89  89  86  komut  815/ 824  yon   +170 rota   +176 hata   -6  rota  4384 mm
   +4498 ms T        D/C/E/F  52  88  85  82  komut  835/ 804  yon   +170 rota   +176 hata   -6  rota  4384 mm
   +4508 ms T        D/C/E/F  42  91  88  87  komut  843/ 796  yon   +170 rota   +176 hata   -5  rota  4382 mm
   +4513 ms SOL_BAS  D/C/E/F  36  93  88  87  komut    0/ 840  yon   +170 rota   +176 hata   -5  rota  4382 mm
   +4523 ms SOL      D/C/E/F  32  94  89  85  komut    0/ 840  yon   +170 rota   +176 hata   -6  rota  4371 mm
   +4533 ms SOL      D/C/E/F  30  93  87  87  komut    0/ 840  yon   +171 rota   +177 hata   -6  rota  4363 mm
   +4543 ms SOL      D/C/E/F  28  97  90  92  komut    0/ 840  yon   +171 rota   +177 hata   -6  rota  4357 mm
   +4553 ms SOL      D/C/E/F  27 100  96  95  komut  201/ 840  yon   +171 rota   +177 hata   -6  rota  4350 mm
   +4565 ms SOL      D/C/E/F  27 100  93  94  komut  201/ 840  yon   +172 rota   +177 hata   -6  rota  4346 mm
   +4591 ms SOL      D/C/E/F  26  96  90  89  komut  201/ 840  yon   +172 rota   +177 hata   -5  rota  4341 mm
   +4603 ms SOL      D/C/E/F  56 100  96  92  komut  201/ 840  yon   +175 rota   +178 hata   -3  rota  4324 mm
   +4613 ms SOL      D/C/E/F  77 100  98  94  komut  201/ 840  yon   +176 rota   +178 hata   -1  rota  4318 mm
   +4625 ms SOL      D/C/E/F 100 100 100  94  komut  201/ 840  yon   +179 rota   +178 hata   +0  rota  4312 mm
   +4635 ms SOL      D/C/E/F 100 100 100  96  komut  201/ 840  yon   +181 rota   +180 hata   +1  rota  4306 mm
   +4647 ms SOL      D/C/E/F 100 100 100  96  komut  201/ 840  yon   +184 rota   +181 hata   +4  rota  4304 mm
   +4657 ms SOL      D/C/E/F 100  42 100  95  komut  201/ 840  yon   +187 rota   +181 hata   +7  rota  4304 mm
   +4658 ms SOL      D/C/E/F 100  42 100  95  komut  201/ 840  yon   +187 rota   +181 hata   +7  rota  4304 mm
   +4670 ms SOL_BIT  D/C/E/F 100   0 100  94  komut  860/-360  yon   +192 rota   +180 hata  +11  rota  4304 mm
   +4680 ms T        D/C/E/F  99  29  98  82  komut  860/-360  yon   +195 rota   +180 hata  +15  rota  4304 mm
   +4691 ms T        D/C/E/F 100 100  42  68  komut  860/-360  yon   +199 rota   +181 hata  +17  rota  4304 mm
   +4703 ms T        D/C/E/F 100 100   0  67  komut  860/-360  yon   +203 rota   +180 hata  +23  rota  4304 mm
   +4715 ms T        D/C/E/F  98 100  57  97  komut  860/-360  yon   +207 rota   +180 hata  +26  rota  4304 mm
   +4725 ms T        D/C/E/F  91  99  98  99  komut  860/-200  yon   +209 rota   +181 hata  +28  rota  4304 mm
   +4735 ms T        D/C/E/F  88  99  96  50  komut  948/ 451  yon   +211 rota   +181 hata  +30  rota  4304 mm
   +4741 ms SAG_BAS  D/C/E/F  82  94  90   3  komut  840/   0  yon   +212 rota   +180 hata  +31  rota  4304 mm
   +4751 ms SAG      D/C/E/F  83  91  90   0  komut  840/   0  yon   +212 rota   +181 hata  +31  rota  4304 mm
   +4762 ms SAG      D/C/E/F  84  93  91   1  komut  840/   0  yon   +212 rota   +181 hata  +31  rota  4304 mm
   +4772 ms SAG      D/C/E/F  89  96  91   1  komut  840/   0  yon   +211 rota   +180 hata  +31  rota  4304 mm
   +4783 ms SAG      D/C/E/F  89  95  89   0  komut  840/ 201  yon   +209 rota   +180 hata  +29  rota  4304 mm
   +4793 ms SAG      D/C/E/F  85  93  85   0  komut  840/ 201  yon   +207 rota   +180 hata  +26  rota  4304 mm
   +4803 ms SAG      D/C/E/F  82  85  82   3  komut  840/ 201  yon   +205 rota   +180 hata  +24  rota  4304 mm
   +4813 ms SAG      D/C/E/F  82  87  80  24  komut  840/ 201  yon   +202 rota   +180 hata  +21  rota  4304 mm
   +4823 ms SAG      D/C/E/F  84  88  82  57  komut  840/ 201  yon   +199 rota   +180 hata  +18  rota  4304 mm
   +4835 ms SAG      D/C/E/F  86  93  76  92  komut  840/ 201  yon   +195 rota   +180 hata  +15  rota  4304 mm
   +4839 ms SAG      D/C/E/F  86  93  43  92  komut  840/ 201  yon   +194 rota   +180 hata  +13  rota  4304 mm
   +4850 ms SAG_BIT  D/C/E/F  85  93   4  93  komut -360/ 860  yon   +190 rota   +181 hata  +10  rota  4304 mm
   +4862 ms T        D/C/E/F  87  93   0  86  komut -360/ 860  yon   +186 rota   +180 hata   +6  rota  4304 mm
   +4872 ms T        D/C/E/F  90  93  24  87  komut -360/ 860  yon   +183 rota   +180 hata   +3  rota  4304 mm
   +4882 ms T        D/C/E/F  93  72  68  85  komut -200/ 860  yon   +180 rota   +180 hata   -1  rota  4304 mm
   +4894 ms T        D/C/E/F  93  38  85  83  komut -200/ 860  yon   +176 rota   +180 hata   -3  rota  4304 mm
   +4904 ms T        D/C/E/F  91  12  85  81  komut  440/ 960  yon   +175 rota   +180 hata   -5  rota  4304 mm
   +4916 ms T        D/C/E/F  91   2  86  82  komut  475/ 995  yon   +173 rota   +180 hata   -8  rota  4304 mm
   +4926 ms T        D/C/E/F  90   1  86  82  komut  544/ 995  yon   +172 rota   +180 hata   -8  rota  4304 mm
   +4936 ms T        D/C/E/F  92   1  87  84  komut  683/ 926  yon   +171 rota   +180 hata   -9  rota  4304 mm
   +4947 ms T        D/C/E/F  90   4  86  84  komut  788/ 851  yon   +171 rota   +180 hata   -9  rota  4304 mm
   +4958 ms T        D/C/E/F  88  13  83  83  komut  881/ 758  yon   +172 rota   +180 hata   -9  rota  4304 mm
   +4969 ms T        D/C/E/F  85  34  78  82  komut  969/ 670  yon   +173 rota   +180 hata   -8  rota  4304 mm
   +4979 ms T        D/C/E/F  84  59  57  81  komut 1000/ 517  yon   +174 rota   +180 hata   -6  rota  4304 mm
   +4989 ms T        D/C/E/F  85  84  27  84  komut 1000/ 480  yon   +175 rota   +181 hata   -5  rota  4304 mm
   +5001 ms T        D/C/E/F  91  97   1  87  komut 1000/ 480  yon   +177 rota   +180 hata   -4  rota  4304 mm
   +5011 ms T        D/C/E/F  85  91   0  73  komut 1000/ 480  yon   +178 rota   +180 hata   -2  rota  4304 mm
   +5022 ms SAG_BAS  D/C/E/F  80  86  52  32  komut  840/   0  yon   +180 rota   +180 hata   -1  rota  4304 mm
   +5032 ms SAG      D/C/E/F  81  88  80   2  komut  840/   0  yon   +180 rota   +180 hata   +0  rota  4304 mm
   +5044 ms SAG      D/C/E/F  86  94  86   0  komut  840/   0  yon   +182 rota   +180 hata   +1  rota  4304 mm
   +5054 ms SAG      D/C/E/F  93  98  90  16  komut  840/   0  yon   +182 rota   +180 hata   +2  rota  4304 mm
   +5064 ms SAG      D/C/E/F  92  96  87  55  komut  840/ 201  yon   +183 rota   +180 hata   +2  rota  4304 mm
   +5076 ms SAG      D/C/E/F  79  90  83  81  komut  840/ 201  yon   +183 rota   +181 hata   +2  rota  4304 mm
   +5086 ms SAG      D/C/E/F  81  86  81  81  komut  840/ 201  yon   +183 rota   +180 hata   +3  rota  4304 mm
   +5097 ms SAG      D/C/E/F  83  88  83  85  komut  840/ 201  yon   +183 rota   +180 hata   +2  rota  4304 mm
   +5107 ms SAG      D/C/E/F  81  90  86  85  komut  840/ 201  yon   +182 rota   +180 hata   +2  rota  4304 mm
   +5117 ms SAG      D/C/E/F  77  88  84  84  komut  840/ 201  yon   +181 rota   +180 hata   +0  rota  4304 mm
   +5127 ms SAG      D/C/E/F  78  87  84  85  komut  840/ 201  yon   +180 rota   +181 hata   -1  rota  4304 mm
   +5138 ms SAG      D/C/E/F  81  95  86  87  komut  840/ 201  yon   +177 rota   +180 hata   -3  rota  4304 mm
   +5148 ms SAG      D/C/E/F  83  94  89  88  komut  840/ 201  yon   +175 rota   +180 hata   -5  rota  4304 mm
   +5158 ms SAG      D/C/E/F  84  95  90  89  komut  840/ 201  yon   +173 rota   +180 hata   -8  rota  4304 mm
   +5168 ms SAG      D/C/E/F  86  95  90  88  komut  840/ 201  yon   +170 rota   +180 hata  -10  rota  4304 mm
   +5178 ms SAG      D/C/E/F  87  97  93  89  komut  840/ 201  yon   +168 rota   +180 hata  -13  rota  4304 mm
   +5188 ms SAG      D/C/E/F  89 100  96  92  komut  840/ 201  yon   +164 rota   +181 hata  -16  rota  4304 mm
   +5199 ms SAG      D/C/E/F  91 100  97  95  komut  840/ 201  yon   +162 rota   +180 hata  -19  rota  4304 mm
   +5211 ms SAG      D/C/E/F  89 100  95  94  komut  840/ 201  yon   +158 rota   +182 hata  -24  rota  4302 mm
   +5221 ms SAG      D/C/E/F  88  99  95  95  komut  840/ 201  yon   +155 rota   +183 hata  -28  rota  4299 mm
   +5232 ms SAG      D/C/E/F  92 100  98  96  komut  840/ 201  yon   +152 rota   +183 hata  -32  rota  4300 mm
   +5242 ms SAG      D/C/E/F  96 100 100  99  komut  840/ 201  yon   +149 rota   +180 hata  -31  rota  4309 mm
   +5252 ms SAG      D/C/E/F  94 100  98  94  komut  840/ 201  yon   +145  (ROTADAN KOPUK)
   +5264 ms SAG      D/C/E/F  89 100  95  93  komut  840/ 201  yon   +141  (ROTADAN KOPUK)
   +5274 ms SAG      D/C/E/F  91 100  95  89  komut  840/ 201  yon   +138  (ROTADAN KOPUK)
   +5284 ms SAG      D/C/E/F  94 100  97  61  komut  840/ 201  yon   +135  (ROTADAN KOPUK)
   +5294 ms SAG      D/C/E/F  92 100  97  20  komut  840/ 201  yon   +132  (ROTADAN KOPUK)
   +5304 ms SAG      D/C/E/F  90 100  96   0  komut  840/ 201  yon   +129  (ROTADAN KOPUK)
   +5314 ms SAG      D/C/E/F  91 100  94   0  komut  840/ 201  yon   +126  (ROTADAN KOPUK)
   +5324 ms SAG      D/C/E/F  94 100  97  24  komut  840/ 201  yon   +123  (ROTADAN KOPUK)
   +5336 ms SAG      D/C/E/F  96 100 100  67  komut  840/ 201  yon   +120  (ROTADAN KOPUK)
   +5348 ms SAG      D/C/E/F  96 100 100  94  komut  840/ 201  yon   +116  (ROTADAN KOPUK)
   +5359 ms SAG      D/C/E/F  94 100 100  95  komut  840/ 201  yon   +113  (ROTADAN KOPUK)
   +5371 ms SAG      D/C/E/F  92 100  98  95  komut  840/ 201  yon   +110  (ROTADAN KOPUK)
   +5381 ms SAG      D/C/E/F  92 100  75  96  komut  840/ 201  yon   +107  (ROTADAN KOPUK)
   +5386 ms SAG      D/C/E/F  92 100  30  96  komut  840/ 201  yon   +106  (ROTADAN KOPUK)
   +5396 ms SAG_BIT  D/C/E/F  94 100   0  92  komut -360/ 860  yon   +103  (ROTADAN KOPUK)
   +5408 ms T        D/C/E/F  91 100   0  94  komut -360/ 860  yon    +99  (ROTADAN KOPUK)
   +5421 ms T        D/C/E/F  93 100  46  93  komut -360/ 860  yon    +96  (ROTADAN KOPUK)
   +5431 ms T        D/C/E/F  99 100  96  92  komut -360/ 860  yon    +93  (ROTADAN KOPUK)
   +5443 ms T        D/C/E/F  99  17 100  90  komut -360/ 860  yon    +90  (ROTADAN KOPUK)
   +5466 ms T        D/C/E/F  98   0  96  87  komut -360/ 860  yon    +88  (ROTADAN KOPUK)
   +5476 ms T        D/C/E/F 100   2  95  84  komut  624/ 775  yon    +86  (ROTADAN KOPUK)
   +5487 ms T        D/C/E/F 100   0  97  89  komut  810/ 659  yon    +87  (ROTADAN KOPUK)
   +5498 ms T        D/C/E/F 100   0 100  91  komut  966/ 573  yon    +88  (ROTADAN KOPUK)
   +5509 ms T        D/C/E/F 100   6 100  93  komut 1000/ 480  yon    +90  (ROTADAN KOPUK)
   +5521 ms T        D/C/E/F  95  95  94  91  komut 1000/ 480  yon    +93  (ROTADAN KOPUK)
   +5533 ms T        D/C/E/F  87  94  60  87  komut 1000/ 480  yon    +96  (ROTADAN KOPUK)
   +5543 ms T        D/C/E/F  86  96  12  85  komut 1000/ 480  yon    +99  (ROTADAN KOPUK)
   +5553 ms T        D/C/E/F  93 100   0  87  komut 1000/ 480  yon   +101  (ROTADAN KOPUK)
   +5564 ms T        D/C/E/F  92  98  13  88  komut 1000/ 480  yon   +104  (ROTADAN KOPUK)
   +5574 ms T        D/C/E/F  75  91  55  84  komut 1000/ 480  yon   +106  (ROTADAN KOPUK)
   +5584 ms T        D/C/E/F  76  83  81  79  komut 1000/ 480  yon   +107  (ROTADAN KOPUK)
   +5594 ms T        D/C/E/F  90  89  84  82  komut 1000/ 480  yon   +109  (ROTADAN KOPUK)
   +5605 ms T        D/C/E/F 100 100  97  92  komut 1000/ 482  yon   +111  (ROTADAN KOPUK)
   +5616 ms T        D/C/E/F  97 100 100  94  komut 1000/ 541  yon   +112  (ROTADAN KOPUK)
   +5628 ms T        D/C/E/F  87 100  98  51  komut 1000/ 523  yon   +114  (ROTADAN KOPUK)
   +5631 ms SAG_BAS  D/C/E/F  82  92  90   6  komut  840/   0  yon   +114  (ROTADAN KOPUK)
   +5641 ms SAG      D/C/E/F  82  93  91   0  komut  840/   0  yon   +116  (ROTADAN KOPUK)
   +5653 ms SAG      D/C/E/F  83  96  94   4  komut  840/   0  yon   +117  (ROTADAN KOPUK)
   +5665 ms SAG      D/C/E/F  87  98  97  33  komut  840/   0  yon   +117  (ROTADAN KOPUK)
   +5676 ms SAG      D/C/E/F  88  98  95  55  komut  840/ 201  yon   +118  (ROTADAN KOPUK)
   +5686 ms SAG      D/C/E/F  87  96  96  73  komut  840/ 201  yon   +117  (ROTADAN KOPUK)
   +5696 ms SAG      D/C/E/F  86  97 100  96  komut  840/ 201  yon   +117  (ROTADAN KOPUK)
   +5706 ms SAG      D/C/E/F  94 100 100  95  komut  840/ 201  yon   +116  (ROTADAN KOPUK)
   +5716 ms SAG      D/C/E/F  93 100  99  88  komut  840/ 201  yon   +115  (ROTADAN KOPUK)
   +5728 ms SAG      D/C/E/F  85  96  95  85  komut  840/ 201  yon   +114  (ROTADAN KOPUK)
   +5738 ms SAG      D/C/E/F  83  95  96  80  komut  840/ 201  yon   +112  (ROTADAN KOPUK)
   +5750 ms SAG      D/C/E/F  90 100 100  58  komut  840/ 201  yon   +110  (ROTADAN KOPUK)
   +5761 ms SAG      D/C/E/F  95 100 100  26  komut  840/ 201  yon   +107  (ROTADAN KOPUK)
   +5771 ms SAG      D/C/E/F  91 100 100   0  komut  840/ 201  yon   +105  (ROTADAN KOPUK)
   +5781 ms SAG      D/C/E/F  93  99 100  22  komut  840/ 201  yon   +102  (ROTADAN KOPUK)
   +5791 ms SAG      D/C/E/F 100 100 100  79  komut  840/ 201  yon   +100  (ROTADAN KOPUK)
   +5802 ms SAG      D/C/E/F 100 100 100 100  komut  840/ 201  yon    +97  (ROTADAN KOPUK)
   +5812 ms SAG      D/C/E/F  97 100 100 100  komut  840/ 201  yon    +94  (ROTADAN KOPUK)
   +5823 ms SAG      D/C/E/F  93 100  99  99  komut  840/ 201  yon    +91  (ROTADAN KOPUK)
   +5833 ms SAG      D/C/E/F  93 100  55  96  komut  840/ 201  yon    +88 rota    +88 hata   +0  rota  4800 mm
   +5843 ms SAG      D/C/E/F  94 100   0  99  komut  840/ 201  yon    +85 rota    +87 hata   -3  rota  4804 mm
   +5845 ms SAG      D/C/E/F  94 100   0  99  komut  840/ 201  yon    +85 rota    +87 hata   -3  rota  4804 mm
   +5855 ms SAG_BIT  D/C/E/F  97 100   9  96  komut -360/ 860  yon    +81 rota    +89 hata   -8  rota  4811 mm
   +5865 ms T        D/C/E/F  98 100  82  96  komut -360/ 860  yon    +78 rota    +88 hata  -10  rota  4814 mm
```

### 2. ROTADAN_KOPMA  (21.11 - 22.24 sn)
Yer: rota 5784 mm: onceki eleman 33 L45S (216 mm geride), sonraki 32 R90S (108 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +52 derece farkli
- olaydan once cizgi: -140 ms robotun SOLUNDA 17 mm, -74 ms robotun SOLUNDA 40 mm, -64 ms robotun SOLUNDA 59 mm, -54 ms robotun SOLUNDA 59 mm, -44 ms robotun SOLUNDA 55 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -120 ms SOL      D/C/E/F  92 100  93  84  komut  201/ 840  yon   +238 rota   +224 hata  +13  rota  5745 mm
    -110 ms SOL      D/C/E/F  93 100  95  88  komut  201/ 840  yon   +239 rota   +224 hata  +15  rota  5750 mm
     -99 ms SOL      D/C/E/F  94 100  96  87  komut  201/ 840  yon   +240 rota   +224 hata  +16  rota  5753 mm
     -74 ms SOL      D/C/E/F  58 100  94  87  komut  201/ 840  yon   +242 rota   +224 hata  +18  rota  5757 mm
     -64 ms SOL      D/C/E/F  25 100  97  92  komut  201/ 840  yon   +247 rota   +224 hata  +23  rota  5768 mm
     -54 ms SOL      D/C/E/F   0  89 100  93  komut  201/ 840  yon   +250 rota   +225 hata  +25  rota  5772 mm
     -44 ms SOL      D/C/E/F   1  73 100  97  komut  201/ 840  yon   +252 rota   +224 hata  +28  rota  5777 mm
     -34 ms SOL      D/C/E/F  94  83 100  96  komut  201/ 840  yon   +255 rota   +225 hata  +31  rota  5781 mm
     -22 ms SOL      D/C/E/F  98 100  98  93  komut  201/ 840  yon   +259 rota   +226 hata  +33  rota  5784 mm
     -11 ms SOL      D/C/E/F 100 100 100  92  komut  201/ 840  yon   +262 rota   +229 hata  +33  rota  5784 mm
      +0 ms SOL      D/C/E/F 100  93  93  92  komut  201/ 840  yon   +265  (ROTADAN KOPUK)
     +10 ms SOL      D/C/E/F 100  23  62  92  komut  201/ 840  yon   +268  (ROTADAN KOPUK)
     +11 ms SOL      D/C/E/F 100  23  62  92  komut  201/ 840  yon   +268  (ROTADAN KOPUK)
     +23 ms SOL_BIT  D/C/E/F  92   0  90  87  komut  860/-360  yon   +273  (ROTADAN KOPUK)
     +35 ms T        D/C/E/F  93  48  92  85  komut  860/-360  yon   +276  (ROTADAN KOPUK)
     +45 ms T        D/C/E/F  93  97  67  95  komut  860/-360  yon   +280  (ROTADAN KOPUK)
     +55 ms T        D/C/E/F  92  99   0  92  komut  860/-360  yon   +282  (ROTADAN KOPUK)
     +67 ms T        D/C/E/F  90  99   2  61  komut  860/-360  yon   +285  (ROTADAN KOPUK)
     +79 ms T        D/C/E/F  87  99  56  82  komut  860/-360  yon   +287  (ROTADAN KOPUK)
     +92 ms T        D/C/E/F  90 100  90  97  komut  828/ 571  yon   +288  (ROTADAN KOPUK)
    +102 ms T        D/C/E/F  92 100  93  95  komut  707/ 762  yon   +289  (ROTADAN KOPUK)
    +114 ms T        D/C/E/F  94 100  98  97  komut  573/ 966  yon   +288  (ROTADAN KOPUK)
    +125 ms T        D/C/E/F  95 100  94  95  komut  485/1000  yon   +287  (ROTADAN KOPUK)
    +139 ms T        D/C/E/F  90  95  83  87  komut  480/1000  yon   +285  (ROTADAN KOPUK)
    +151 ms T        D/C/E/F  87  89  55  50  komut  480/1000  yon   +282  (ROTADAN KOPUK)
    +163 ms T        D/C/E/F  84  87   4  51  komut  581/1000  yon   +280  (ROTADAN KOPUK)
    +173 ms T        D/C/E/F  87  90   0  68  komut  605/1000  yon   +278  (ROTADAN KOPUK)
    +183 ms T        D/C/E/F  89  93   0  86  komut  663/ 976  yon   +277  (ROTADAN KOPUK)
    +195 ms T        D/C/E/F  85  91   5  80  komut  683/ 956  yon   +275  (ROTADAN KOPUK)
    +206 ms T        D/C/E/F  79  81  22  74  komut  648/ 991  yon   +274  (ROTADAN KOPUK)
    +216 ms T        D/C/E/F  80  86  41  82  komut  678/ 961  yon   +272  (ROTADAN KOPUK)
    +228 ms T        D/C/E/F  87  96  69  96  komut  650/ 989  yon   +271  (ROTADAN KOPUK)
    +238 ms T        D/C/E/F  96 100  91  93  komut  669/ 970  yon   +270  (ROTADAN KOPUK)
    +249 ms T        D/C/E/F  90  91  84  86  komut  691/ 948  yon   +269  (ROTADAN KOPUK)
    +260 ms T        D/C/E/F  85  76  83  81  komut  684/ 955  yon   +268  (ROTADAN KOPUK)
    +270 ms T        D/C/E/F  86  64  86  80  komut  701/ 938  yon   +268  (ROTADAN KOPUK)
    +280 ms T        D/C/E/F  94  51  92  83  komut  716/ 923  yon   +267  (ROTADAN KOPUK)
    +290 ms T        D/C/E/F  94  44  90  84  komut  737/ 902  yon   +267  (ROTADAN KOPUK)
    +301 ms T        D/C/E/F  88  37  86  81  komut  771/ 868  yon   +267  (ROTADAN KOPUK)
    +311 ms T        D/C/E/F  88  35  86  86  komut  772/ 867  yon   +267  (ROTADAN KOPUK)
    +322 ms T        D/C/E/F  91  39  93  92  komut  795/ 844  yon   +267  (ROTADAN KOPUK)
    +332 ms T        D/C/E/F  95  46  96  97  komut  804/ 835  yon   +268  (ROTADAN KOPUK)
    +342 ms T        D/C/E/F  95  56  95  93  komut  828/ 811  yon   +268  (ROTADAN KOPUK)
    +355 ms T        D/C/E/F  95  62  93  91  komut  830/ 809  yon   +268  (ROTADAN KOPUK)
    +365 ms T        D/C/E/F  96  67  95  93  komut  828/ 811  yon   +268  (ROTADAN KOPUK)
    +375 ms T        D/C/E/F  95  71  97  96  komut  830/ 809  yon   +269  (ROTADAN KOPUK)
    +385 ms T        D/C/E/F  97  76  96  96  komut  831/ 808  yon   +269  (ROTADAN KOPUK)
    +395 ms T        D/C/E/F  96  80  95  91  komut  835/ 804  yon   +269  (ROTADAN KOPUK)
    +407 ms T        D/C/E/F  95  84  96  91  komut  820/ 819  yon   +269  (ROTADAN KOPUK)
    +418 ms T        D/C/E/F  98  88  99  94  komut  816/ 823  yon   +269  (ROTADAN KOPUK)
    +430 ms T        D/C/E/F  97  93 100  96  komut  819/ 820  yon   +269  (ROTADAN KOPUK)
    +440 ms T        D/C/E/F  97  93  98  95  komut  811/ 828  yon   +269  (ROTADAN KOPUK)
    +450 ms T        D/C/E/F  98  93  98  92  komut  813/ 826  yon   +269  (ROTADAN KOPUK)
    +460 ms T        D/C/E/F 100  93  97  93  komut  810/ 829  yon   +269  (ROTADAN KOPUK)
    +470 ms T        D/C/E/F  99  93  97  93  komut  811/ 828  yon   +269  (ROTADAN KOPUK)
    +480 ms T        D/C/E/F  96  90  96  89  komut  797/ 842  yon   +269  (ROTADAN KOPUK)
    +490 ms T        D/C/E/F  94  89  93  86  komut  806/ 833  yon   +269  (ROTADAN KOPUK)
    +501 ms T        D/C/E/F  93  91  94  89  komut  809/ 830  yon   +269  (ROTADAN KOPUK)
    +511 ms T        D/C/E/F  97  92 100  92  komut  799/ 840  yon   +269  (ROTADAN KOPUK)
    +522 ms T        D/C/E/F  98  91 100  94  komut  804/ 835  yon   +269  (ROTADAN KOPUK)
    +532 ms T        D/C/E/F  99  90  98  94  komut  806/ 833  yon   +269  (ROTADAN KOPUK)
    +543 ms T        D/C/E/F  98  92 100  95  komut  814/ 825  yon   +269  (ROTADAN KOPUK)
    +556 ms T        D/C/E/F 100  91 100  95  komut  818/ 821  yon   +269  (ROTADAN KOPUK)
    +567 ms T        D/C/E/F 100  93 100  95  komut  823/ 816  yon   +269  (ROTADAN KOPUK)
    +578 ms T        D/C/E/F  97  95 100  96  komut  823/ 816  yon   +269  (ROTADAN KOPUK)
    +588 ms T        D/C/E/F  98  98 100  97  komut  836/ 803  yon   +269  (ROTADAN KOPUK)
    +599 ms T        D/C/E/F 100 100 100 100  komut  838/ 801  yon   +269  (ROTADAN KOPUK)
    +610 ms T        D/C/E/F 100 100 100 100  komut  836/ 803  yon   +269  (ROTADAN KOPUK)
    +622 ms T        D/C/E/F 100 100 100 100  komut  829/ 810  yon   +269  (ROTADAN KOPUK)
    +633 ms T        D/C/E/F 100 100 100 100  komut  827/ 812  yon   +269  (ROTADAN KOPUK)
    +646 ms T        D/C/E/F 100 100 100 100  komut  813/ 826  yon   +269  (ROTADAN KOPUK)
    +658 ms T        D/C/E/F 100 100 100 100  komut  817/ 822  yon   +269  (ROTADAN KOPUK)
    +680 ms T        D/C/E/F 100 100 100 100  komut  806/ 833  yon   +269  (ROTADAN KOPUK)
    +690 ms T        D/C/E/F 100  97  80  97  komut  830/ 809  yon   +269  (ROTADAN KOPUK)
    +701 ms T        D/C/E/F 100  99  40  95  komut  892/ 747  yon   +269  (ROTADAN KOPUK)
    +712 ms T        D/C/E/F 100  99   4  80  komut  939/ 700  yon   +269  (ROTADAN KOPUK)
    +723 ms T        D/C/E/F 100  97   0  68  komut  923/ 716  yon   +269  (ROTADAN KOPUK)
    +735 ms T        D/C/E/F 100  96  22  69  komut  881/ 758  yon   +269  (ROTADAN KOPUK)
    +746 ms T        D/C/E/F 100  94  92  85  komut  796/ 843  yon   +269  (ROTADAN KOPUK)
    +756 ms T        D/C/E/F  99  92  89  75  komut  776/ 863  yon   +269  (ROTADAN KOPUK)
    +760 ms SAG_BAS  D/C/E/F  99  92  89  27  komut  840/   0  yon   +269  (ROTADAN KOPUK)
    +771 ms SAG      D/C/E/F  99  91  89   0  komut  840/   0  yon   +268  (ROTADAN KOPUK)
    +783 ms SAG      D/C/E/F  97  93  90   0  komut  840/   0  yon   +268  (ROTADAN KOPUK)
    +793 ms SAG      D/C/E/F  95  90  88  17  komut  840/   0  yon   +268  (ROTADAN KOPUK)
    +804 ms SAG      D/C/E/F  94  97  86  37  komut  840/ 201  yon   +268  (ROTADAN KOPUK)
    +814 ms SAG      D/C/E/F  94 100  87  62  komut  840/ 201  yon   +267  (ROTADAN KOPUK)
    +824 ms SAG      D/C/E/F  92 100  88  77  komut  840/ 201  yon   +267  (ROTADAN KOPUK)
    +834 ms SAG      D/C/E/F  94 100  86  75  komut  840/ 201  yon   +267  (ROTADAN KOPUK)
    +844 ms SAG      D/C/E/F  90 100  86  73  komut  840/ 201  yon   +267  (ROTADAN KOPUK)
    +854 ms SAG      D/C/E/F  88  98  84  73  komut  840/ 201  yon   +267  (ROTADAN KOPUK)
    +866 ms SAG      D/C/E/F  85  93  84  71  komut  840/ 201  yon   +267  (ROTADAN KOPUK)
    +876 ms SAG      D/C/E/F  82  92  86  71  komut  840/ 201  yon   +268  (ROTADAN KOPUK)
    +886 ms SAG      D/C/E/F  83  95  88  71  komut  840/ 201  yon   +268  (ROTADAN KOPUK)
    +896 ms SAG      D/C/E/F  88  93  84  63  komut  840/ 201  yon   +268  (ROTADAN KOPUK)
    +906 ms SAG      D/C/E/F  83  85  75  50  komut  840/ 201  yon   +269  (ROTADAN KOPUK)
    +918 ms SAG      D/C/E/F  75  72  62  37  komut  840/ 201  yon   +270  (ROTADAN KOPUK)
    +928 ms SAG      D/C/E/F  68  61  51  27  komut  840/ 201  yon   +270  (ROTADAN KOPUK)
    +938 ms SAG      D/C/E/F  63  52  40  13  komut  840/ 201  yon   +271  (ROTADAN KOPUK)
    +948 ms SAG      D/C/E/F  58  46  34   8  komut  840/ 201  yon   +272  (ROTADAN KOPUK)
    +961 ms SAG      D/C/E/F  53  40  28   4  komut  840/ 201  yon   +274  (ROTADAN KOPUK)
    +971 ms SAG      D/C/E/F  50  33  21   2  komut  840/ 201  yon   +275  (ROTADAN KOPUK)
    +981 ms SAG      D/C/E/F  50  30  18   0  komut  840/ 201  yon   +276  (ROTADAN KOPUK)
    +993 ms SAG      D/C/E/F  48  27  15   0  komut  840/ 201  yon   +278  (ROTADAN KOPUK)
   +1004 ms SAG      D/C/E/F  45  24  12   0  komut  840/ 201  yon   +279  (ROTADAN KOPUK)
   +1016 ms SAG      D/C/E/F  39  20   8   0  komut  840/ 201  yon   +281  (ROTADAN KOPUK)
   +1028 ms SAG      D/C/E/F  24  15   6   0  komut  840/ 201  yon   +283  (ROTADAN KOPUK)
   +1039 ms SAG      D/C/E/F  17  11   3   0  komut  840/ 201  yon   +284  (ROTADAN KOPUK)
   +1049 ms SAG      D/C/E/F  10   6   1   0  komut  840/ 201  yon   +286  (ROTADAN KOPUK)
   +1059 ms SAG      D/C/E/F   3   0   0   0  komut  840/ 201  yon   +288  (ROTADAN KOPUK)
   +1069 ms SAG      D/C/E/F   0   0   0   0  komut  840/ 201  yon   +289  (ROTADAN KOPUK)
   +1079 ms SAG      D/C/E/F   0   0   0   0  komut  840/ 201  yon   +291  (ROTADAN KOPUK)
   +1089 ms SAG      D/C/E/F   0   0   0   0  komut  840/ 201  yon   +293  (ROTADAN KOPUK)
   +1099 ms SAG      D/C/E/F   0   0   0   0  komut  840/ 201  yon   +295  (ROTADAN KOPUK)
   +1109 ms SAG      D/C/E/F   0   0   0   0  komut  840/ 201  yon   +298  (ROTADAN KOPUK)
   +1120 ms SAG      D/C/E/F   0   0   0   0  komut  840/ 201  yon   +300  (ROTADAN KOPUK)
   +1124 ms SAG_BIT  D/C/E/F   0   0   0   0  komut    0/   0  yon   +302  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  509 | 39.7 / 11.1 | 10.6 | 4 |  72% | 2
 8 R90C  ->  7 L90C  |  428 |  795 |  5.1 /  1.7 |  3.1 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  454 | 51.8 / 17.8 |  7.0 | 4 |  47% | 2
 2 R90S  ->  1 L90S  |  316 |  625 | 15.7 /  4.3 |  6.5 | 2 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  722 | 17.8 /  5.7 |  2.1 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  474 | 41.9 / 14.2 |  5.0 | 0 |  74% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.32 | SOL |  +80 |  343 | 10 L90C (-8) | kose | 13/88/88/90
  2.12 | SOL |  +27 |  174 | 10 L90C (+136) | kose | 26/100/98/93
  2.37 | SAG |  -20 |  106 | 10 L90C (+229) | ters_kipirti | 84/98/86/8
  2.90 | SAG |  -93 |  389 | 9 R90C (-79) | kose | 91/100/95/0
  3.67 | SAG |  -82 |  361 | 8 R90C (-60) | kose | 92/98/95/8
  4.26 | SAG |  -30 |  193 | 8 R90C (+132) | kose | 88/89/85/28
  5.21 | SOL |  +80 |  336 | 7 L90C (-52) | kose | 36/100/100/100
  5.89 | SOL |  +32 |  201 | 7 L90C (+136) | kose | 24/100/98/95
  6.16 | SAG |  -22 |  122 | 6 GAP (-53) | duzeltme | 86/97/92/10
  6.76 | SOL |  +79 |  327 | 5 L90C (-32) | kose | 1/100/100/95
  7.40 | SOL |  +62 |  294 | 4 L60S (-68) | kose | 26/100/100/97
  8.04 | SOL |  +30 |  197 | 4 L60S (+201) | kose | 29/96/91/89
  8.32 | SAG |  -21 |  110 | 3 R60S (-132) | kose | 90/98/95/5
  8.60 | SAG |  -49 |  265 | 3 R60S (-43) | kose | 76/85/78/17
  9.24 | SAG |  -48 |  241 | 2 R90S (-34) | kose | 88/93/90/24
  9.62 | SAG |  -42 |  290 | 2 R90S (+36) | kose | 98/99/94/4
 10.32 | SOL |  +69 |  282 | 1 L90S (-44) | kose | 0/0/48/94
 11.43 | SOL | +123 |  477 | 34 L90S (-59) | kose | 13/0/13/92
 12.28 | SOL |  +29 |  186 | 33 L45S (+52) | kose | 15/100/96/90
 12.53 | SAG |  -17 |   98 | 33 L45S (+119) | ters_kipirti | 81/90/89/7
 13.77 | SOL | +112 |  450 | 32 R90S (+4) | TERS | 2/100/99/90
 14.85 | SOL |  +16 |  138 | - | kopukken | 28/74/95/95
 15.14 | SAG |  -33 |  190 | 29 L45S (+108) | TERS | 88/96/94/36
 15.89 | SAG |  -54 |  246 | 29 L45S (-35) | TERS | 97/100/100/24
 16.49 | SAG | -100 |  415 | 1 L90S (+138) | TERS | 95/100/95/7
 17.02 | SOL |  +25 |  132 | 1 L90S (-59) | kose | 26/88/86/81
 17.63 | SOL |  +21 |  157 | 2 R90S (+146) | ters_kipirti | 36/93/88/87
 17.86 | SAG |  -21 |  109 | 2 R90S (+68) | kose | 82/94/90/3
 18.14 | SAG |  -77 |  374 | 2 R90S (+68) | kose | 80/86/52/32
 18.75 | SAG |  -33 |  224 | - | kopukken | 82/92/90/6
 19.67 | SOL |  +79 |  329 | 34 L90S (-56) | kose | 18/100/100/100
 20.34 | SOL |  +80 |  364 | 33 L45S (-52) | kose | 34/94/91/86
 20.92 | SOL |  +33 |  213 | 33 L45S (+200) | kose | 35/99/98/97
 21.87 | SAG |  +33 |  364 | - | kopukken | 99/92/89/27

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 34 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.32 | Sol | 13 | 88 | Yay | S viraj sonu |
| 2 | 2.12 | Sol | 26 | 100 | Yay | S viraj sonu |
| 3 | 2.37 | Sağ | 8 | 86 | Yay | S viraj sonu |
| 4 | 2.90 | Sağ | 0 | 95 | Yay | S viraj 2 |
| 5 | 3.67 | Sağ | 8 | 95 | Yay | S viraj 1 |
| 6 | 4.26 | Sağ | 28 | 85 | Yay | S viraj 1 |
| 7 | 5.21 | Sol | 36 | 100 | Yay | kesikli bölümün alt köşesi |
| 8 | 5.89 | Sol | 24 | 100 | Yay | kesikli bölümün alt köşesi |
| 9 | 6.16 | Sağ | 10 | 92 | Yay | kesikli bölüm |
| 10 | 6.76 | Sol | 1 | 100 | Yay | sağ üst yuvarlak köşe |
| 11 | 7.40 | Sol | 26 | 100 | Yay | çapraz sonu |
| 12 | 8.04 | Sol | 29 | 96 | Yay | çapraz sonu |
| 13 | 8.32 | Sağ | 5 | 95 | Yay | çapraz başlangıcı |
| 14 | 8.60 | Sağ | 17 | 78 | Yay | çapraz başlangıcı |
| 15 | 9.24 | Sağ | 24 | 90 | Yay | iç basamak |
| 16 | 9.62 | Sağ | 4 | 94 | Yay | iç basamak |
| 17 | 10.32 | Sol | 0 | 0 | Keskin | üst kenar sonu köşesi |
| 18 | 11.43 | Sol | 13 | 0 | Keskin | sol üst köşe (bitişten önce) |
| 19 | 12.28 | Sol | 15 | 100 | Yay | zikzak çıkışı |
| 20 | 12.53 | Sağ | 7 | 89 | Yay | zikzak çıkışı |
| 21 | 13.77 | Sol | 2 | 100 | Yay | zikzak 3. köşe |
| 22 | 14.85 | Sol | 28 | 74 | Yay | Konum belirsiz |
| 23 | 15.14 | Sağ | 36 | 94 | Yay | zikzak girişi |
| 24 | 15.89 | Sağ | 24 | 100 | Yay | zikzak girişi |
| 25 | 16.49 | Sağ | 7 | 95 | Yay | üst kenar sonu köşesi |
| 26 | 17.02 | Sol | 26 | 88 | Yay | üst kenar sonu köşesi |
| 27 | 17.63 | Sol | 36 | 93 | Yay | iç basamak |
| 28 | 17.86 | Sağ | 3 | 90 | Yay | iç basamak |
| 29 | 18.14 | Sağ | 32 | 52 | Yay | iç basamak |
| 30 | 18.75 | Sağ | 6 | 90 | Yay | Konum belirsiz |
| 31 | 19.67 | Sol | 18 | 100 | Yay | sol üst köşe (bitişten önce) |
| 32 | 20.34 | Sol | 34 | 94 | Yay | zikzak çıkışı |
| 33 | 20.92 | Sol | 35 | 99 | Yay | zikzak çıkışı |
| 34 | 21.87 | Sağ | 27 | 89 | Yay | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.24 | 1.24 | Sol | 73 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.30 | 1.32 | Sol | 13 | altı | S viraj sonu | 1.32 sn dönüş başladı (okuma 13), 80° / 343 ms |
| 1.34 | 1.35 | Sol | 17 | altı | S viraj sonu | Yeni dönüş yok |
| 1.50 | 1.52 | Sağ | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.57 | 1.59 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.86 | 1.86 | Sol | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.09 | 2.12 | Sol | 12 | altı | S viraj sonu | 2.12 sn dönüş başladı (okuma 26), 27° / 174 ms |
| 2.22 | 2.23 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.27 | 2.28 | Sol | 71 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.37 | 2.37 | Sağ | 8 | altı | S viraj sonu | 2.37 sn dönüş başladı (okuma 8), 20° / 106 ms |
| 2.42 | 2.43 | Sağ | 35 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.54 | 2.61 | Sol | 42 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.82 | 2.86 | Sağ | 65 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.89 | 2.89 | Sağ | 42 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.92 | 2.92 | Sağ | 63 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.04 | 3.04 | Sol | 70 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.20 | 3.23 | Sağ | 13 | altı | S viraj 1 | Yeni dönüş yok |
| 3.66 | 3.67 | Sağ | 8 | altı | S viraj 1 | 3.67 sn dönüş başladı (okuma 8), 82° / 361 ms |
| 3.69 | 3.69 | Sağ | 29 | altı | S viraj 1 | Yeni dönüş yok |
| 3.92 | 3.93 | Sağ | 33 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.96 | 3.96 | Sağ | 40 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.26 | 4.26 | Sağ | 28 | altı | S viraj 1 | 4.26 sn dönüş başladı (okuma 28), 30° / 193 ms |
| 4.32 | 4.35 | Sağ | 12 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.39 | 4.40 | Sağ | 11 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.16 | 5.17 | Sol | 67 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.21 | 5.21 | Sol | 36 | üstü veya eşit | kesikli bölümün alt köşesi | 5.21 sn dönüş başladı (okuma 36), 80° / 336 ms |
| 5.23 | 5.23 | Sol | 22 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.45 | 5.45 | Sol | 17 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.47 | 5.49 | Sol | 19 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.86 | 5.90 | Sol | 24 | altı | kesikli bölümün alt köşesi | 5.89 sn dönüş başladı (okuma 24), 32° / 201 ms |
| 6.00 | 6.00 | Sol | 72 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.02 | 6.04 | Sol | 10 | altı | kesikli bölüm | Yeni dönüş yok |
| 6.16 | 6.16 | Sağ | 10 | altı | kesikli bölüm | 6.16 sn dönüş başladı (okuma 10), 22° / 122 ms |
| 6.22 | 6.24 | Sağ | 35 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.69 | 6.72 | Sol | 58 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.75 | 6.75 | Sol | 66 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 7.00 | 7.01 | Sol | 14 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.39 | 7.40 | Sol | 26 | altı | çapraz sonu | 7.40 sn dönüş başladı (okuma 26), 62° / 294 ms, keskin köşe |
| 7.43 | 7.44 | Sol | 12 | altı | çapraz sonu | Yeni dönüş yok |
| 7.62 | 7.62 | Sol | 71 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.65 | 7.65 | Sol | 51 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.97 | 8.06 | Sol | 15 | altı | çapraz sonu | 8.04 sn dönüş başladı (okuma 29), 30° / 197 ms, keskin köşe |
| 8.11 | 8.15 | Sol | 16 | altı | çapraz sonu sonrası | Yeni dönüş yok |
| 8.18 | 8.18 | Sol | 16 | altı | çapraz sonu ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.31 | 8.31 | Sağ | 39 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 8.36 | 8.37 | Sağ | 16 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.59 | 8.60 | Sağ | 17 | altı | çapraz başlangıcı | 8.60 sn dönüş başladı (okuma 17), 49° / 265 ms, keskin köşe |
| 8.63 | 8.65 | Sağ | 12 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.78 | 8.78 | Sağ | 20 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.81 | 8.81 | Sağ | 47 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.21 | 9.25 | Sağ | 9 | altı | iç basamak | 9.24 sn dönüş başladı (okuma 24), 48° / 241 ms, keskin köşe |
| 9.29 | 9.34 | Sağ | 13 | altı | iç basamak | Yeni dönüş yok |
| 9.45 | 9.46 | Sağ | 28 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.62 | 9.62 | Sağ | 45 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.64 | 9.65 | Sağ | 22 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.83 | 9.83 | Sağ | 40 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.85 | 9.85 | Sağ | 44 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 10.26 | 10.30 | Sağ | 41 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.31 | 10.31 | Sol | 46 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.34 | 10.34 | Sol | 52 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.55 | 10.55 | Sol | 11 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.43 | 11.43 | Sol | 13 | altı | sol üst köşe (bitişten önce) | 11.43 sn dönüş başladı (okuma 13), 123° / 477 ms, keskin köşe |
| 11.45 | 11.45 | Sol | 71 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.68 | 11.70 | Sol | 60 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 11.82 | 11.84 | Sol | 16 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.25 | 12.28 | Sol | 15 | altı | zikzak çıkışı | 12.28 sn dönüş başladı (okuma 15), 29° / 186 ms, keskin köşe |
| 12.32 | 12.38 | Sol | 18 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.41 | 12.41 | Sol | 48 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 12.50 | 12.53 | Sağ | 24 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 12.57 | 12.60 | Sağ | 23 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 12.68 | 12.73 | Sağ | 61 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 13.77 | 13.77 | Sol | 46 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.79 | 13.79 | Sol | 32 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.89 | 13.89 | Sağ | 14 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.14 | 14.15 | Sol | 11 | altı | Konum belirsiz | Yeni dönüş yok |
| 14.17 | 14.17 | Sol | 33 | altı | Konum belirsiz | Yeni dönüş yok |
| 14.27 | 14.27 | Sağ | 48 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.85 | 14.85 | Sol | 28 | altı | Konum belirsiz | 14.85 sn dönüş başladı (okuma 28), 16° / 138 ms |
| 14.88 | 14.88 | Sol | 54 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.03 | 15.03 | Sağ | 12 | altı | sol kenar köşesi | Yeni dönüş yok |
| 15.06 | 15.06 | Sağ | 65 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 15.12 | 15.16 | Sağ | 14 | altı | zikzak girişi | 15.14 sn dönüş başladı (okuma 36), 33° / 190 ms, keskin köşe |
| 15.24 | 15.27 | Sağ | 20 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.88 | 15.89 | Sağ | 24 | altı | zikzak girişi | 15.89 sn dönüş başladı (okuma 24), 54° / 246 ms, keskin köşe |
| 15.91 | 15.92 | Sağ | 9 | altı | zikzak girişi | Yeni dönüş yok |
| 16.07 | 16.07 | Sağ | 22 | altı | zikzak girişi | Yeni dönüş yok |
| 16.31 | 16.31 | Sol | 73 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 16.36 | 16.39 | Sağ | 52 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 16.48 | 16.48 | Sağ | 52 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 16.51 | 16.51 | Sağ | 33 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 16.94 | 16.94 | Sol | 68 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 16.96 | 16.97 | Sol | 9 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.02 | 17.02 | Sol | 26 | altı | üst kenar sonu köşesi | 17.02 sn dönüş başladı (okuma 26), 25° / 132 ms, keskin köşe |
| 17.06 | 17.07 | Sol | 32 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.62 | 17.72 | Sol | 26 | altı | iç basamak | 17.63 sn dönüş başladı (okuma 36), 21° / 157 ms, keskin köşe |
| 17.81 | 17.82 | Sağ | 67 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 17.85 | 17.85 | Sağ | 50 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 17.93 | 17.94 | Sağ | 24 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 18.13 | 18.14 | Sağ | 32 | altı | iç basamak | 18.14 sn dönüş başladı (okuma 32), 77° / 374 ms, keskin köşe |
| 18.17 | 18.18 | Sağ | 16 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 18.40 | 18.41 | Sağ | 20 | altı | Konum belirsiz | Yeni dönüş yok |
| 18.44 | 18.45 | Sağ | 24 | altı | Konum belirsiz | Yeni dönüş yok |
| 18.75 | 18.75 | Sağ | 51 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 18.78 | 18.80 | Sağ | 33 | altı | Konum belirsiz | Yeni dönüş yok |
| 18.87 | 18.88 | Sağ | 26 | altı | Konum belirsiz | Yeni dönüş yok |
| 18.90 | 18.90 | Sağ | 22 | altı | Konum belirsiz | Yeni dönüş yok |
| 19.67 | 19.67 | Sol | 18 | altı | sol üst köşe (bitişten önce) | 19.67 sn dönüş başladı (okuma 18), 79° / 329 ms, keskin köşe |
| 19.69 | 19.69 | Sol | 30 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 19.91 | 19.91 | Sol | 15 | altı | zikzak çıkışı | Yeni dönüş yok |
| 19.93 | 19.95 | Sol | 19 | altı | zikzak çıkışı | Yeni dönüş yok |
| 20.34 | 20.34 | Sol | 34 | altı | zikzak çıkışı | 20.34 sn dönüş başladı (okuma 34), 80° / 364 ms, keskin köşe |
| 20.37 | 20.37 | Sol | 37 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 20.50 | 20.50 | Sağ | 63 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 20.61 | 20.61 | Sol | 36 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 20.64 | 20.64 | Sol | 37 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 20.92 | 20.92 | Sol | 35 | üstü veya eşit | zikzak çıkışı | 20.92 sn dönüş başladı (okuma 35), 33° / 213 ms, keskin köşe |
| 20.95 | 20.96 | Sol | 18 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 21.04 | 21.05 | Sol | 25 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 21.18 | 21.18 | Sağ | 61 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 21.27 | 21.29 | Sağ | 50 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 21.32 | 21.32 | Sağ | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 21.84 | 21.85 | Sağ | 68 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 21.87 | 21.87 | Sağ | 27 | altı | Konum belirsiz | 21.87 sn dönüş başladı (okuma 27), 33° / 364 ms |
| 21.91 | 21.93 | Sağ | 17 | altı | Konum belirsiz | Yeni dönüş yok |
| 21.96 | 22.06 | Sağ | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 22.04 | 22.16 | Sol | 10 | altı | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 3.0, 8 R90C 3.8, 7 L90C 5.3, 6 GAP 6.3, 5 L90C 6.8, 4 L60S 7.6, 3 R60S 8.7, 2 R90S 9.4, 1 L90S 10.4, 34 L90S 11.5, 33 L45S 11.8, 32 R90S 13.1, 31 L90S 15.0, 30 R90S 15.0, 29 L45S 15.0

Gorseller:
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v33-080-t1-ccw-kosu1_kart.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v33-080-t1-ccw-kosu1_donusler.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v33-080-t1-ccw-kosu1_genel.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v33-080-t1-ccw-kosu1_yon.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v33-080-t1-ccw-kosu1_olay1.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v33-080-t1-ccw-kosu1_olay2.png
