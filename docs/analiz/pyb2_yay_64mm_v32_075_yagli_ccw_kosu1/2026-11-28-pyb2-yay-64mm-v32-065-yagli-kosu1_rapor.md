# Kosu analizi: 2026-11-28-pyb2-yay-64mm-v32-065-yagli-kosu1

Kaynak: YOGUN bellek kaydi (3140 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 33.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-64. Beyaz 99, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 3.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +4 derece (duzeltildi).
TUR SURESI: 31.18 sn.
Son durum: DUR. Donus 37 (kose 31, duzlukte duzeltme 2, kavsakta 3, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 13.4 sn. Ani teker komut degisimi 103 (3.0/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTA_ATLAMA  (15.80 - 18.07 sn)
Yer: rota 7112 mm: onceki eleman 30 R90S (368 mm geride), sonraki 28 L90S (184 mm ileride)
- 300 mm robot yolunda rota 32 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -56 ms robotun SOLUNDA 2 mm, -44 ms robotun SAGINDA 0 mm, -33 ms robotun SAGINDA 7 mm, -21 ms robotun SAGINDA 6 mm, -10 ms robotun SAGINDA 3 mm
- olaydan onceki 4 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -106 ms SOL      D/C/E/F  81  92  98 100  komut  274/ 767  yon   +157 rota   +157 hata   -0  rota  7104 mm
     -96 ms SOL      D/C/E/F  77  73  92 100  komut  274/ 767  yon   +160 rota   +157 hata   +2  rota  7104 mm
     -91 ms SOL      D/C/E/F  77  31  92  93  komut  274/ 767  yon   +160 rota   +158 hata   +3  rota  7104 mm
     -78 ms SOL_BIT  D/C/E/F  67   1  67  81  komut  720/-180  yon   +164 rota   +164 hata   +0  rota  7111 mm
     -66 ms T        D/C/E/F  56   0  48  44  komut  720/-180  yon   +167 rota   +164 hata   +3  rota  7112 mm
     -56 ms T        D/C/E/F  48  24  45  51  komut  720/-180  yon   +169 rota   +165 hata   +4  rota  7112 mm
     -44 ms T        D/C/E/F  59  52  55  58  komut  720/-180  yon   +172 rota   +164 hata   +7  rota  7112 mm
     -33 ms T        D/C/E/F  73  68  55  61  komut  738/ 378  yon   +174 rota   +165 hata   +9  rota  7112 mm
     -21 ms T        D/C/E/F  65  67  23  58  komut  758/ 398  yon   +176 rota   +165 hata  +11  rota  7112 mm
     -10 ms T        D/C/E/F  54  60   5  56  komut  778/ 418  yon   +177 rota   +165 hata  +12  rota  7112 mm
      +0 ms T        D/C/E/F  53  58   0  57  komut  729/ 508  yon   +178 rota   +165 hata  +13  rota  7112 mm
     +10 ms T        D/C/E/F  60  64   0  58  komut  690/ 587  yon   +178 rota   +165 hata  +13  rota  7112 mm
     +21 ms T        D/C/E/F  64  69   1  63  komut  639/ 660  yon   +178 rota   +165 hata  +13  rota  7112 mm
     +32 ms T        D/C/E/F  59  66   6  60  komut  557/ 742  yon   +177 rota   +165 hata  +12  rota  7112 mm
     +42 ms T        D/C/E/F  60  64  16  56  komut  530/ 769  yon   +176 rota   +165 hata  +11  rota  7112 mm
     +54 ms T        D/C/E/F  62  65  29  56  komut  481/ 818  yon   +175 rota   +165 hata  +10  rota  7112 mm
     +65 ms T        D/C/E/F  64  66  45  64  komut  471/ 828  yon   +174 rota   +165 hata   +9  rota  7112 mm
     +76 ms T        D/C/E/F  64  57  64  65  komut  470/ 830  yon   +172 rota   +165 hata   +7  rota  7112 mm
     +86 ms T        D/C/E/F  66  36  63  63  komut  470/ 830  yon   +171 rota   +165 hata   +6  rota  7112 mm
     +97 ms T        D/C/E/F  66  16  62  61  komut  470/ 830  yon   +170 rota   +165 hata   +5  rota  7112 mm
    +107 ms T        D/C/E/F  81   2  69  64  komut  470/ 830  yon   +169 rota   +165 hata   +4  rota  7112 mm
    +117 ms T        D/C/E/F 100   0  92  80  komut  470/ 830  yon   +168 rota   +165 hata   +3  rota  7112 mm
    +129 ms T        D/C/E/F 100   0 100  97  komut  470/ 830  yon   +167 rota   +165 hata   +2  rota  7112 mm
    +140 ms T        D/C/E/F 100   1 100 100  komut  504/ 795  yon   +166 rota   +165 hata   +2  rota  7112 mm
    +151 ms T        D/C/E/F  98  11 100  80  komut  528/ 771  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +162 ms T        D/C/E/F  82  23  78  70  komut  551/ 748  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +180 ms T        D/C/E/F  84  23  80  70  komut  542/ 757  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +192 ms T        D/C/E/F 100  73 100 100  komut  633/ 666  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +203 ms T        D/C/E/F 100  86  99 100  komut  642/ 657  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +214 ms T        D/C/E/F  97  88  91  85  komut  652/ 647  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +226 ms T        D/C/E/F  92  92  94  92  komut  686/ 613  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +238 ms T        D/C/E/F  98 100 100  99  komut  684/ 615  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +249 ms T        D/C/E/F 100 100 100  95  komut  697/ 602  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +261 ms T        D/C/E/F  93  98  98  92  komut  702/ 597  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +271 ms T        D/C/E/F  92 100  98  93  komut  693/ 606  yon   +166 rota   +165 hata   +2  rota  7112 mm
    +282 ms T        D/C/E/F  97 100 100  96  komut  684/ 615  yon   +167 rota   +165 hata   +2  rota  7112 mm
    +292 ms T        D/C/E/F  99 100 100  94  komut  671/ 628  yon   +167 rota   +165 hata   +2  rota  7112 mm
    +303 ms T        D/C/E/F  91 100  98  91  komut  646/ 653  yon   +167 rota   +165 hata   +2  rota  7112 mm
    +315 ms T        D/C/E/F  94  97  98  93  komut  636/ 663  yon   +167 rota   +165 hata   +2  rota  7112 mm
    +327 ms T        D/C/E/F 100 100 100  97  komut  626/ 673  yon   +167 rota   +165 hata   +2  rota  7112 mm
    +337 ms T        D/C/E/F 100 100 100 100  komut  618/ 681  yon   +167 rota   +165 hata   +2  rota  7112 mm
    +347 ms T        D/C/E/F  97 100 100  94  komut  609/ 690  yon   +167 rota   +165 hata   +2  rota  7112 mm
    +357 ms T        D/C/E/F  91 100 100  92  komut  609/ 690  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +367 ms T        D/C/E/F  95 100 100 100  komut  611/ 688  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +377 ms T        D/C/E/F  99 100 100 100  komut  611/ 688  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +387 ms T        D/C/E/F  83 100 100  99  komut  617/ 682  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +397 ms T        D/C/E/F  61  98 100  89  komut  626/ 673  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +407 ms T        D/C/E/F  43 100 100  91  komut  629/ 670  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +410 ms SOL_BAS  D/C/E/F  29 100 100  91  komut  274/ 767  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +420 ms SOL      D/C/E/F  16 100 100 100  komut  274/ 767  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +430 ms SOL      D/C/E/F   7 100 100  99  komut  274/ 767  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +440 ms SOL      D/C/E/F   1 100 100 100  komut  274/ 767  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +451 ms SOL      D/C/E/F   0 100 100 100  komut  274/ 767  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +461 ms SOL      D/C/E/F   0 100 100  98  komut  274/ 767  yon   +165 rota   +165 hata   +0  rota  7112 mm
    +471 ms SOL      D/C/E/F   0 100 100  96  komut  274/ 767  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +481 ms SOL      D/C/E/F   0 100 100  92  komut  274/ 767  yon   +166 rota   +165 hata   +1  rota  7112 mm
    +491 ms SOL      D/C/E/F   0 100 100  91  komut  274/ 767  yon   +166 rota   +166 hata   +1  rota  7113 mm
    +501 ms SOL      D/C/E/F   0 100 100  95  komut  274/ 767  yon   +167 rota   +170 hata   -3  rota  7119 mm
    +511 ms SOL      D/C/E/F   0 100 100  96  komut  274/ 767  yon   +168 rota   +174 hata   -6  rota  7124 mm
    +522 ms SOL      D/C/E/F   0 100 100  98  komut  274/ 767  yon   +169 rota   +177 hata   -8  rota  7130 mm
    +533 ms SOL      D/C/E/F   0 100 100  96  komut  274/ 767  yon   +171 rota   +179 hata   -8  rota  7135 mm
    +545 ms SOL      D/C/E/F   2 100 100  95  komut  274/ 767  yon   +173 rota   +181 hata   -7  rota  7142 mm
    +555 ms SOL      D/C/E/F  21 100 100  97  komut  274/ 767  yon   +175 rota   +181 hata   -6  rota  7148 mm
    +565 ms SOL      D/C/E/F  49 100 100  98  komut  274/ 767  yon   +178 rota   +181 hata   -3  rota  7170 mm
    +577 ms SOL      D/C/E/F  87 100 100  99  komut  274/ 767  yon   +180 rota   +181 hata   -1  rota  7215 mm
    +589 ms SOL      D/C/E/F  99 100 100  99  komut  274/ 767  yon   +183 rota   +181 hata   +3  rota  7287 mm
    +601 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +187 rota   +183 hata   +4  rota  7298 mm
    +611 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +189 rota   +184 hata   +5  rota  7303 mm
    +622 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +192 rota   +186 hata   +6  rota  7308 mm
    +632 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +195 rota   +189 hata   +6  rota  7311 mm
    +643 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +198 rota   +196 hata   +1  rota  7319 mm
    +653 ms SOL      D/C/E/F  98 100 100 100  komut  274/ 767  yon   +200 rota   +202 hata   -2  rota  7323 mm
    +665 ms SOL      D/C/E/F  85 100 100 100  komut  274/ 767  yon   +204 rota   +208 hata   -5  rota  7327 mm
    +677 ms SOL      D/C/E/F  70 100 100 100  komut  274/ 767  yon   +207 rota   +210 hata   -3  rota  7328 mm
    +689 ms SOL      D/C/E/F  50 100 100 100  komut  274/ 767  yon   +210 rota   +209 hata   +1  rota  7328 mm
    +699 ms SOL      D/C/E/F  14 100 100 100  komut  274/ 767  yon   +213 rota   +210 hata   +3  rota  7328 mm
    +709 ms SOL      D/C/E/F   4 100 100 100  komut  274/ 767  yon   +215 rota   +215 hata   +0  rota  7331 mm
    +719 ms SOL      D/C/E/F   0 100 100  98  komut  274/ 767  yon   +218 rota   +222 hata   -5  rota  7335 mm
    +729 ms SOL      D/C/E/F   0 100 100 100  komut  274/ 767  yon   +220 rota   +224 hata   -4  rota  7336 mm
    +740 ms SOL      D/C/E/F   3 100 100 100  komut  274/ 767  yon   +222 rota   +224 hata   -1  rota  7336 mm
    +752 ms SOL      D/C/E/F  10 100 100 100  komut  274/ 767  yon   +225 rota   +224 hata   +1  rota  7336 mm
    +764 ms SOL      D/C/E/F  28 100 100 100  komut  274/ 767  yon   +228 rota   +224 hata   +4  rota  7336 mm
    +774 ms SOL      D/C/E/F  51 100 100 100  komut  274/ 767  yon   +230 rota   +233 hata   -3  rota  7341 mm
    +786 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +233 rota   +239 hata   -6  rota  7344 mm
    +796 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +235 rota   +238 hata   -3  rota  7344 mm
    +806 ms SOL      D/C/E/F 100 100 100  98  komut  274/ 767  yon   +237 rota   +239 hata   -1  rota  7344 mm
    +816 ms SOL      D/C/E/F 100 100 100  98  komut  274/ 767  yon   +240 rota   +239 hata   +1  rota  7344 mm
    +826 ms SOL      D/C/E/F 100 100 100  99  komut  274/ 767  yon   +242 rota   +238 hata   +4  rota  7344 mm
    +836 ms SOL      D/C/E/F 100  99 100 100  komut  274/ 767  yon   +244 rota   +239 hata   +6  rota  7344 mm
    +847 ms SOL      D/C/E/F 100  75 100  98  komut  274/ 767  yon   +247 rota   +247 hata   +0  rota  7349 mm
    +848 ms SOL      D/C/E/F 100  75 100  98  komut  274/ 767  yon   +247 rota   +247 hata   +0  rota  7349 mm
    +858 ms SOL_BIT  D/C/E/F  99  12 100  98  komut  720/-180  yon   +250 rota   +251 hata   -1  rota  7352 mm
    +870 ms T        D/C/E/F 100   1 100 100  komut  720/-180  yon   +252 rota   +251 hata   +1  rota  7352 mm
    +880 ms T        D/C/E/F 100   4 100 100  komut  720/-180  yon   +254 rota   +251 hata   +3  rota  7352 mm
    +890 ms T        D/C/E/F 100  33 100  98  komut  720/-180  yon   +256 rota   +251 hata   +5  rota  7352 mm
    +900 ms T        D/C/E/F  97  70 100  98  komut  720/-180  yon   +258 rota   +251 hata   +8  rota  7352 mm
    +912 ms T        D/C/E/F  96  99 100  99  komut  758/ 398  yon   +260 rota   +252 hata   +8  rota  7352 mm
    +924 ms T        D/C/E/F  92 100 100 100  komut  744/ 453  yon   +262 rota   +252 hata  +10  rota  7352 mm
    +936 ms T        D/C/E/F  90 100  90 100  komut  664/ 573  yon   +263 rota   +252 hata  +11  rota  7352 mm
    +947 ms T        D/C/E/F  93 100  94 100  komut  576/ 701  yon   +263 rota   +252 hata  +11  rota  7352 mm
    +959 ms T        D/C/E/F  96 100 100 100  komut  507/ 792  yon   +262 rota   +252 hata  +10  rota  7352 mm
    +971 ms T        D/C/E/F  98  95 100  99  komut  470/ 830  yon   +261 rota   +251 hata  +10  rota  7352 mm
    +983 ms T        D/C/E/F 100  66 100 100  komut  470/ 830  yon   +259 rota   +251 hata   +8  rota  7352 mm
   +1007 ms T        D/C/E/F 100  32 100 100  komut  470/ 830  yon   +258 rota   +251 hata   +7  rota  7352 mm
   +1019 ms T        D/C/E/F  96   8 100 100  komut  470/ 830  yon   +255 rota   +251 hata   +3  rota  7352 mm
   +1032 ms T        D/C/E/F  93  43 100  97  komut  470/ 830  yon   +253 rota   +251 hata   +2  rota  7352 mm
   +1045 ms T        D/C/E/F  92  93  95  90  komut  564/ 735  yon   +252 rota   +251 hata   +1  rota  7352 mm
   +1055 ms T        D/C/E/F  89  94  92  87  komut  593/ 706  yon   +252 rota   +251 hata   +0  rota  7352 mm
   +1066 ms T        D/C/E/F  87  95  92  88  komut  628/ 671  yon   +251 rota   +251 hata   -0  rota  7352 mm
   +1077 ms T        D/C/E/F  97 100  97  91  komut  656/ 643  yon   +251 rota   +251 hata   -0  rota  7352 mm
   +1087 ms T        D/C/E/F  99 100 100  96  komut  676/ 623  yon   +251 rota   +251 hata   -0  rota  7352 mm
   +1099 ms T        D/C/E/F  97 100  98  92  komut  696/ 603  yon   +252 rota   +251 hata   +0  rota  7352 mm
   +1109 ms T        D/C/E/F  97 100  96  95  komut  703/ 596  yon   +252 rota   +251 hata   +1  rota  7352 mm
   +1121 ms T        D/C/E/F  99 100 100  98  komut  713/ 586  yon   +252 rota   +251 hata   +1  rota  7352 mm
   +1133 ms T        D/C/E/F 100 100 100 100  komut  720/ 579  yon   +253 rota   +251 hata   +1  rota  7352 mm
   +1143 ms T        D/C/E/F  86 100 100 100  komut  722/ 577  yon   +253 rota   +251 hata   +2  rota  7352 mm
   +1153 ms T        D/C/E/F  78 100  98  97  komut  716/ 583  yon   +254 rota   +251 hata   +2  rota  7352 mm
   +1163 ms T        D/C/E/F  78 100  98  98  komut  710/ 589  yon   +254 rota   +251 hata   +3  rota  7352 mm
   +1174 ms T        D/C/E/F  79 100 100 100  komut  695/ 604  yon   +254 rota   +251 hata   +3  rota  7352 mm
   +1185 ms T        D/C/E/F  78 100 100 100  komut  677/ 622  yon   +255 rota   +251 hata   +3  rota  7352 mm
   +1195 ms T        D/C/E/F  79  99  98  97  komut  656/ 643  yon   +255 rota   +251 hata   +3  rota  7352 mm
   +1206 ms T        D/C/E/F  54  99  96  96  komut  641/ 658  yon   +255 rota   +251 hata   +3  rota  7352 mm
   +1209 ms SOL_BAS  D/C/E/F  15  99  98 100  komut  274/ 767  yon   +255 rota   +251 hata   +3  rota  7352 mm
   +1219 ms SOL      D/C/E/F   0 100 100 100  komut  274/ 767  yon   +255 rota   +251 hata   +3  rota  7352 mm
   +1230 ms SOL      D/C/E/F   0 100 100 100  komut  274/ 767  yon   +254 rota   +251 hata   +3  rota  7352 mm
   +1240 ms SOL      D/C/E/F   7  51 100 100  komut  274/ 767  yon   +254 rota   +251 hata   +3  rota  7352 mm
   +1250 ms SOL      D/C/E/F   3   1  59 100  komut  176/ 767  yon   +254 rota   +251 hata   +2  rota  7352 mm
   +1260 ms SOL      D/C/E/F   0   2   7 100  komut  176/ 767  yon   +254 rota   +252 hata   +2  rota  7352 mm
   +1270 ms SOL      D/C/E/F   4 100   0 100  komut  176/ 767  yon   +253 rota   +251 hata   +2  rota  7352 mm
   +1280 ms SOL      D/C/E/F  22 100  30  62  komut  176/ 767  yon   +253 rota   +251 hata   +2  rota  7352 mm
   +1284 ms SOL_BIT  D/C/E/F  42 100  30  11  komut  617/ 617  yon   +253 rota   +251 hata   +2  rota  7352 mm
   +1294 ms T        D/C/E/F  62 100  83   0  komut  707/ 592  yon   +253 rota   +251 hata   +2  rota  7352 mm
   +1305 ms T        D/C/E/F  76 100 100  24  komut  728/ 571  yon   +253 rota   +251 hata   +2  rota  7352 mm
   +1315 ms T        D/C/E/F  83 100 100  82  komut  785/ 514  yon   +254 rota   +251 hata   +2  rota  7352 mm
   +1326 ms T        D/C/E/F  79 100 100  98  komut  824/ 475  yon   +255 rota   +259 hata   -4  rota  7358 mm
   +1338 ms T        D/C/E/F  67 100 100  96  komut  830/ 470  yon   +256 rota   +265 hata   -9  rota  7365 mm
   +1349 ms T        D/C/E/F  34 100  99  95  komut  830/ 470  yon   +258 rota   +269 hata  -11  rota  7371 mm
   +1359 ms T        D/C/E/F  17 100 100 100  komut  830/ 470  yon   +259 rota   +270 hata  -11  rota  7378 mm
   +1369 ms T        D/C/E/F   5 100 100 100  komut  830/ 470  yon   +260 rota   +271 hata  -11  rota  7383 mm
   +1379 ms T        D/C/E/F   1 100 100 100  komut  830/ 470  yon   +262 rota   +271 hata  -10  rota  7390 mm
   +1383 ms SOL_BAS  D/C/E/F   1 100 100 100  komut  274/ 767  yon   +262 rota   +271 hata   -9  rota  7392 mm
   +1393 ms SOL      D/C/E/F   0 100 100  99  komut  274/ 767  yon   +263 rota   +271 hata   -8  rota  7399 mm
   +1403 ms SOL      D/C/E/F   3 100  99  97  komut  274/ 767  yon   +264 rota   +271 hata   -7  rota  7405 mm
   +1413 ms SOL      D/C/E/F  10  99  96  97  komut  274/ 767  yon   +265 rota   +271 hata   -6  rota  7410 mm
   +1423 ms SOL      D/C/E/F  24  95  94  94  komut  274/ 767  yon   +266 rota   +271 hata   -6  rota  7414 mm
   +1433 ms SOL      D/C/E/F  30  95  95  92  komut  274/ 767  yon   +266 rota   +271 hata   -5  rota  7419 mm
   +1443 ms SOL      D/C/E/F  34  98  99  92  komut  274/ 767  yon   +266 rota   +271 hata   -5  rota  7423 mm
   +1453 ms SOL      D/C/E/F  41 100 100  99  komut  274/ 767  yon   +267 rota   +271 hata   -4  rota  7426 mm
   +1463 ms SOL      D/C/E/F  48 100 100 100  komut  274/ 767  yon   +267 rota   +271 hata   -4  rota  7431 mm
   +1473 ms SOL      D/C/E/F  58 100 100 100  komut  274/ 767  yon   +268 rota   +271 hata   -3  rota  7436 mm
   +1483 ms SOL      D/C/E/F  66 100 100 100  komut  274/ 767  yon   +268 rota   +271 hata   -3  rota  7442 mm
   +1495 ms SOL      D/C/E/F  73 100 100 100  komut  274/ 767  yon   +269 rota   +271 hata   -2  rota  7448 mm
   +1505 ms SOL      D/C/E/F  82 100  99  98  komut  274/ 767  yon   +270 rota   +271 hata   -1  rota  7453 mm
   +1515 ms SOL      D/C/E/F  93 100 100 100  komut  274/ 767  yon   +270 rota   +271 hata   -1  rota  7516 mm
   +1526 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +271 rota   +271 hata   +0  rota  7696 mm
   +1536 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +273 rota   +272 hata   +0  rota  7851 mm
   +1546 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +274 rota   +273 hata   +0  rota  7946 mm
   +1556 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +275 rota   +275 hata   +1  rota  7952 mm
   +1566 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +277 rota   +276 hata   +1  rota  7957 mm
   +1578 ms SOL      D/C/E/F 100 100 100 100  komut  274/ 767  yon   +279 rota   +279 hata   +1  rota  7964 mm
   +1587 ms SOL      D/C/E/F 100  51 100 100  komut  274/ 767  yon   +281 rota   +281 hata   +1  rota  7968 mm
   +1597 ms SOL_BIT  D/C/E/F 100   3 100 100  komut  720/-180  yon   +284 rota   +282 hata   +2  rota  7973 mm
   +1609 ms T        D/C/E/F 100   6 100 100  komut  720/-180  yon   +287 rota   +285 hata   +2  rota  7976 mm
   +1619 ms T        D/C/E/F 100  63 100 100  komut  720/-180  yon   +289 rota   +287 hata   +2  rota  7980 mm
   +1629 ms T        D/C/E/F 100 100  86 100  komut  720/-180  yon   +292 rota   +289 hata   +3  rota  7984 mm
   +1641 ms T        D/C/E/F  99 100  13 100  komut  738/ 378  yon   +294 rota   +288 hata   +6  rota  7984 mm
   +1652 ms T        D/C/E/F  96 100   0 100  komut  758/ 398  yon   +296 rota   +289 hata   +7  rota  7984 mm
   +1663 ms T        D/C/E/F  92 100  47 100  komut  778/ 418  yon   +298 rota   +289 hata   +9  rota  7984 mm
   +1676 ms T        D/C/E/F  92 100  95 100  komut  693/ 544  yon   +300 rota   +289 hata  +11  rota  7984 mm
   +1688 ms T        D/C/E/F  89 100 100 100  komut  585/ 692  yon   +300 rota   +289 hata  +11  rota  7984 mm
   +1699 ms T        D/C/E/F  86 100  98 100  komut  516/ 783  yon   +299 rota   +289 hata  +10  rota  7984 mm
   +1711 ms T        D/C/E/F  84 100  95  98  komut  470/ 830  yon   +298 rota   +289 hata   +9  rota  7984 mm
   +1723 ms T        D/C/E/F  85  99  94  97  komut  470/ 830  yon   +297 rota   +289 hata   +8  rota  7984 mm
   +1736 ms T        D/C/E/F  91 100  94  99  komut  470/ 830  yon   +295 rota   +289 hata   +6  rota  7984 mm
   +1747 ms T        D/C/E/F  93 100  83 100  komut  470/ 830  yon   +293 rota   +289 hata   +4  rota  7984 mm
   +1757 ms T        D/C/E/F  96 100  69 100  komut  474/ 825  yon   +292 rota   +289 hata   +3  rota  7984 mm
   +1768 ms T        D/C/E/F  95 100  51  96  komut  523/ 776  yon   +290 rota   +289 hata   +1  rota  7984 mm
   +1779 ms T        D/C/E/F  93  99  36  92  komut  581/ 718  yon   +289 rota   +289 hata   +0  rota  7984 mm
   +1806 ms T        D/C/E/F  88  97  26  87  komut  684/ 615  yon   +288 rota   +289 hata   -0  rota  7984 mm
   +1816 ms T        D/C/E/F  86  96  35  88  komut  686/ 613  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1827 ms T        D/C/E/F  86  96  48  89  komut  692/ 607  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1837 ms T        D/C/E/F  92  97  57  89  komut  697/ 602  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1849 ms T        D/C/E/F  89  98  71  89  komut  693/ 606  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1860 ms T        D/C/E/F  92 100  85  90  komut  686/ 613  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1872 ms T        D/C/E/F  90 100  93  90  komut  682/ 617  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1884 ms T        D/C/E/F  92 100  95  93  komut  679/ 620  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1896 ms T        D/C/E/F  92 100  95  94  komut  669/ 630  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1906 ms T        D/C/E/F  91 100  92  94  komut  661/ 638  yon   +288 rota   +289 hata   -0  rota  7984 mm
   +1917 ms T        D/C/E/F  91 100  98  94  komut  638/ 661  yon   +288 rota   +289 hata   -0  rota  7984 mm
   +1929 ms T        D/C/E/F  91  98  97  94  komut  626/ 673  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1939 ms T        D/C/E/F  90  98  97  94  komut  619/ 680  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1950 ms T        D/C/E/F  91  98  98  93  komut  614/ 685  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1962 ms T        D/C/E/F  90  98  99  94  komut  609/ 690  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +1972 ms T        D/C/E/F  92 100 100  95  komut  611/ 688  yon   +288 rota   +289 hata   -2  rota  7984 mm
   +1983 ms T        D/C/E/F  95 100 100  97  komut  614/ 685  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +1994 ms T        D/C/E/F  96 100 100  99  komut  620/ 679  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2006 ms T        D/C/E/F  98 100 100  98  komut  631/ 668  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2017 ms T        D/C/E/F 100 100 100 100  komut  644/ 655  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2029 ms T        D/C/E/F 100 100 100 100  komut  650/ 649  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2040 ms T        D/C/E/F 100 100 100 100  komut  660/ 639  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2052 ms T        D/C/E/F 100 100 100 100  komut  667/ 632  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2062 ms T        D/C/E/F  98 100  81  99  komut  695/ 604  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2072 ms T        D/C/E/F 100 100  41 100  komut  742/ 557  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2083 ms T        D/C/E/F 100 100   5 100  komut  765/ 534  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2093 ms T        D/C/E/F  98 100   0 100  komut  765/ 534  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2103 ms T        D/C/E/F  95  83  30 100  komut  689/ 610  yon   +288 rota   +289 hata   -2  rota  7984 mm
   +2115 ms T        D/C/E/F  96  24  80 100  komut  569/ 730  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +2128 ms T        D/C/E/F  92  25 100 100  komut  563/ 736  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +2131 ms SOL_BAS  D/C/E/F  36  25 100 100  komut  176/ 767  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +2141 ms SOL      D/C/E/F   0  87 100 100  komut  176/ 767  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +2153 ms SOL      D/C/E/F  13 100 100  98  komut  176/ 767  yon   +288 rota   +289 hata   -2  rota  7984 mm
   +2163 ms SOL      D/C/E/F  65 100 100 100  komut  176/ 767  yon   +288 rota   +289 hata   -2  rota  7984 mm
   +2173 ms SOL      D/C/E/F  96 100 100 100  komut  176/ 767  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2184 ms SOL      D/C/E/F  97 100 100 100  komut  176/ 767  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2196 ms SOL      D/C/E/F  94 100 100  95  komut  176/ 767  yon   +287 rota   +289 hata   -2  rota  7984 mm
   +2206 ms SOL      D/C/E/F  95 100 100  95  komut  176/ 767  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +2218 ms SOL      D/C/E/F  98 100 100 100  komut  176/ 767  yon   +288 rota   +289 hata   -1  rota  7984 mm
   +2228 ms SOL      D/C/E/F 100 100 100 100  komut  176/ 767  yon   +289 rota   +289 hata   -0  rota  7984 mm
   +2238 ms SOL      D/C/E/F 100 100 100  95  komut  176/ 767  yon   +290 rota   +289 hata   +1  rota  7984 mm
   +2248 ms SOL      D/C/E/F  96 100 100  92  komut  176/ 767  yon   +291 rota   +291 hata   +0  rota  7988 mm
   +2258 ms SOL      D/C/E/F  95 100 100  95  komut  176/ 767  yon   +293 rota   +294 hata   -0  rota  7992 mm
   +2268 ms SOL      D/C/E/F  99 100 100  98  komut  176/ 767  yon   +296 rota   +296 hata   -1  rota  7997 mm
   +2278 ms SOL      D/C/E/F  98 100 100  98  komut  176/ 767  yon   +298 rota   +299 hata   -1  rota  8002 mm
   +2288 ms SOL      D/C/E/F  94 100 100  80  komut  176/ 767  yon   +301 rota   +302 hata   -1  rota  8007 mm
   +2298 ms SOL      D/C/E/F  96 100 100  79  komut  176/ 767  yon   +303 rota   +304 hata   -1  rota  8011 mm
   +2308 ms SOL      D/C/E/F 100 100 100  84  komut  176/ 767  yon   +306 rota   +307 hata   -1  rota  8016 mm
   +2320 ms SOL      D/C/E/F 100 100 100  98  komut  176/ 767  yon   +310 rota   +310 hata   -0  rota  8021 mm
```

## Kavsaklar
- eleman 27 X, 17.3 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 23 X, 20.3 sn: K algisi yok, donus [('SAG', 0)], yon degisimi -5 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 25.2 sn: K algisi yok, donus -, yon degisimi +5 -> duz gecti
- eleman 13 X, 28.1 sn: K algisi yok, donus -, yon degisimi +7 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  608 |  5.2 /  1.6 |  6.3 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  591 |  9.5 /  2.9 |  5.9 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  567 | 10.2 /  3.5 |  3.7 | 1 |  91% | 1
 2 R90S  ->  1 L90S  |  316 |  503 |  4.7 /  1.2 | 10.1 | 0 |  95% | 1
 1 L90S  -> 34 L90S  |  616 |  589 |  9.2 /  2.6 |  2.1 | 0 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  558 |  6.0 /  1.3 |  5.0 | 3 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  527 |  8.8 /  2.4 |  6.8 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  520 | 12.1 /  2.9 |  6.5 | 0 |  74% | 1
30 R90S  -> 29 L45S  |  324 |  520 |  7.8 /  1.8 | 15.3 | 2 |  77% | 1
28 L90S  -> 27 X     |  344 |  519 |  3.1 /  1.1 | 20.0 | 0 |   0% | 0
24 L90C  -> 23 X     |  280 |  544 | 13.1 /  3.5 | 12.9 | 3 |  88% | 1
23 X     -> 22 R90C  |  452 |  609 | 10.7 /  3.4 |  7.5 | 1 |  83% | 1
20 L90C  -> 19 L90S  |  540 |  582 | 13.8 /  4.7 |  2.8 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  560 |  8.1 /  2.6 |  4.9 | 1 |  94% | 1
17 X     -> 16 L90S  |  292 |  604 |  1.9 /  0.7 |  0.0 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  542 | 14.3 /  3.8 |  6.2 | 3 |  89% | 1
13 X     -> 12 L90S  |  388 |  611 | 12.5 /  3.7 | 12.0 | 2 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  552 | 13.7 /  2.9 |  3.1 | 3 |  85% | 1
11 L90C  -> 10 L90C  | 1072 |  607 |  8.9 /  1.9 |  2.3 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.88 | SOL |  +86 |  477 | 10 L90C (+0) | kose | 36/92/94/100
  3.33 | SAG |  -94 |  482 | 9 R90C (-16) | kose | 93/100/95/28
  4.18 | SAG |  -84 |  450 | 8 R90C (+20) | kose | 93/99/90/4
  5.62 | SOL | +105 |  558 | 7 L90C (-8) | kose | 11/100/100/98
  6.23 | SAG |  -26 |  162 | 6 GAP (-69) | duzeltme | 87/100/100/4
  7.11 | SOL |  +89 |  462 | 5 L90C (-44) | kose | 10/100/100/98
  7.85 | SOL |  +57 |  324 | 4 L60S (-57) | kose | 9/100/79/95
  8.78 | SAG |  -60 |  327 | 3 R60S (-81) | kose | 94/85/96/9
  9.54 | SAG |  -84 |  423 | 2 R90S (-4) | kose | 100/36/2/18
 10.33 | SOL |  +82 |  395 | 1 L90S (-63) | kose | 32/24/94/94
 11.71 | SOL | +137 |  604 | 34 L90S (-57) | kose | 35/26/92/99
 12.84 | SAG |  -90 |  436 | 32 R90S (-51) | kose | 100/94/45/14
 13.74 | SOL |  +85 |  411 | 31 L90S (-52) | kose | 10/52/100/100
 14.53 | SAG | -103 |  475 | 30 R90S (-133) | kose | 96/100/81/4
 15.41 | SOL |  +49 |  304 | 29 L45S (-109) | kose | 34/100/97/100
 16.21 | SOL |  +84 |  448 | 29 L45S (+44) | kose | 29/100/100/91
 17.01 | SOL |   -2 |   75 | 28 L90S (+56) | kose | 15/99/98/100
 17.18 | SOL |  +22 |  214 | 28 L90S (+96) | kose | 1/100/100/100
 17.93 | SOL |  +66 |  339 | 26 L90C (+40) | kose | 36/25/100/100
 18.58 | SOL |  +95 |  501 | 25 L90C (-61) | kose | 26/100/100/96
 19.44 | SOL |  +93 |  519 | 24 L90C (-4) | kose | 14/100/100/100
 20.31 | SAG |   +0 |   20 | 23 X (-87) | kavsakta | 87/98/40/27
 20.94 | SAG |  -89 |  470 | - | duzeltme | 96/100/100/9
 21.67 | SOL |  +96 |  508 | 21 L90C (-51) | kose | 6/100/100/92
 22.36 | SOL |  +81 |  445 | 20 L90C (+8) | kose | 0/100/97/94
 23.59 | SOL |  +77 |  365 | 19 L90S (-53) | kose | 6/12/97/100
 24.48 | SAG |  -87 |  428 | 18 R90S (-80) | kose | 100/34/5/0
 25.13 | SOL |   +0 |   35 | 17 X (-108) | kavsakta | 13/0/86/89
 25.75 | SOL |  +84 |  400 | 16 L90S (-37) | kose | 14/46/95/96
 26.50 | SOL |  +87 |  425 | 15 L90S (-55) | kose | 0/13/77/92
 27.26 | SOL |  +86 |  427 | 14 L90S (-79) | kose | 29/83/44/98
 28.01 | SAG |   -1 |   14 | 13 X (-139) | kavsakta | 89/100/0/21
 28.77 | SOL |  +75 |  346 | 12 L90S (-46) | kose | 15/44/100/100
 29.71 | SOL |  +23 |  210 | 11 L90C (-103) | kose | 29/100/100/100
 30.39 | SOL |  +70 |  381 | 11 L90C (+48) | kose | 27/70/100/96
 32.34 | SOL |  +88 |  470 | 10 L90C (-60) | kose | 35/97/97/100
 33.80 | SOL |   -1 |   61 | 9 R90C (-74) | ters_kipirti | 34/27/5/53

## Numaralı dış sensör dönüşleri
İlk tur: 35 tetik, 13 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.88 | Sol | 36 | 92 | Yay | S viraj sonu |
| 2 | 3.33 | Sağ | 28 | 95 | Yay | S viraj 2 |
| 3 | 4.18 | Sağ | 4 | 90 | Yay | S viraj 1 |
| 4 | 5.62 | Sol | 11 | 100 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.23 | Sağ | 4 | 100 | Yay | kesikli bölüm |
| 6 | 7.11 | Sol | 10 | 100 | Yay | sağ üst yuvarlak köşe |
| 7 | 7.85 | Sol | 9 | 100 | Yay | çapraz sonu |
| 8 | 8.78 | Sağ | 9 | 96 | Yay | çapraz başlangıcı |
| 9 | 9.54 | Sağ | 18 | 2 | Keskin | iç basamak |
| 10 | 10.33 | Sol | 32 | 24 | Keskin | üst kenar sonu köşesi |
| 11 | 11.71 | Sol | 35 | 26 | Keskin | sol üst köşe (bitişten önce) |
| 12 | 12.84 | Sağ | 14 | 45 | Keskin | zikzak 3. köşe |
| 13 | 13.74 | Sol | 10 | 52 | Yay | zikzak 2. köşe |
| 14 | 14.53 | Sağ | 4 | 81 | Yay | zikzak 1. köşe |
| 15 | 15.41 | Sol | 34 | 100 | Yay | zikzak girişi |
| 16 | 16.21 | Sol | 29 | 100 | Yay | zikzak girişi |
| 17 | 17.01 | Sol | 15 | 99 | Yay | sol kenar köşesi |
| 18 | 17.18 | Sol | 1 | 100 | Yay | sol kenar köşesi |
| 19 | 17.93 | Sol | 36 | 25 | Keskin | yuvarlak kare 3. köşe |
| 20 | 18.58 | Sol | 26 | 100 | Yay | yuvarlak kare 2. köşe |
| 21 | 19.44 | Sol | 14 | 100 | Yay | yuvarlak kare 1. köşe |
| 22 | 20.31 | Sağ | 27 | 40 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 23 | 20.94 | Sağ | 9 | 100 | Yay | yuvarlak kare girişi |
| 24 | 21.67 | Sol | 6 | 100 | Yay | sol alt yuvarlak köşe 2 |
| 25 | 22.36 | Sol | 0 | 100 | Yay | sol alt yuvarlak köşe |
| 26 | 23.59 | Sol | 6 | 12 | Keskin | alt basamak |
| 27 | 24.48 | Sağ | 0 | 5 | Keskin | kare çıkışı |
| 28 | 25.13 | Sol | 13 | 0 | Keskin | sağ kare kavşağı (2. geçiş) |
| 29 | 25.75 | Sol | 14 | 46 | Keskin | sağ kare 3. köşe |
| 30 | 26.50 | Sol | 0 | 13 | Keskin | sağ kare 2. köşe |
| 31 | 27.26 | Sol | 29 | 83 | Yay | sağ kare 1. köşe |
| 32 | 28.01 | Sağ | 21 | 0 | Keskin | sağ kare kavşağı (1. geçiş) |
| 33 | 28.77 | Sol | 15 | 44 | Keskin | sağ kare girişi |
| 34 | 29.71 | Sol | 29 | 100 | Yay | sağ alt yuvarlak köşe |
| 35 | 30.39 | Sol | 27 | 70 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.80 | 1.80 | Sol | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.87 | 1.88 | Sol | 36 | üstü veya eşit | S viraj sonu | 1.88 sn dönüş başladı (okuma 36), 86° / 477 ms |
| 1.91 | 1.93 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.23 | 2.24 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.28 | 2.28 | Sol | 48 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.26 | 3.26 | Sağ | 74 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.33 | 3.33 | Sağ | 28 | altı | S viraj 2 | 3.33 sn dönüş başladı (okuma 28), 94° / 482 ms |
| 3.37 | 3.37 | Sağ | 51 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.45 | 3.46 | Sol | 67 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.71 | 3.71 | Sağ | 41 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.74 | 3.74 | Sağ | 45 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 4.07 | 4.11 | Sağ | 55 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.21 | 4.21 | Sağ | 51 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.52 | 4.53 | Sağ | 10 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.56 | 4.56 | Sağ | 33 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.54 | 5.55 | Sol | 64 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.61 | 5.62 | Sol | 11 | altı | kesikli bölümün alt köşesi | 5.62 sn dönüş başladı (okuma 11), 105° / 558 ms |
| 5.64 | 5.65 | Sol | 15 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.99 | 5.99 | Sol | 73 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.22 | 6.22 | Sağ | 43 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.32 | 6.33 | Sağ | 25 | altı | kesikli bölüm | Yeni dönüş yok |
| 6.41 | 6.43 | Sol | 59 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 7.10 | 7.11 | Sol | 10 | altı | sağ üst yuvarlak köşe | 7.11 sn dönüş başladı (okuma 10), 89° / 462 ms |
| 7.13 | 7.14 | Sol | 19 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 7.44 | 7.45 | Sol | 30 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.49 | 7.50 | Sol | 23 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.84 | 7.85 | Sol | 9 | altı | çapraz sonu | 7.85 sn dönüş başladı (okuma 9), 57° / 324 ms, keskin köşe |
| 7.89 | 7.90 | Sol | 34 | altı | çapraz sonu | Yeni dönüş yok |
| 8.06 | 8.06 | Sol | 43 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.10 | 8.10 | Sol | 33 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.78 | 8.78 | Sağ | 9 | altı | çapraz başlangıcı | 8.78 sn dönüş başladı (okuma 9), 60° / 327 ms, keskin köşe |
| 8.81 | 8.81 | Sağ | 37 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 9.00 | 9.02 | Sağ | 8 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.04 | 9.05 | Sağ | 11 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.54 | 9.54 | Sağ | 18 | altı | iç basamak | 9.54 sn dönüş başladı (okuma 18), 84° / 423 ms, keskin köşe |
| 9.56 | 9.56 | Sağ | 25 | altı | iç basamak | Yeni dönüş yok |
| 9.85 | 9.86 | Sağ | 23 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 10.33 | 10.33 | Sol | 32 | altı | üst kenar sonu köşesi | 10.33 sn dönüş başladı (okuma 32), 82° / 395 ms, keskin köşe |
| 10.36 | 10.37 | Sol | 24 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.63 | 10.63 | Sol | 30 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.65 | 10.66 | Sol | 25 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.62 | 11.65 | Sol | 55 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.71 | 11.71 | Sol | 35 | üstü veya eşit | sol üst köşe (bitişten önce) | 11.71 sn dönüş başladı (okuma 35), 137° / 604 ms, keskin köşe |
| 11.74 | 11.74 | Sol | 54 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.20 | 12.21 | Sol | 19 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.23 | 12.24 | Sol | 10 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.84 | 12.84 | Sağ | 14 | altı | zikzak 3. köşe | 12.84 sn dönüş başladı (okuma 14), 90° / 436 ms, keskin köşe |
| 12.86 | 12.86 | Sağ | 36 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 13.16 | 13.17 | Sağ | 19 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.20 | 13.20 | Sağ | 42 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.74 | 13.74 | Sol | 10 | altı | zikzak 2. köşe | 13.74 sn dönüş başladı (okuma 10), 85° / 411 ms, keskin köşe |
| 13.76 | 13.76 | Sol | 24 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 14.04 | 14.04 | Sol | 55 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.08 | 14.09 | Sol | 23 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.42 | 14.45 | Sağ | 56 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 14.55 | 14.55 | Sağ | 21 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.90 | 14.90 | Sağ | 12 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.92 | 14.93 | Sağ | 8 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 15.39 | 15.44 | Sol | 10 | altı | zikzak girişi | 15.41 sn dönüş başladı (okuma 34), 49° / 304 ms, keskin köşe |
| 15.51 | 15.52 | Sol | 28 | altı | zikzak girişi | Yeni dönüş yok |
| 15.57 | 15.57 | Sağ | 73 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 15.61 | 15.63 | Sol | 8 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.66 | 15.67 | Sol | 34 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.72 | 15.89 | Sol | 48 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.73 | 15.90 | Sağ | 44 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.96 | 15.98 | Sağ | 70 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 16.19 | 16.22 | Sol | 16 | altı | zikzak girişi | 16.21 sn dönüş başladı (okuma 29), 84° / 448 ms, keskin köşe |
| 16.35 | 16.36 | Sol | 21 | altı | sol kenar köşesi | Yeni dönüş yok |
| 16.47 | 16.50 | Sol | 14 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 16.55 | 16.57 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.00 | 17.01 | Sol | 15 | altı | sol kenar köşesi | 17.01 sn dönüş başladı (okuma 15), 2° / 75 ms, keskin köşe |
| 17.08 | 17.08 | Sağ | 11 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.08 | 17.09 | Sol | 22 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.10 | 17.10 | Sağ | 24 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.14 | 17.16 | Sol | 17 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.21 | 17.29 | Sol | 10 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.93 | 17.93 | Sol | 36 | üstü veya eşit | yuvarlak kare 3. köşe | 17.93 sn dönüş başladı (okuma 36), 66° / 339 ms |
| 17.95 | 17.96 | Sol | 13 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.18 | 18.18 | Sol | 20 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.20 | 18.20 | Sol | 37 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.58 | 18.58 | Sol | 26 | altı | yuvarlak kare 2. köşe | 18.58 sn dönüş başladı (okuma 26), 95° / 501 ms |
| 18.61 | 18.62 | Sol | 13 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 18.68 | 18.68 | Sağ | 64 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 18.70 | 18.70 | Sol | 67 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 18.90 | 18.91 | Sol | 65 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.96 | 18.97 | Sol | 15 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 19.00 | 19.01 | Sol | 23 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 19.44 | 19.44 | Sol | 14 | altı | yuvarlak kare 1. köşe | 19.44 sn dönüş başladı (okuma 14), 93° / 519 ms |
| 19.47 | 19.47 | Sol | 37 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 19.63 | 19.63 | Sağ | 69 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 19.84 | 19.85 | Sol | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.88 | 19.89 | Sol | 25 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.31 | 20.31 | Sağ | 27 | altı | yuvarlak kare kavşağı (1. geçiş) | 20.31 sn dönüş başladı (okuma 27), 0° / 20 ms |
| 20.32 | 20.32 | Sol | 42 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 20.33 | 20.34 | Sağ | 15 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 20.35 | 20.35 | Sol | 44 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 20.94 | 20.94 | Sağ | 9 | altı | yuvarlak kare girişi | 20.94 sn dönüş başladı (okuma 9), 89° / 470 ms |
| 20.96 | 20.96 | Sağ | 25 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 21.30 | 21.30 | Sağ | 40 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.48 | 21.48 | Sol | 72 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 21.53 | 21.55 | Sol | 62 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 21.66 | 21.66 | Sol | 42 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 21.70 | 21.70 | Sol | 72 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 22.05 | 22.06 | Sol | 10 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.09 | 22.10 | Sol | 16 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.36 | 22.36 | Sol | 47 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.38 | 22.39 | Sol | 12 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.66 | 22.68 | Sol | 14 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.72 | 22.72 | Sol | 52 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 23.58 | 23.58 | Sol | 61 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 23.61 | 23.61 | Sol | 18 | altı | alt basamak | Yeni dönüş yok |
| 23.85 | 23.85 | Sol | 29 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 23.88 | 23.89 | Sol | 24 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 24.50 | 24.50 | Sağ | 65 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 24.80 | 24.80 | Sağ | 42 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 24.84 | 24.84 | Sağ | 62 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 25.11 | 25.13 | Sol | 13 | altı | sağ kare kavşağı (2. geçiş) | 25.13 sn dönüş başladı (okuma 13), 0° / 35 ms |
| 25.16 | 25.16 | Sağ | 37 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 25.16 | 25.16 | Sol | 23 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 25.18 | 25.20 | Sağ | 14 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 25.75 | 25.75 | Sol | 14 | altı | sağ kare 3. köşe | 25.75 sn dönüş başladı (okuma 14), 84° / 400 ms, keskin köşe |
| 25.77 | 25.77 | Sol | 22 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 26.05 | 26.05 | Sol | 40 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 26.08 | 26.09 | Sol | 9 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 26.49 | 26.49 | Sol | 38 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 26.52 | 26.52 | Sol | 49 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 26.81 | 26.81 | Sol | 44 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 26.84 | 26.84 | Sol | 46 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.26 | 27.26 | Sol | 29 | altı | sağ kare 1. köşe | 27.26 sn dönüş başladı (okuma 29), 86° / 427 ms, keskin köşe |
| 27.28 | 27.29 | Sol | 11 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 27.57 | 27.58 | Sol | 19 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 27.61 | 27.62 | Sol | 22 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 28.01 | 28.01 | Sağ | 21 | altı | sağ kare kavşağı (1. geçiş) | 28.01 sn dönüş başladı (okuma 21), 1° / 14 ms |
| 28.02 | 28.02 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 28.03 | 28.03 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 28.03 | 28.05 | Sol | 14 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 28.08 | 28.10 | Sol | 61 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 28.77 | 28.77 | Sol | 15 | altı | sağ kare girişi | 28.77 sn dönüş başladı (okuma 15), 75° / 346 ms, keskin köşe |
| 28.79 | 28.79 | Sol | 38 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 29.02 | 29.02 | Sol | 35 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 29.05 | 29.06 | Sol | 16 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 29.64 | 29.73 | Sol | 10 | altı | sağ alt yuvarlak köşe | 29.71 sn dönüş başladı (okuma 29), 23° / 210 ms |
| 29.85 | 29.85 | Sol | 24 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 30.39 | 30.39 | Sol | 27 | altı | sağ alt yuvarlak köşe | 30.39 sn dönüş başladı (okuma 27), 70° / 381 ms |
| 30.42 | 30.42 | Sol | 49 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 30.65 | 30.66 | Sol | 17 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 30.69 | 30.70 | Sol | 9 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 32.26 | 32.27 | Sol | 68 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 32.34 | 32.34 | Sol | 35 | üstü veya eşit | S viraj sonu | 32.34 sn dönüş başladı (okuma 35), 88° / 470 ms |
| 32.38 | 32.39 | Sol | 15 | altı | S viraj sonu | Yeni dönüş yok |
| 32.52 | 32.52 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 32.69 | 32.70 | Sol | 25 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 32.73 | 32.73 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 33.73 | 33.92 | Sol | 10 | altı | S viraj 2 | 33.80 sn dönüş başladı (okuma 34), 1° / 61 ms |
| 33.75 | 33.92 | Sağ | 14 | altı | S viraj 2 | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.9, 9 R90C 3.4, 8 R90C 4.0, 7 L90C 5.7, 6 GAP 6.4, 5 L90C 7.2, 4 L60S 8.0, 3 R60S 8.9, 2 R90S 9.6, 1 L90S 10.4, 34 L90S 11.8, 33 L45S 12.2, 32 R90S 13.0, 31 L90S 13.8, 30 R90S 14.7, 29 L45S 15.6, 28 L90S 16.4, 27 X 17.3, 26 L90C 17.3, 25 L90C 18.7, 24 L90C 19.5, 23 X 20.5, 22 R90C 21.0, 21 L90C 21.8, 20 L90C 22.3, 19 L90S 23.7, 18 R90S 24.6, 17 X 25.3, 16 L90S 25.8, 15 L90S 26.6, 14 L90S 27.4, 13 X 28.2, 12 L90S 28.9, 11 L90C 29.9

Gorseller:
- docs/analiz/pyb2_yay_64mm_v32_075_yagli_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-065-yagli-kosu1_kart.png
- docs/analiz/pyb2_yay_64mm_v32_075_yagli_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-065-yagli-kosu1_donusler.png
- docs/analiz/pyb2_yay_64mm_v32_075_yagli_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-065-yagli-kosu1_genel.png
- docs/analiz/pyb2_yay_64mm_v32_075_yagli_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-065-yagli-kosu1_yon.png
- docs/analiz/pyb2_yay_64mm_v32_075_yagli_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-065-yagli-kosu1_olay1.png
