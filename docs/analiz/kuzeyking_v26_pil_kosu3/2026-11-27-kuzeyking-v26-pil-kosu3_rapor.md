# Kosu analizi: 2026-11-27-kuzeyking-v26-pil-kosu3

Kaynak: YOGUN bellek kaydi (605 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 6.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 91, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 1.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3200 / 14096 mm ilerledi).
Son durum: DUR. Donus 6 (kose 5, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 1), donuslerde toplam 1.8 sn. Ani teker komut degisimi 28 (4.2/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (4.74 - 6.74 sn)
Yer: rota 2560 mm: onceki eleman 8 R90C (556 mm geride), sonraki 6 GAP (188 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -98 derece farkli
- 300 mm robot yolunda rota 688 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SAG dondu (-99 derece, 431 ms); burada beklenen eleman 5 L90C (+87 derece)
- donusu tetikleyen okuma D/C/E/F = 95/85/85/12
- olaydan once cizgi: -59 ms robotun SAGINDA 1 mm, -47 ms robotun SOLUNDA 16 mm, -36 ms robotun SOLUNDA 9 mm, -23 ms robotun SOLUNDA 12 mm, -12 ms robotun SAGINDA 7 mm
- olaydan onceki 4 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -114 ms T        D/C/E/F  95  23  81  84  komut 1000/   0  yon    -22 rota    -25 hata   +3  rota  2553 mm
    -104 ms T        D/C/E/F  92  52  81  89  komut 1000/   0  yon    -20 rota    -23 hata   +2  rota  2556 mm
     -92 ms T        D/C/E/F  94  71  84  90  komut  862/ 857  yon    -20 rota    -21 hata   +2  rota  2560 mm
     -82 ms T        D/C/E/F  95  78  82  87  komut  906/ 913  yon    -20 rota    -21 hata   +2  rota  2560 mm
     -70 ms T        D/C/E/F  89  71  85  95  komut  851/1000  yon    -20 rota    -21 hata   +2  rota  2560 mm
     -59 ms T        D/C/E/F  90  58  84  82  komut  809/1000  yon    -20 rota    -21 hata   +1  rota  2560 mm
     -47 ms T        D/C/E/F  88  45  88  91  komut  688/1000  yon    -20 rota    -21 hata   +1  rota  2560 mm
     -36 ms T        D/C/E/F  98  26  87  86  komut  622/1000  yon    -21 rota    -21 hata   +0  rota  2560 mm
     -23 ms T        D/C/E/F  92  15  88  88  komut  629/1000  yon    -21 rota    -21 hata   +0  rota  2560 mm
     -12 ms T        D/C/E/F  95  72  90  82  komut  994/ 965  yon    -21 rota    -21 hata   +0  rota  2560 mm
      +0 ms T        D/C/E/F 100  91  91  87  komut 1000/ 842  yon    -20 rota    -21 hata   +1  rota  2560 mm
     +12 ms T        D/C/E/F  97  93  93  87  komut 1000/ 882  yon    -20 rota    -21 hata   +1  rota  2560 mm
     +23 ms T        D/C/E/F  97  97  96  83  komut 1000/ 929  yon    -19 rota    -21 hata   +2  rota  2560 mm
     +34 ms T        D/C/E/F  99  96  95  88  komut 1000/ 951  yon    -19 rota    -21 hata   +2  rota  2561 mm
     +46 ms T        D/C/E/F  95  94  95  85  komut  985/ 974  yon    -19 rota    -17 hata   -2  rota  2568 mm
     +58 ms T        D/C/E/F  96  93  97  88  komut  979/ 980  yon    -19 rota    -17 hata   -2  rota  2568 mm
     +69 ms T        D/C/E/F  97  87  96  86  komut  934/1000  yon    -19 rota    -17 hata   -2  rota  2568 mm
     +82 ms T        D/C/E/F  98  78  97  89  komut  876/1000  yon    -19 rota    -17 hata   -2  rota  2568 mm
     +94 ms T        D/C/E/F  96  87  96  88  komut  949/1000  yon    -19 rota    -17 hata   -2  rota  2568 mm
    +104 ms T        D/C/E/F  94  92  96  90  komut 1000/ 954  yon    -19 rota    -17 hata   -2  rota  2568 mm
    +114 ms T        D/C/E/F  93  93  94  86  komut  981/ 978  yon    -19 rota    -17 hata   -2  rota  2568 mm
    +125 ms T        D/C/E/F  85  91  96  89  komut  980/ 979  yon    -19 rota    -17 hata   -2  rota  2568 mm
    +138 ms T        D/C/E/F  65  92  94  89  komut  935/1000  yon    -19 rota    -17 hata   -2  rota  2568 mm
    +149 ms T        D/C/E/F  47  90  94  88  komut  897/1000  yon    -19 rota    -17 hata   -2  rota  2568 mm
    +154 ms SOL_BAS  D/C/E/F  30  90  93  88  komut -1000/1000  yon    -19 rota    -17 hata   -2  rota  2568 mm
    +164 ms SOL      D/C/E/F  13  88  91  87  komut -1000/1000  yon    -19 rota    -17 hata   -2  rota  2568 mm
    +174 ms SOL      D/C/E/F   3  86  90  85  komut -1000/1000  yon    -19 rota    -17 hata   -1  rota  2568 mm
    +186 ms SOL      D/C/E/F   7  83  89  86  komut -1000/1000  yon    -18 rota    -17 hata   -1  rota  2568 mm
    +196 ms SOL      D/C/E/F  57  83  88  89  komut    0/1000  yon    -18 rota    -15 hata   -3  rota  2573 mm
    +207 ms SOL      D/C/E/F  98  84  88  88  komut    0/1000  yon    -17 rota    -13 hata   -4  rota  2577 mm
    +218 ms SOL      D/C/E/F  95  83  88  90  komut    0/1000  yon    -16 rota    -12 hata   -5  rota  2581 mm
    +228 ms SOL      D/C/E/F 100  86  89  91  komut    0/1000  yon    -15 rota    -10 hata   -5  rota  2585 mm
    +238 ms SOL      D/C/E/F  99  86  87  86  komut    0/1000  yon    -13 rota     -9 hata   -5  rota  2589 mm
    +249 ms SOL      D/C/E/F 100  84  87  89  komut    0/1000  yon    -12 rota     -7 hata   -4  rota  2596 mm
    +259 ms SOL      D/C/E/F  95  83  83  89  komut    0/1000  yon    -10 rota     -6 hata   -4  rota  2600 mm
    +269 ms SOL      D/C/E/F 100  83  83  83  komut    0/1000  yon     -8 rota     -5 hata   -3  rota  2605 mm
    +279 ms SOL      D/C/E/F 100  88  86  87  komut    0/1000  yon     -6 rota     -4 hata   -2  rota  2644 mm
    +289 ms SOL      D/C/E/F  98  87  83  89  komut    0/1000  yon     -3 rota     -2 hata   -1  rota  2788 mm
    +299 ms SOL      D/C/E/F 100  86  85  84  komut    0/1000  yon     -1 rota     -1 hata   -0  rota  2970 mm
    +309 ms SOL      D/C/E/F 100  90  85  87  komut    0/1000  yon     +2 rota     +2 hata   -0  rota  3081 mm
    +319 ms SOL      D/C/E/F  98  85  81  84  komut    0/1000  yon     +4 rota     +4 hata   +0  rota  3194 mm
    +329 ms SOL      D/C/E/F 100  84  82  85  komut    0/1000  yon     +7 rota     +6 hata   +1  rota  3202 mm
    +340 ms SOL      D/C/E/F 100  81  84  88  komut    0/1000  yon    +10 rota     +8 hata   +1  rota  3208 mm
    +350 ms SOL      D/C/E/F 100  83  81  84  komut    0/1000  yon    +12 rota    +12 hata   +0  rota  3216 mm
    +361 ms SOL      D/C/E/F 100  90  81  88  komut    0/1000  yon    +15 rota    +16 hata   -1  rota  3225 mm
    +365 ms SOL      D/C/E/F 100  90  51  88  komut    0/1000  yon    +16 rota    +17 hata   -0  rota  3226 mm
    +375 ms SOL_BIT  D/C/E/F 100  89   2  88  komut 1000/   0  yon    +19 rota    +19 hata   +1  rota  3230 mm
    +387 ms T        D/C/E/F 100  90   4  87  komut 1000/ 260  yon    +22 rota    +21 hata   +1  rota  3234 mm
    +399 ms T        D/C/E/F 100  89  56  83  komut 1000/ 390  yon    +26 rota    +24 hata   +2  rota  3239 mm
    +410 ms T        D/C/E/F 100  91  84  62  komut 1000/ 701  yon    +28 rota    +27 hata   +2  rota  3243 mm
    +422 ms T        D/C/E/F  94  91  86   8  komut 1000/ 666  yon    +30 rota    +29 hata   +1  rota  3248 mm
    +434 ms T        D/C/E/F  95  94  89   0  komut 1000/ 760  yon    +31 rota    +29 hata   +1  rota  3248 mm
    +446 ms T        D/C/E/F  93  94  90  41  komut 1000/ 885  yon    +31 rota    +29 hata   +1  rota  3248 mm
    +458 ms T        D/C/E/F  95  93  91  58  komut 1000/ 930  yon    +31 rota    +29 hata   +1  rota  3248 mm
    +469 ms T        D/C/E/F  93  95  93  77  komut  950/1000  yon    +30 rota    +29 hata   +1  rota  3248 mm
    +483 ms T        D/C/E/F  96  96  91  80  komut  916/1000  yon    +30 rota    +29 hata   +1  rota  3248 mm
    +507 ms T        D/C/E/F  94  95  95  85  komut  904/1000  yon    +29 rota    +29 hata   +0  rota  3248 mm
    +520 ms T        D/C/E/F  95  95  94  87  komut  987/ 972  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +532 ms T        D/C/E/F  96  95  93  91  komut  990/ 969  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +543 ms T        D/C/E/F  96  94  93  86  komut  994/ 965  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +554 ms T        D/C/E/F  95  95  97  90  komut  994/ 965  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +566 ms T        D/C/E/F  97  95  96  86  komut  981/ 978  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +578 ms T        D/C/E/F  95  95  97  91  komut  976/ 983  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +591 ms T        D/C/E/F  97  96  96  90  komut  972/ 987  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +602 ms T        D/C/E/F  97  95  96  88  komut  972/ 987  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +613 ms T        D/C/E/F  98  93  98  91  komut  978/ 981  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +626 ms T        D/C/E/F  98  94  96  88  komut  982/ 977  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +638 ms T        D/C/E/F 100  94  97  90  komut  980/ 979  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +649 ms T        D/C/E/F  99  93  96  90  komut  982/ 977  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +660 ms T        D/C/E/F 100  92  94  91  komut  991/ 968  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +673 ms T        D/C/E/F  99  89  93  89  komut  984/ 975  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +684 ms T        D/C/E/F 100  91  93  89  komut  980/ 979  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +696 ms T        D/C/E/F 100  90  91  90  komut  984/ 975  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +708 ms T        D/C/E/F 100  90  90  90  komut  982/ 977  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +721 ms T        D/C/E/F 100  87  89  91  komut  974/ 985  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +733 ms T        D/C/E/F 100  88  86  91  komut  976/ 983  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +744 ms T        D/C/E/F 100  86  88  90  komut  979/ 980  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +756 ms T        D/C/E/F 100  87  85  90  komut  983/ 976  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +766 ms T        D/C/E/F  98  88  84  89  komut  984/ 975  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +778 ms T        D/C/E/F 100  87  83  88  komut  988/ 971  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +790 ms T        D/C/E/F  98  84  84  90  komut  990/ 969  yon    +29 rota    +29 hata   +0  rota  3248 mm
    +800 ms T        D/C/E/F  96  84  83  91  komut  990/ 969  yon    +29 rota    +29 hata   +0  rota  3248 mm
    +810 ms T        D/C/E/F  96  85  83  91  komut  989/ 970  yon    +29 rota    +29 hata   +0  rota  3248 mm
    +822 ms T        D/C/E/F  97  85  82  91  komut  986/ 973  yon    +30 rota    +29 hata   +0  rota  3248 mm
    +834 ms T        D/C/E/F  96  83  83  88  komut  976/ 983  yon    +30 rota    +29 hata   +0  rota  3248 mm
    +846 ms T        D/C/E/F  95  83  84  91  komut  981/ 978  yon    +30 rota    +29 hata   +0  rota  3248 mm
    +858 ms T        D/C/E/F  94  84  85  89  komut  978/ 981  yon    +30 rota    +29 hata   +0  rota  3248 mm
    +868 ms SAG_BAS  D/C/E/F  95  85  85  12  komut 1000/-1000  yon    +29 rota    +29 hata   +0  rota  3248 mm
    +879 ms SAG      D/C/E/F  94  85  85   1  komut 1000/-1000  yon    +29 rota    +29 hata   +0  rota  3248 mm
    +889 ms SAG      D/C/E/F  93  85  82  39  komut 1000/-1000  yon    +29 rota    +29 hata   +0  rota  3248 mm
    +899 ms SAG      D/C/E/F  94  87  79  85  komut 1000/-1000  yon    +29 rota    +29 hata   -0  rota  3248 mm
    +909 ms SAG      D/C/E/F  93  86  44  89  komut 1000/-1000  yon    +29 rota    +29 hata   -1  rota  3248 mm
    +920 ms SAG      D/C/E/F  96  78   3  91  komut 1000/   0  yon    +28 rota    +29 hata   -1  rota  3248 mm
    +930 ms SAG      D/C/E/F  97  24  50  95  komut 1000/   0  yon    +27 rota    +29 hata   -2  rota  3248 mm
    +940 ms SAG      D/C/E/F  92   1  89  93  komut 1000/   0  yon    +26 rota    +29 hata   -3  rota  3248 mm
    +950 ms SAG      D/C/E/F   1  28  93  97  komut 1000/   0  yon    +25 rota    +29 hata   -5  rota  3248 mm
    +961 ms SAG      D/C/E/F  22  84  96  95  komut 1000/   0  yon    +23 rota    +29 hata   -6  rota  3248 mm
    +971 ms SAG      D/C/E/F  83  96  97  95  komut 1000/   0  yon    +21 rota    +29 hata   -8  rota  3248 mm
    +981 ms SAG      D/C/E/F  96  96  94  91  komut 1000/   0  yon    +19 rota    +30 hata  -11  rota  3248 mm
    +992 ms SAG      D/C/E/F  95  97  99  98  komut 1000/   0  yon    +17 rota    +29 hata  -12  rota  3248 mm
   +1003 ms SAG      D/C/E/F 100  99  97  92  komut 1000/   0  yon    +14 rota    +29 hata  -15  rota  3248 mm
   +1013 ms SAG      D/C/E/F  96  98  97  96  komut 1000/   0  yon    +12 rota    +29 hata  -17  rota  3248 mm
   +1023 ms SAG      D/C/E/F  96  99 100  93  komut 1000/   0  yon    +10 rota    +29 hata  -19  rota  3248 mm
   +1035 ms SAG      D/C/E/F 100 100  98  92  komut 1000/   0  yon     +7 rota    +29 hata  -22  rota  3248 mm
   +1046 ms SAG      D/C/E/F 100  99  97  98  komut 1000/   0  yon     +4 rota    +34 hata  -29  rota  3254 mm
   +1057 ms SAG      D/C/E/F  97  98  96  85  komut 1000/   0  yon     +1 rota    +33 hata  -32  rota  3256 mm
   +1067 ms SAG      D/C/E/F  96  98 100 100  komut 1000/   0  yon     -1 rota    +30 hata  -32  rota  3256 mm
   +1078 ms SAG      D/C/E/F  99  98  97  92  komut 1000/   0  yon     -4  (ROTADAN KOPUK)
   +1089 ms SAG      D/C/E/F  95  96  99  93  komut 1000/   0  yon     -8  (ROTADAN KOPUK)
   +1100 ms SAG      D/C/E/F 100  98  98  90  komut 1000/   0  yon    -11  (ROTADAN KOPUK)
   +1111 ms SAG      D/C/E/F  97  95  96  93  komut 1000/   0  yon    -14  (ROTADAN KOPUK)
   +1121 ms SAG      D/C/E/F  98  94  95  93  komut 1000/   0  yon    -17  (ROTADAN KOPUK)
   +1132 ms SAG      D/C/E/F  96  92  95  93  komut 1000/   0  yon    -20  (ROTADAN KOPUK)
   +1143 ms SAG      D/C/E/F  99  90  95  94  komut 1000/   0  yon    -23  (ROTADAN KOPUK)
   +1153 ms SAG      D/C/E/F  98  88  92  92  komut 1000/   0  yon    -26  (ROTADAN KOPUK)
   +1163 ms SAG      D/C/E/F  98  87  93  92  komut 1000/   0  yon    -29  (ROTADAN KOPUK)
   +1173 ms SAG      D/C/E/F  98  86  92  91  komut 1000/   0  yon    -32  (ROTADAN KOPUK)
   +1183 ms SAG      D/C/E/F  98  85  91  93  komut 1000/   0  yon    -35  (ROTADAN KOPUK)
   +1193 ms SAG      D/C/E/F  98  82  89  93  komut 1000/   0  yon    -38  (ROTADAN KOPUK)
   +1203 ms SAG      D/C/E/F  98  82  90  92  komut 1000/   0  yon    -41  (ROTADAN KOPUK)
   +1213 ms SAG      D/C/E/F  98  82  89  90  komut 1000/   0  yon    -44  (ROTADAN KOPUK)
   +1223 ms SAG      D/C/E/F  99  83  90  92  komut 1000/   0  yon    -47  (ROTADAN KOPUK)
   +1233 ms SAG      D/C/E/F  98  83  86  90  komut 1000/   0  yon    -50  (ROTADAN KOPUK)
   +1243 ms SAG      D/C/E/F  97  82  88  91  komut 1000/   0  yon    -53  (ROTADAN KOPUK)
   +1255 ms SAG      D/C/E/F  97  81  87  91  komut 1000/   0  yon    -57  (ROTADAN KOPUK)
   +1265 ms SAG      D/C/E/F  95  83  86  93  komut 1000/   0  yon    -60  (ROTADAN KOPUK)
   +1276 ms SAG      D/C/E/F  97  83  85  94  komut 1000/   0  yon    -63  (ROTADAN KOPUK)
   +1287 ms SAG      D/C/E/F  94  81  86  93  komut 1000/   0  yon    -66  (ROTADAN KOPUK)
   +1299 ms SAG_BIT  D/C/E/F  95  81  84  94  komut  520/ 520  yon    -70  (ROTADAN KOPUK)
   +1309 ms T        D/C/E/F  94  82  85  94  komut  520/ 520  yon    -73  (ROTADAN KOPUK)
   +1322 ms T        D/C/E/F  95  83  85  93  komut  520/ 520  yon    -77  (ROTADAN KOPUK)
   +1334 ms T        D/C/E/F  94  85  86  95  komut  520/ 520  yon    -80  (ROTADAN KOPUK)
   +1344 ms T        D/C/E/F  94  86  86  95  komut  520/ 520  yon    -83  (ROTADAN KOPUK)
   +1354 ms T        D/C/E/F  96  88  87  95  komut  520/ 520  yon    -85  (ROTADAN KOPUK)
   +1365 ms T        D/C/E/F  97  90  87  96  komut  520/ 520  yon    -87  (ROTADAN KOPUK)
   +1375 ms T        D/C/E/F  99  91  87  96  komut  520/ 520  yon    -88  (ROTADAN KOPUK)
   +1385 ms T        D/C/E/F  98  92  88  96  komut  520/ 520  yon    -88  (ROTADAN KOPUK)
   +1403 ms T        D/C/E/F 100  93  90  95  komut  520/ 520  yon    -88  (ROTADAN KOPUK)
   +1414 ms T        D/C/E/F 100  96  93  93  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1425 ms T        D/C/E/F  97  98  93  96  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1435 ms T        D/C/E/F  99  99  93  95  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1445 ms T        D/C/E/F  99  99  95  95  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1455 ms T        D/C/E/F 100 100  94  94  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1465 ms T        D/C/E/F  99  98  96  94  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1475 ms T        D/C/E/F  98 100  97  94  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1485 ms T        D/C/E/F 100  99  99  93  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1497 ms T        D/C/E/F  99  99  98  94  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1509 ms T        D/C/E/F 100  97 100  94  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1519 ms T        D/C/E/F  98  96  99  94  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1529 ms T        D/C/E/F  99  96  99  93  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1540 ms T        D/C/E/F  98  96  98  95  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1553 ms T        D/C/E/F  98  95  98  92  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1563 ms T        D/C/E/F  94  96  98  92  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1575 ms T        D/C/E/F  96  94  99  91  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1585 ms T        D/C/E/F  94  93  99  90  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1595 ms T        D/C/E/F  95  92  96  92  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1605 ms T        D/C/E/F  92  91  97  92  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1616 ms T        D/C/E/F  94  90  97  92  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1626 ms T        D/C/E/F  96  88  96  91  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1636 ms T        D/C/E/F  99  86  95  91  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1649 ms T        D/C/E/F  97  87  91  91  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1661 ms T        D/C/E/F  98  87  92  91  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1671 ms T        D/C/E/F  99  84  92  92  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1682 ms T        D/C/E/F  97  86  92  91  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1692 ms T        D/C/E/F  98  85  89  91  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1702 ms T        D/C/E/F  95  86  87  90  komut  520/ 520  yon    -89  (ROTADAN KOPUK)
   +1715 ms T        D/C/E/F  97  85  88  91  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1725 ms T        D/C/E/F  93  85  85  86  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1735 ms T        D/C/E/F  96  84  81  87  komut  520/ 520  yon    -90  (ROTADAN KOPUK)
   +1745 ms T        D/C/E/F  95  82  81  87  komut  520/ 520  yon    -91  (ROTADAN KOPUK)
   +1758 ms T        D/C/E/F  98  82  81  92  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1768 ms T        D/C/E/F 100  85  81  95  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1778 ms T        D/C/E/F 100  91  94 100  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1788 ms T        D/C/E/F 100  95  93 100  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1798 ms T        D/C/E/F 100  95  94 100  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1808 ms T        D/C/E/F 100  92  92 100  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1818 ms T        D/C/E/F 100  90  91 100  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1828 ms T        D/C/E/F 100  88  89 100  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1841 ms T        D/C/E/F  99  87  90 100  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1851 ms T        D/C/E/F  89  85  96 100  komut  520/ 520  yon    -92  (ROTADAN KOPUK)
   +1864 ms T        D/C/E/F  83  86 100 100  komut  520/ 520  yon    -94  (ROTADAN KOPUK)
   +1876 ms T        D/C/E/F  65  76 100 100  komut  520/ 520  yon    -96  (ROTADAN KOPUK)
   +1886 ms T        D/C/E/F  51  62  95 100  komut  520/ 520  yon    -97  (ROTADAN KOPUK)
   +1896 ms T        D/C/E/F  35  45  76 100  komut  520/ 520  yon    -99  (ROTADAN KOPUK)
   +1906 ms T        D/C/E/F  24  30  53  90  komut  520/ 520  yon   -101  (ROTADAN KOPUK)
   +1917 ms T        D/C/E/F  13  19  34  54  komut  405/1000  yon   -103  (ROTADAN KOPUK)
   +1921 ms K        D/C/E/F  13  19  22  30  komut  960/ 960  yon   -104  (ROTADAN KOPUK)
   +1932 ms K        D/C/E/F   0  11  13  16  komut  960/ 960  yon   -107  (ROTADAN KOPUK)
   +1943 ms K        D/C/E/F   0   7   8   9  komut  960/ 960  yon   -109  (ROTADAN KOPUK)
   +1955 ms K        D/C/E/F   0   0   4   3  komut  960/ 960  yon   -113  (ROTADAN KOPUK)
   +1966 ms T        D/C/E/F   0   0   1   0  komut  471/1000  yon   -116  (ROTADAN KOPUK)
   +1977 ms T        D/C/E/F   0   0   0   0  komut  544/1000  yon   -120  (ROTADAN KOPUK)
   +1988 ms T        D/C/E/F   0   0   0   0  komut  588/1000  yon   -123  (ROTADAN KOPUK)
   +1998 ms T        D/C/E/F   0   0   0   0  komut  606/1000  yon   -125  (ROTADAN KOPUK)
   +2008 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   -128  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  764 |  1.9 /  0.4 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  757 |  2.6 /  1.0 |  3.3 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.30 | SOL |  +73 |  316 | 10 L90C (-21) | kose | 21/56/88/79
  2.50 | SAG |  -71 |  303 | 9 R90C (-11) | kose | 91/85/37/32
  3.17 | SAG |  -71 |  302 | 8 R90C (-5) | kose | 95/87/40/32
  4.32 | SOL |  +62 |  272 | 7 L90C (-17) | kose | 26/69/96/90
  4.89 | SOL |  +38 |  221 | 7 L90C (+136) | kose | 30/90/93/88
  5.60 | SAG |  -99 |  431 | 5 L90C (+64) | TERS | 95/85/85/12

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.30 | Sol | 21 | 56 | Yay | S viraj sonu |
| 2 | 2.50 | Sağ | 32 | 37 | Keskin | S viraj 2 |
| 3 | 3.17 | Sağ | 32 | 40 | Keskin | S viraj 1 |
| 4 | 4.32 | Sol | 26 | 69 | Yay | kesikli bölümün alt köşesi |
| 5 | 4.89 | Sol | 30 | 90 | Yay | kesikli bölümün alt köşesi |
| 6 | 5.60 | Sağ | 12 | 85 | Yay | sağ üst yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.13 | Sol | 46 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.07 | 0.14 | Sağ | 43 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.22 | 1.26 | Sol | 58 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.26 | 1.26 | Sağ | 48 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.29 | 1.30 | Sol | 21 | altı | S viraj sonu | 1.30 sn dönüş başladı (okuma 21), 73° / 316 ms |
| 1.31 | 1.31 | Sağ | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.32 | 1.33 | Sol | 25 | altı | S viraj sonu | Yeni dönüş yok |
| 1.54 | 1.54 | Sol | 24 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.56 | 1.57 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.76 | 1.89 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.43 | 2.45 | Sağ | 63 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.50 | 2.50 | Sağ | 32 | altı | S viraj 2 | 2.50 sn dönüş başladı (okuma 32), 71° / 303 ms |
| 2.52 | 2.52 | Sağ | 51 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.56 | 2.56 | Sol | 65 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.72 | 2.72 | Sağ | 40 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.75 | 2.76 | Sağ | 14 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.10 | 3.12 | Sağ | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.16 | 3.17 | Sağ | 32 | altı | S viraj 1 | 3.17 sn dönüş başladı (okuma 32), 71° / 302 ms |
| 3.20 | 3.21 | Sağ | 30 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.41 | 3.42 | Sağ | 11 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.32 | 4.32 | Sol | 26 | altı | kesikli bölümün alt köşesi | 4.32 sn dönüş başladı (okuma 26), 62° / 272 ms |
| 4.34 | 4.35 | Sol | 16 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.51 | 4.52 | Sol | 47 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.55 | 4.56 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.87 | 4.90 | Sol | 13 | altı | kesikli bölümün alt köşesi | 4.89 sn dönüş başladı (okuma 30), 38° / 221 ms |
| 4.93 | 4.93 | Sol | 57 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.15 | 5.16 | Sağ | 8 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.18 | 5.19 | Sağ | 41 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.60 | 5.60 | Sağ | 12 | altı | sağ üst yuvarlak köşe | 5.60 sn dönüş başladı (okuma 12), 99° / 431 ms |
| 5.62 | 5.62 | Sağ | 39 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.70 | 5.70 | Sol | 22 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.61 | 6.66 | Sol | 13 | altı | Konum belirsiz | Kavşak |
| 6.65 | 6.68 | Sağ | 9 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.5, 8 R90C 3.2, 7 L90C 4.3, 6 GAP 5.0, 5 L90C 5.1

Gorseller:
- docs/analiz/kuzeyking_v26_pil_kosu3/2026-11-27-kuzeyking-v26-pil-kosu3_kart.png
- docs/analiz/kuzeyking_v26_pil_kosu3/2026-11-27-kuzeyking-v26-pil-kosu3_donusler.png
- docs/analiz/kuzeyking_v26_pil_kosu3/2026-11-27-kuzeyking-v26-pil-kosu3_genel.png
- docs/analiz/kuzeyking_v26_pil_kosu3/2026-11-27-kuzeyking-v26-pil-kosu3_yon.png
- docs/analiz/kuzeyking_v26_pil_kosu3/2026-11-27-kuzeyking-v26-pil-kosu3_olay1.png
