# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test11

Kaynak: YOGUN bellek kaydi (1571 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 17.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 94, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 4.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 7088 / 14096 mm ilerledi).
Son durum: DUR. Donus 19 (kose 14, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 3), donuslerde toplam 7.2 sn. Ani teker komut degisimi 72 (4.1/sn).

## Kritik olaylar

### 1. TERS_DONUS + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (12.68 - 17.61 sn)
Yer: rota 5637 mm: onceki eleman 33 L45S (69 mm geride), sonraki 32 R90S (255 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -80 derece farkli
- robot SAG dondu (-97 derece, 505 ms); burada beklenen eleman 33 L45S (+44 derece)
- donusu tetikleyen okuma D/C/E/F = 86/80/0/28
- olaydan once cizgi: -62 ms robotun SAGINDA 12 mm, -48 ms robotun SAGINDA 12 mm, -36 ms robotun SAGINDA 10 mm, -24 ms robotun SAGINDA 8 mm, -12 ms robotun SAGINDA 13 mm
```
    -119 ms T        D/C/E/F  94   9  87  84  komut 1000/   0  yon   +232 rota   +226 hata   +6  rota  5587 mm
    -109 ms T        D/C/E/F  95  45  83  85  komut 1000/   0  yon   +233 rota   +225 hata   +8  rota  5591 mm
     -99 ms T        D/C/E/F  98  78  61  92  komut 1000/ 469  yon   +235 rota   +226 hata   +9  rota  5593 mm
     -86 ms T        D/C/E/F  96  83  27  87  komut 1000/ 491  yon   +236 rota   +226 hata  +10  rota  5596 mm
     -75 ms T        D/C/E/F  83  80   2  84  komut 1000/ 635  yon   +237 rota   +226 hata  +11  rota  5601 mm
     -62 ms T        D/C/E/F  89  85   0  88  komut 1000/ 799  yon   +237 rota   +226 hata  +11  rota  5606 mm
     -48 ms T        D/C/E/F  91  87   0  98  komut 1000/ 844  yon   +236 rota   +226 hata  +11  rota  5613 mm
     -36 ms T        D/C/E/F  88  83   0  96  komut 1000/ 930  yon   +236 rota   +225 hata  +10  rota  5618 mm
     -24 ms T        D/C/E/F  84  81   0  91  komut 1000/ 981  yon   +235 rota   +225 hata   +9  rota  5625 mm
     -12 ms T        D/C/E/F  83  81   0  67  komut 1000/ 947  yon   +234 rota   +225 hata   +8  rota  5631 mm
      +0 ms SAG_BAS  D/C/E/F  86  80   0  28  komut  920/-1000  yon   +233 rota   +225 hata   +7  rota  5637 mm
     +12 ms SAG      D/C/E/F  83  81   0   3  komut  920/-1000  yon   +232 rota   +225 hata   +6  rota  5646 mm
     +22 ms SAG      D/C/E/F  87  87   0   0  komut  920/-1000  yon   +231 rota   +225 hata   +6  rota  5650 mm
     +32 ms SAG      D/C/E/F  92  93   0   9  komut  920/-1000  yon   +231 rota   +225 hata   +5  rota  5655 mm
     +44 ms SAG      D/C/E/F  95  93   0  50  komut  920/   0  yon   +230 rota   +226 hata   +4  rota  5660 mm
     +54 ms SAG      D/C/E/F 100 100   1 100  komut  920/   0  yon   +229 rota   +226 hata   +4  rota  5662 mm
     +65 ms SAG      D/C/E/F 100 100  37  97  komut  920/   0  yon   +228 rota   +225 hata   +3  rota  5663 mm
     +77 ms SAG      D/C/E/F  91  97  78  93  komut  920/   0  yon   +228 rota   +225 hata   +2  rota  5720 mm
     +87 ms SAG      D/C/E/F  87  95  89  95  komut  920/   0  yon   +227 rota   +226 hata   +1  rota  5790 mm
     +97 ms SAG      D/C/E/F  99  98  95 100  komut  920/   0  yon   +226 rota   +225 hata   +0  rota  5818 mm
    +109 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +224 rota   +226 hata   -2  rota  5874 mm
    +119 ms SAG      D/C/E/F  85  96  98 100  komut  920/   0  yon   +223 rota   +226 hata   -3  rota  5890 mm
    +129 ms SAG      D/C/E/F  94  99  97  97  komut  920/   0  yon   +221 rota   +225 hata   -4  rota  5893 mm
    +142 ms SAG      D/C/E/F  98 100 100 100  komut  920/   0  yon   +220 rota   +224 hata   -5  rota  5896 mm
    +153 ms SAG      D/C/E/F  92  99  99  99  komut  920/   0  yon   +218 rota   +223 hata   -5  rota  5900 mm
    +163 ms SAG      D/C/E/F  92  96  95  99  komut  920/   0  yon   +216 rota   +222 hata   -6  rota  5903 mm
    +173 ms SAG      D/C/E/F 100  96  97 100  komut  920/   0  yon   +214 rota   +220 hata   -5  rota  5906 mm
    +183 ms SAG      D/C/E/F 100  94  99 100  komut  920/   0  yon   +212 rota   +217 hata   -5  rota  5910 mm
    +194 ms SAG      D/C/E/F 100  88  96 100  komut  920/   0  yon   +210 rota   +214 hata   -4  rota  5913 mm
    +207 ms SAG      D/C/E/F 100  87  96 100  komut  920/   0  yon   +207 rota   +209 hata   -2  rota  5917 mm
    +217 ms SAG      D/C/E/F  99  89  96 100  komut  920/   0  yon   +206 rota   +206 hata   -0  rota  5920 mm
    +228 ms SAG      D/C/E/F  96  91  99 100  komut  920/   0  yon   +203 rota   +206 hata   -3  rota  5920 mm
    +240 ms SAG      D/C/E/F  95  91 100 100  komut  920/   0  yon   +200 rota   +206 hata   -5  rota  5920 mm
    +251 ms SAG      D/C/E/F  96  92 100 100  komut  920/   0  yon   +198 rota   +200 hata   -2  rota  5923 mm
    +261 ms SAG      D/C/E/F  99  97 100  97  komut  920/   0  yon   +196 rota   +194 hata   +1  rota  5927 mm
    +271 ms SAG      D/C/E/F 100 100 100  96  komut  920/   0  yon   +193 rota   +193 hata   +1  rota  5928 mm
    +281 ms SAG      D/C/E/F 100 100 100  94  komut  920/   0  yon   +191 rota   +192 hata   -1  rota  5928 mm
    +291 ms SAG      D/C/E/F 100 100 100  90  komut  920/   0  yon   +188 rota   +191 hata   -2  rota  5929 mm
    +310 ms SAG      D/C/E/F 100  96  91  88  komut  920/   0  yon   +184 rota   +182 hata   +3  rota  5934 mm
    +320 ms SAG      D/C/E/F 100  91  90  90  komut  920/   0  yon   +182 rota   +178 hata   +3  rota  5936 mm
    +330 ms SAG      D/C/E/F  98  85  86  90  komut  920/   0  yon   +179 rota   +179 hata   +0  rota  5936 mm
    +343 ms SAG      D/C/E/F 100  81  85  91  komut  920/   0  yon   +176 rota   +176 hata   -0  rota  5937 mm
    +353 ms SAG      D/C/E/F 100  82  88 100  komut  920/   0  yon   +173 rota   +172 hata   +1  rota  5939 mm
    +363 ms SAG      D/C/E/F 100  88  93 100  komut  920/   0  yon   +170 rota   +167 hata   +4  rota  5942 mm
    +373 ms SAG      D/C/E/F 100  95 100 100  komut  920/   0  yon   +168 rota   +164 hata   +4  rota  5944 mm
    +383 ms SAG      D/C/E/F 100  96  96  97  komut  920/   0  yon   +166 rota   +164 hata   +2  rota  5944 mm
    +395 ms SAG      D/C/E/F 100  97  96  96  komut  920/   0  yon   +162 rota   +161 hata   +1  rota  5946 mm
    +405 ms SAG      D/C/E/F 100  97 100  91  komut  920/   0  yon   +160 rota   +157 hata   +4  rota  5949 mm
    +415 ms SAG      D/C/E/F 100  99 100  58  komut  920/   0  yon   +158 rota   +152 hata   +6  rota  5952 mm
    +425 ms SAG      D/C/E/F 100  98 100  17  komut  920/   0  yon   +155 rota   +149 hata   +7  rota  5955 mm
    +436 ms SAG      D/C/E/F 100 100 100   0  komut  920/   0  yon   +152 rota   +145 hata   +7  rota  5958 mm
    +447 ms SAG      D/C/E/F 100 100 100   2  komut  920/   0  yon   +150 rota   +142 hata   +8  rota  5961 mm
    +458 ms SAG      D/C/E/F 100 100 100  60  komut  920/   0  yon   +147 rota   +140 hata   +7  rota  5964 mm
    +468 ms SAG      D/C/E/F 100 100 100  86  komut  920/   0  yon   +144 rota   +138 hata   +6  rota  5967 mm
    +478 ms SAG      D/C/E/F 100 100  99  89  komut  920/   0  yon   +142 rota   +137 hata   +5  rota  5971 mm
    +490 ms SAG      D/C/E/F 100 100  86  91  komut  920/   0  yon   +140 rota   +136 hata   +3  rota  5974 mm
    +495 ms SAG      D/C/E/F 100 100  44  91  komut  920/   0  yon   +138 rota   +136 hata   +2  rota  5976 mm
    +505 ms SAG_BIT  D/C/E/F 100 100   8  93  komut    0/1000  yon   +135 rota   +136 hata   -1  rota  5981 mm
    +515 ms T        D/C/E/F 100  97   1  93  komut    0/1000  yon   +133 rota   +135 hata   -2  rota  5984 mm
    +525 ms T        D/C/E/F 100  98   4  91  komut    0/1000  yon   +131 rota   +135 hata   -4  rota  5987 mm
    +535 ms T        D/C/E/F  99  95  34  91  komut    0/1000  yon   +129 rota   +135 hata   -6  rota  5991 mm
    +545 ms T        D/C/E/F 100  92  70  90  komut    0/1000  yon   +127 rota   +135 hata   -8  rota  5994 mm
    +555 ms T        D/C/E/F 100  75  95  93  komut  540/1000  yon   +126 rota   +135 hata   -9  rota  5997 mm
    +565 ms T        D/C/E/F 100  50  97  97  komut  499/1000  yon   +125 rota   +135 hata  -10  rota  6001 mm
    +577 ms T        D/C/E/F  98  30  98  94  komut  753/1000  yon   +125 rota   +135 hata  -10  rota  6005 mm
    +589 ms T        D/C/E/F 100  16  93  82  komut  862/1000  yon   +125 rota   +135 hata  -10  rota  6010 mm
    +600 ms T        D/C/E/F  97  16  96  89  komut  904/1000  yon   +126 rota   +135 hata  -10  rota  6016 mm
    +612 ms T        D/C/E/F 100  20  97  94  komut  954/1000  yon   +127 rota   +136 hata   -9  rota  6020 mm
    +625 ms T        D/C/E/F  87  23  93  79  komut  930/1000  yon   +127 rota   +135 hata   -8  rota  6027 mm
    +637 ms T        D/C/E/F  76  28  84  81  komut 1000/ 960  yon   +128 rota   +135 hata   -7  rota  6033 mm
    +650 ms T        D/C/E/F  87  42  81  76  komut 1000/ 995  yon   +129 rota   +135 hata   -6  rota  6041 mm
    +661 ms T        D/C/E/F  86  52  81  83  komut 1000/ 938  yon   +130 rota   +135 hata   -6  rota  6048 mm
    +674 ms T        D/C/E/F 100  60  84  85  komut 1000/ 959  yon   +130 rota   +135 hata   -5  rota  6055 mm
    +687 ms T        D/C/E/F  98  66  79  83  komut 1000/ 942  yon   +131 rota   +135 hata   -5  rota  6064 mm
    +699 ms T        D/C/E/F  97  66  70  82  komut 1000/ 918  yon   +131 rota   +135 hata   -4  rota  6070 mm
    +709 ms T        D/C/E/F 100  69  65  80  komut 1000/ 928  yon   +131 rota   +136 hata   -4  rota  6076 mm
    +719 ms T        D/C/E/F 100  75  63  87  komut 1000/ 917  yon   +132 rota   +135 hata   -4  rota  6083 mm
    +729 ms T        D/C/E/F 100  84  67  92  komut 1000/ 912  yon   +132 rota   +135 hata   -4  rota  6090 mm
    +743 ms T        D/C/E/F 100  91  63  93  komut 1000/ 851  yon   +132 rota   +135 hata   -4  rota  6101 mm
    +755 ms T        D/C/E/F 100  92  56  92  komut 1000/ 857  yon   +132 rota   +135 hata   -3  rota  6109 mm
    +767 ms T        D/C/E/F  95  89  52  93  komut 1000/ 862  yon   +132 rota   +135 hata   -3  rota  6118 mm
    +779 ms SOL_BAS  D/C/E/F  14  71  55  98  komut -1000/ 920  yon   +132 rota   +135 hata   -3  rota  6125 mm
    +789 ms SOL      D/C/E/F   2  13  45  91  komut -1000/ 920  yon   +132 rota   +135 hata   -3  rota  6136 mm
    +800 ms SOL      D/C/E/F  28   0  45  87  komut -1000/ 920  yon   +132 rota   +135 hata   -3  rota  6142 mm
    +811 ms SOL      D/C/E/F 100  10  63  87  komut -1000/ 920  yon   +132 rota   +135 hata   -3  rota  6149 mm
    +821 ms SOL      D/C/E/F 100  69  86  89  komut    0/ 920  yon   +133 rota   +135 hata   -3  rota  6152 mm
    +831 ms SOL      D/C/E/F 100 100  93  95  komut    0/ 920  yon   +133 rota   +135 hata   -2  rota  6180 mm
    +843 ms SOL      D/C/E/F 100  98  86  85  komut    0/ 920  yon   +134 rota   +135 hata   -1  rota  6201 mm
    +853 ms SOL      D/C/E/F 100 100  80  88  komut    0/ 920  yon   +135 rota   +134 hata   +0  rota  6240 mm
    +863 ms SOL      D/C/E/F 100 100  89 100  komut    0/ 920  yon   +136 rota   +134 hata   +2  rota  6264 mm
    +874 ms SOL      D/C/E/F 100 100  97  97  komut    0/ 920  yon   +137 rota   +134 hata   +3  rota  6276 mm
    +884 ms SOL      D/C/E/F 100 100  91  92  komut    0/ 920  yon   +139 rota   +135 hata   +4  rota  6280 mm
    +894 ms SOL      D/C/E/F 100 100  95 100  komut    0/ 920  yon   +140 rota   +136 hata   +4  rota  6283 mm
    +904 ms SOL      D/C/E/F 100 100  96  99  komut    0/ 920  yon   +142 rota   +137 hata   +5  rota  6287 mm
    +915 ms SOL      D/C/E/F 100 100  98  94  komut    0/ 920  yon   +144 rota   +139 hata   +5  rota  6291 mm
    +926 ms SOL      D/C/E/F 100 100 100  90  komut    0/ 920  yon   +146 rota   +141 hata   +5  rota  6295 mm
    +938 ms SOL      D/C/E/F  96 100 100  93  komut    0/ 920  yon   +148 rota   +144 hata   +5  rota  6298 mm
    +949 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 920  yon   +151 rota   +149 hata   +2  rota  6304 mm
    +959 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 920  yon   +153 rota   +153 hata   +0  rota  6307 mm
    +969 ms SOL      D/C/E/F  92 100 100 100  komut    0/ 920  yon   +156 rota   +159 hata   -3  rota  6311 mm
    +980 ms SOL      D/C/E/F  96 100 100 100  komut    0/ 920  yon   +158 rota   +160 hata   -2  rota  6312 mm
    +990 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 920  yon   +160 rota   +159 hata   +1  rota  6312 mm
   +1000 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 920  yon   +163 rota   +162 hata   +1  rota  6313 mm
   +1010 ms SOL      D/C/E/F  98 100 100 100  komut    0/ 920  yon   +165 rota   +170 hata   -4  rota  6318 mm
   +1021 ms SOL      D/C/E/F  98 100 100 100  komut    0/ 920  yon   +168 rota   +174 hata   -6  rota  6320 mm
   +1031 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 920  yon   +170 rota   +172 hata   -2  rota  6320 mm
   +1042 ms SOL      D/C/E/F 100  99 100 100  komut    0/ 920  yon   +173 rota   +174 hata   -1  rota  6320 mm
   +1052 ms SOL      D/C/E/F 100  97 100 100  komut    0/ 920  yon   +176 rota   +174 hata   +1  rota  6320 mm
   +1062 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 920  yon   +178 rota   +174 hata   +4  rota  6320 mm
   +1072 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 920  yon   +180 rota   +179 hata   +1  rota  6323 mm
   +1082 ms SOL      D/C/E/F  95 100 100 100  komut    0/ 920  yon   +183 rota   +186 hata   -3  rota  6327 mm
   +1092 ms SOL      D/C/E/F  92 100 100 100  komut    0/ 920  yon   +186 rota   +188 hata   -3  rota  6328 mm
   +1102 ms SOL      D/C/E/F  97 100 100 100  komut    0/ 920  yon   +188 rota   +188 hata   -0  rota  6328 mm
   +1114 ms SOL      D/C/E/F  95 100 100 100  komut    0/ 920  yon   +191 rota   +194 hata   -3  rota  6332 mm
   +1124 ms SOL      D/C/E/F  91 100 100 100  komut    0/ 920  yon   +194 rota   +200 hata   -6  rota  6335 mm
   +1134 ms SOL      D/C/E/F  86  94 100 100  komut    0/ 920  yon   +197 rota   +201 hata   -4  rota  6336 mm
   +1146 ms SOL      D/C/E/F  65  90 100 100  komut    0/ 920  yon   +200 rota   +202 hata   -2  rota  6336 mm
   +1156 ms SOL      D/C/E/F  25  93 100 100  komut    0/ 920  yon   +203 rota   +204 hata   -1  rota  6338 mm
   +1166 ms SOL      D/C/E/F   4  92 100 100  komut    0/ 920  yon   +206 rota   +209 hata   -4  rota  6342 mm
   +1176 ms SOL      D/C/E/F  36  95 100 100  komut    0/ 920  yon   +209 rota   +214 hata   -5  rota  6345 mm
   +1195 ms SOL      D/C/E/F  36  95 100 100  komut    0/ 920  yon   +210 rota   +215 hata   -5  rota  6347 mm
   +1207 ms SOL      D/C/E/F  99  57 100 100  komut    0/ 920  yon   +217 rota   +222 hata   -5  rota  6356 mm
   +1217 ms SOL      D/C/E/F 100   9 100  96  komut    0/ 920  yon   +220 rota   +224 hata   -4  rota  6360 mm
   +1219 ms SOL      D/C/E/F 100   9 100  96  komut    0/ 920  yon   +220 rota   +224 hata   -4  rota  6360 mm
   +1229 ms SOL_BIT  D/C/E/F 100   0 100  95  komut 1000/   0  yon   +224 rota   +225 hata   -1  rota  6400 mm
   +1239 ms T        D/C/E/F 100  13 100  95  komut 1000/   0  yon   +226 rota   +225 hata   +1  rota  6424 mm
   +1252 ms T        D/C/E/F  97  56  92  95  komut 1000/   0  yon   +230 rota   +227 hata   +3  rota  6448 mm
   +1264 ms T        D/C/E/F  94  84  40  94  komut 1000/   0  yon   +233 rota   +225 hata   +7  rota  6489 mm
   +1274 ms T        D/C/E/F  95  84   2  96  komut 1000/ 260  yon   +234 rota   +226 hata   +8  rota  6491 mm
   +1287 ms T        D/C/E/F  95  90   1  98  komut 1000/ 374  yon   +236 rota   +226 hata  +10  rota  6495 mm
   +1299 ms T        D/C/E/F  97  91  18  95  komut 1000/ 685  yon   +237 rota   +226 hata  +11  rota  6499 mm
   +1309 ms T        D/C/E/F  84  87  37  99  komut 1000/ 888  yon   +237 rota   +225 hata  +11  rota  6504 mm
   +1322 ms T        D/C/E/F  94  86  46  96  komut 1000/ 979  yon   +237 rota   +225 hata  +11  rota  6508 mm
   +1334 ms T        D/C/E/F  94  90  57  99  komut  952/1000  yon   +236 rota   +225 hata  +11  rota  6514 mm
   +1347 ms T        D/C/E/F  86  86  62  92  komut  917/1000  yon   +235 rota   +225 hata  +10  rota  6520 mm
   +1360 ms T        D/C/E/F  92  88  60  90  komut  987/1000  yon   +235 rota   +225 hata   +9  rota  6529 mm
   +1372 ms T        D/C/E/F  88  90  66  96  komut  998/1000  yon   +234 rota   +225 hata   +9  rota  6535 mm
   +1384 ms T        D/C/E/F  82  89  80 100  komut  972/1000  yon   +234 rota   +225 hata   +9  rota  6544 mm
   +1395 ms T        D/C/E/F  87  96  96 100  komut  942/1000  yon   +234 rota   +225 hata   +8  rota  6550 mm
   +1408 ms T        D/C/E/F  94 100 100 100  komut 1000/ 993  yon   +234 rota   +225 hata   +8  rota  6556 mm
   +1419 ms T        D/C/E/F 100 100 100 100  komut 1000/ 975  yon   +234 rota   +225 hata   +8  rota  6564 mm
   +1431 ms T        D/C/E/F 100 100 100 100  komut 1000/ 944  yon   +234 rota   +225 hata   +9  rota  6572 mm
   +1443 ms T        D/C/E/F 100 100 100 100  komut 1000/ 941  yon   +234 rota   +225 hata   +9  rota  6579 mm
   +1455 ms T        D/C/E/F 100 100 100 100  komut 1000/ 963  yon   +234 rota   +225 hata   +9  rota  6589 mm
   +1468 ms T        D/C/E/F 100 100 100  55  komut 1000/ 853  yon   +235 rota   +225 hata   +9  rota  6596 mm
   +1473 ms SAG_BAS  D/C/E/F 100 100 100   2  komut  920/-1000  yon   +235 rota   +225 hata   +9  rota  6599 mm
   +1483 ms SAG      D/C/E/F 100 100 100   0  komut  920/-1000  yon   +235 rota   +226 hata   +9  rota  6608 mm
   +1493 ms SAG      D/C/E/F 100 100  97  25  komut  920/-1000  yon   +235 rota   +226 hata   +9  rota  6615 mm
   +1504 ms SAG      D/C/E/F 100 100  90  64  komut  920/-1000  yon   +235 rota   +226 hata   +9  rota  6622 mm
   +1514 ms SAG      D/C/E/F 100 100  93  75  komut  920/   0  yon   +235 rota   +226 hata   +9  rota  6625 mm
   +1524 ms SAG      D/C/E/F 100 100 100  85  komut  920/   0  yon   +235 rota   +226 hata   +9  rota  6628 mm
   +1534 ms SAG      D/C/E/F 100 100 100  86  komut  920/   0  yon   +235 rota   +226 hata   +9  rota  6631 mm
   +1545 ms SAG      D/C/E/F  92  89  98  80  komut  920/   0  yon   +234 rota   +226 hata   +8  rota  6634 mm
   +1557 ms SAG      D/C/E/F  97  91 100  97  komut  920/   0  yon   +234 rota   +226 hata   +7  rota  6637 mm
   +1568 ms SAG      D/C/E/F 100  91 100 100  komut  920/   0  yon   +233 rota   +226 hata   +7  rota  6641 mm
   +1578 ms SAG      D/C/E/F  96  87  96 100  komut  920/   0  yon   +232 rota   +226 hata   +6  rota  6644 mm
   +1589 ms SAG      D/C/E/F 100  93  99 100  komut  920/   0  yon   +231 rota   +226 hata   +5  rota  6648 mm
   +1600 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +230 rota   +226 hata   +4  rota  6651 mm
   +1610 ms SAG      D/C/E/F 100  96 100 100  komut  920/   0  yon   +229 rota   +226 hata   +3  rota  6654 mm
   +1620 ms SAG      D/C/E/F 100  91 100 100  komut  920/   0  yon   +228 rota   +227 hata   +2  rota  6658 mm
   +1630 ms SAG      D/C/E/F 100  98 100 100  komut  920/   0  yon   +227 rota   +226 hata   +1  rota  6661 mm
   +1642 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +225 rota   +226 hata   -1  rota  6665 mm
   +1652 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +224 rota   +226 hata   -2  rota  6669 mm
   +1662 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +222 rota   +225 hata   -3  rota  6671 mm
   +1673 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +220 rota   +224 hata   -4  rota  6676 mm
   +1683 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +218 rota   +223 hata   -4  rota  6679 mm
   +1693 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +217 rota   +221 hata   -4  rota  6682 mm
   +1703 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +214 rota   +219 hata   -4  rota  6685 mm
   +1714 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +212 rota   +217 hata   -4  rota  6688 mm
   +1724 ms SAG      D/C/E/F 100  97 100 100  komut  920/   0  yon   +210 rota   +214 hata   -3  rota  6691 mm
   +1734 ms SAG      D/C/E/F 100  97 100 100  komut  920/   0  yon   +208 rota   +210 hata   -1  rota  6695 mm
   +1745 ms SAG      D/C/E/F 100  97 100 100  komut  920/   0  yon   +206 rota   +205 hata   +1  rota  6698 mm
   +1755 ms SAG      D/C/E/F 100  98 100 100  komut  920/   0  yon   +204 rota   +201 hata   +3  rota  6701 mm
   +1766 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +201 rota   +197 hata   +4  rota  6703 mm
   +1776 ms SAG      D/C/E/F 100 100 100  95  komut  920/   0  yon   +199 rota   +195 hata   +3  rota  6704 mm
   +1786 ms SAG      D/C/E/F 100 100 100  93  komut  920/   0  yon   +197 rota   +195 hata   +1  rota  6704 mm
   +1797 ms SAG      D/C/E/F 100 100 100  94  komut  920/   0  yon   +194 rota   +196 hata   -2  rota  6704 mm
   +1808 ms SAG      D/C/E/F 100 100 100  96  komut  920/   0  yon   +192 rota   +196 hata   -5  rota  6704 mm
   +1819 ms SAG      D/C/E/F 100 100 100  95  komut  920/   0  yon   +189 rota   +196 hata   -7  rota  6704 mm
   +1830 ms SAG      D/C/E/F 100 100 100  95  komut  920/   0  yon   +186 rota   +190 hata   -4  rota  6707 mm
   +1840 ms SAG      D/C/E/F 100 100 100  94  komut  920/   0  yon   +184 rota   +185 hata   -1  rota  6710 mm
   +1852 ms SAG      D/C/E/F 100 100 100  95  komut  920/   0  yon   +181 rota   +181 hata   -0  rota  6712 mm
   +1862 ms SAG      D/C/E/F 100 100 100  95  komut  920/   0  yon   +179 rota   +182 hata   -3  rota  6712 mm
   +1873 ms SAG      D/C/E/F 100 100 100  92  komut  920/   0  yon   +176 rota   +182 hata   -6  rota  6712 mm
   +1884 ms SAG      D/C/E/F 100 100 100  91  komut  920/   0  yon   +173 rota   +176 hata   -3  rota  6715 mm
   +1895 ms SAG      D/C/E/F 100 100 100  92  komut  920/   0  yon   +171 rota   +170 hata   +0  rota  6718 mm
   +1906 ms SAG      D/C/E/F 100 100 100  91  komut  920/   0  yon   +168 rota   +167 hata   +1  rota  6720 mm
   +1916 ms SAG      D/C/E/F 100 100 100  90  komut  920/   0  yon   +166 rota   +167 hata   -1  rota  6720 mm
   +1926 ms SAG      D/C/E/F 100 100 100  91  komut  920/   0  yon   +163 rota   +167 hata   -4  rota  6720 mm
   +1937 ms SAG      D/C/E/F 100 100 100  92  komut  920/   0  yon   +161 rota   +162 hata   -1  rota  6723 mm
   +1949 ms SAG      D/C/E/F 100 100 100  90  komut  920/   0  yon   +158 rota   +154 hata   +4  rota  6728 mm
   +1960 ms SAG      D/C/E/F  97 100 100  88  komut  920/   0  yon   +155 rota   +151 hata   +5  rota  6731 mm
   +1971 ms SAG      D/C/E/F  93 100 100  85  komut  920/   0  yon   +153 rota   +147 hata   +6  rota  6734 mm
   +1981 ms SAG      D/C/E/F  94 100 100  83  komut  920/   0  yon   +150 rota   +144 hata   +7  rota  6737 mm
   +1991 ms SAG      D/C/E/F  97 100 100  83  komut  920/   0  yon   +148 rota   +142 hata   +6  rota  6740 mm
   +2001 ms SAG      D/C/E/F 100  94  97  83  komut  920/   0  yon   +146 rota   +139 hata   +6  rota  6743 mm
   +2012 ms SAG      D/C/E/F 100  91  97  83  komut  920/   0  yon   +143 rota   +138 hata   +5  rota  6746 mm
   +2023 ms SAG      D/C/E/F 100  89  98  84  komut  920/   0  yon   +141 rota   +137 hata   +3  rota  6750 mm
   +2033 ms SAG      D/C/E/F 100  88  98  74  komut  920/   0  yon   +138 rota   +136 hata   +2  rota  6753 mm
   +2044 ms SAG      D/C/E/F 100  85  97  36  komut  920/   0  yon   +136 rota   +136 hata   -0  rota  6756 mm
   +2054 ms SAG      D/C/E/F 100  84  96   6  komut  920/   0  yon   +133 rota   +136 hata   -3  rota  6759 mm
   +2066 ms SAG      D/C/E/F  97  86  94   8  komut  920/   0  yon   +130 rota   +135 hata   -5  rota  6762 mm
   +2085 ms SAG      D/C/E/F  97  86  94   8  komut  920/   0  yon   +129 rota   +135 hata   -6  rota  6763 mm
   +2095 ms SAG      D/C/E/F  87  87  87 100  komut  920/   0  yon   +123 rota   +135 hata  -12  rota  6771 mm
   +2105 ms SAG      D/C/E/F  87  87  75 100  komut  920/   0  yon   +121 rota   +135 hata  -14  rota  6775 mm
   +2113 ms SAG      D/C/E/F  87  86  36 100  komut  920/   0  yon   +119 rota   +136 hata  -17  rota  6778 mm
   +2125 ms SAG_BIT  D/C/E/F  89  87   5 100  komut    0/1000  yon   +116 rota   +135 hata  -19  rota  6781 mm
   +2136 ms T        D/C/E/F  89  85   0 100  komut    0/1000  yon   +114 rota   +135 hata  -22  rota  6784 mm
   +2146 ms T        D/C/E/F  93  85  10 100  komut    0/1000  yon   +111 rota   +135 hata  -24  rota  6788 mm
   +2156 ms T        D/C/E/F  94  78  61 100  komut    0/1000  yon   +109 rota   +135 hata  -26  rota  6793 mm
   +2166 ms T        D/C/E/F  94  48 100 100  komut  375/1000  yon   +108 rota   +135 hata  -27  rota  6796 mm
   +2177 ms T        D/C/E/F 100  20 100 100  komut  442/1000  yon   +107 rota   +135 hata  -28  rota  6800 mm
   +2189 ms T        D/C/E/F  98   4 100 100  komut  608/1000  yon   +106 rota   +135 hata  -29  rota  6804 mm
   +2201 ms T        D/C/E/F 100   1 100  90  komut  788/1000  yon   +106 rota   +135 hata  -29  rota  6809 mm
   +2211 ms T        D/C/E/F 100   1 100  93  komut  829/1000  yon   +107 rota   +135 hata  -28  rota  6814 mm
   +2222 ms T        D/C/E/F  99   1 100 100  komut  875/1000  yon   +108 rota   +135 hata  -28  rota  6819 mm
   +2233 ms T        D/C/E/F 100   1 100  95  komut  901/1000  yon   +109 rota   +135 hata  -27  rota  6825 mm
   +2243 ms T        D/C/E/F 100   1 100  81  komut  872/1000  yon   +109 rota   +135 hata  -26  rota  6829 mm
   +2254 ms T        D/C/E/F  91   1 100  91  komut  891/1000  yon   +110 rota   +135 hata  -25  rota  6836 mm
   +2266 ms T        D/C/E/F 100   1 100  90  komut  823/1000  yon   +111 rota   +135 hata  -24  rota  6841 mm
   +2278 ms T        D/C/E/F  89   0 100  85  komut  863/1000  yon   +112 rota   +135 hata  -23  rota  6850 mm
   +2288 ms T        D/C/E/F  84   0 100  84  komut  856/1000  yon   +113 rota   +135 hata  -23  rota  6856 mm
   +2298 ms T        D/C/E/F  89   1 100  89  komut  845/1000  yon   +113 rota   +135 hata  -22  rota  6861 mm
   +2309 ms T        D/C/E/F  88   1 100  91  komut  870/1000  yon   +114 rota   +135 hata  -21  rota  6867 mm
   +2322 ms T        D/C/E/F  84   0 100  78  komut  846/1000  yon   +115 rota   +135 hata  -20  rota  6874 mm
   +2335 ms T        D/C/E/F  81   0 100  79  komut  864/1000  yon   +116 rota   +135 hata  -19  rota  6882 mm
   +2347 ms T        D/C/E/F  85   0 100  80  komut  878/1000  yon   +117 rota   +135 hata  -18  rota  6889 mm
   +2359 ms T        D/C/E/F  88   0 100  79  komut  891/1000  yon   +118 rota   +135 hata  -17  rota  6897 mm
   +2370 ms T        D/C/E/F  85   0 100  82  komut  902/1000  yon   +119 rota   +135 hata  -17  rota  6903 mm
   +2382 ms T        D/C/E/F  84   2 100  80  komut  898/1000  yon   +120 rota   +135 hata  -16  rota  6912 mm
   +2392 ms T        D/C/E/F  84   6 100  93  komut  914/1000  yon   +121 rota   +135 hata  -15  rota  6919 mm
   +2404 ms T        D/C/E/F  86  10 100  90  komut  922/1000  yon   +122 rota   +135 hata  -14  rota  6928 mm
   +2416 ms T        D/C/E/F  86  14 100  90  komut  925/1000  yon   +123 rota   +135 hata  -13  rota  6936 mm
   +2427 ms T        D/C/E/F  88  23 100  91  komut  971/1000  yon   +123 rota   +135 hata  -12  rota  6943 mm
   +2440 ms T        D/C/E/F  90  43 100  95  komut 1000/ 983  yon   +124 rota   +135 hata  -11  rota  6952 mm
   +2452 ms T        D/C/E/F 100  53 100 100  komut 1000/ 977  yon   +125 rota   +135 hata  -10  rota  6961 mm
   +2465 ms T        D/C/E/F 100  59 100 100  komut 1000/ 970  yon   +126 rota   +135 hata   -9  rota  6970 mm
   +2477 ms T        D/C/E/F 100  38 100 100  komut  884/1000  yon   +127 rota   +135 hata   -9  rota  6979 mm
   +2490 ms T        D/C/E/F 100   2 100 100  komut  748/1000  yon   +127 rota   +135 hata   -8  rota  6989 mm
   +2502 ms T        D/C/E/F  98   7 100 100  komut  831/1000  yon   +128 rota   +135 hata   -7  rota  6998 mm
   +2513 ms T        D/C/E/F  65  47 100 100  komut 1000/ 966  yon   +128 rota   +135 hata   -7  rota  7007 mm
   +2521 ms SOL_BAS  D/C/E/F  24  89 100 100  komut -1000/ 920  yon   +129 rota   +135 hata   -6  rota  7011 mm
   +2532 ms SOL      D/C/E/F   0  96 100 100  komut -1000/ 920  yon   +129 rota   +135 hata   -6  rota  7018 mm
   +2543 ms SOL      D/C/E/F   0  90 100 100  komut -1000/ 920  yon   +130 rota   +135 hata   -5  rota  7025 mm
   +2553 ms SOL      D/C/E/F   2  85  93 100  komut -1000/ 920  yon   +130 rota   +135 hata   -4  rota  7033 mm
   +2563 ms SOL      D/C/E/F  16  93  94 100  komut    0/ 920  yon   +131 rota   +135 hata   -4  rota  7036 mm
   +2574 ms SOL      D/C/E/F  40 100  92  92  komut    0/ 920  yon   +132 rota   +135 hata   -3  rota  7040 mm
   +2585 ms SOL      D/C/E/F  66  94  96  88  komut    0/ 920  yon   +133 rota   +135 hata   -2  rota  7044 mm
   +2595 ms SOL      D/C/E/F 100  94 100 100  komut    0/ 920  yon   +134 rota   +135 hata   -1  rota  7047 mm
   +2607 ms SOL      D/C/E/F 100  93 100 100  komut    0/ 920  yon   +136 rota   +135 hata   +0  rota  7056 mm
   +2618 ms SOL      D/C/E/F 100  95  96 100  komut    0/ 920  yon   +137 rota   +136 hata   +2  rota  7065 mm
   +2628 ms SOL      D/C/E/F 100 100  89  96  komut    0/ 920  yon   +139 rota   +137 hata   +2  rota  7069 mm
   +2639 ms SOL      D/C/E/F 100 100  92  94  komut    0/ 920  yon   +141 rota   +137 hata   +3  rota  7073 mm
   +2650 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 920  yon   +143 rota   +139 hata   +4  rota  7077 mm
   +2660 ms SOL      D/C/E/F 100 100 100  94  komut    0/ 920  yon   +145 rota   +140 hata   +5  rota  7080 mm
   +2670 ms SOL      D/C/E/F  83 100 100 100  komut    0/ 920  yon   +147 rota   +142 hata   +5  rota  7085 mm
   +2680 ms SOL      D/C/E/F  50 100 100 100  komut    0/ 920  yon   +149 rota   +144 hata   +5  rota  7088 mm
   +2692 ms SOL      D/C/E/F  22 100 100 100  komut    0/ 920  yon   +151 rota   +146 hata   +5  rota  7091 mm
   +2702 ms SOL      D/C/E/F   4 100 100 100  komut    0/ 920  yon   +154 rota   +149 hata   +4  rota  7095 mm
   +2712 ms SOL      D/C/E/F  10  99  99 100  komut    0/ 920  yon   +156 rota   +152 hata   +3  rota  7099 mm
   +2724 ms SOL      D/C/E/F  11  90  88  99  komut    0/ 920  yon   +158 rota   +157 hata   +1  rota  7104 mm
   +2734 ms SOL      D/C/E/F  35  88  84  99  komut    0/ 920  yon   +161 rota   +160 hata   +0  rota  7108 mm
   +2746 ms SOL      D/C/E/F  73  91  99 100  komut    0/ 920  yon   +164 rota   +164 hata   -0  rota  7112 mm
   +2756 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 920  yon   +166 rota   +166 hata   -0  rota  7114 mm
   +2767 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 920  yon   +169 rota   +169 hata   -0  rota  7118 mm
   +2777 ms SOL      D/C/E/F 100  70 100 100  komut    0/ 920  yon   +171 rota   +170 hata   +1  rota  7120 mm
   +2785 ms SOL      D/C/E/F 100  37 100 100  komut    0/ 920  yon   +173 rota   +170 hata   +4  rota  7120 mm
   +2795 ms SOL_BIT  D/C/E/F 100  17 100 100  komut 1000/ 150  yon   +176 rota   +171 hata   +6  rota  7120 mm
   +2805 ms T        D/C/E/F 100  25 100 100  komut 1000/ 150  yon   +179 rota   +171 hata   +8  rota  7120 mm
   +2815 ms T        D/C/E/F 100  78 100 100  komut 1000/ 150  yon   +182 rota   +171 hata  +11  rota  7120 mm
   +2825 ms T        D/C/E/F 100 100  97 100  komut 1000/ 150  yon   +184 rota   +171 hata  +13  rota  7120 mm
   +2836 ms T        D/C/E/F 100 100  55 100  komut 1000/ 150  yon   +186 rota   +171 hata  +16  rota  7120 mm
   +2846 ms T        D/C/E/F  97 100  37 100  komut 1000/ 379  yon   +188 rota   +171 hata  +17  rota  7120 mm
   +2857 ms T        D/C/E/F 100 100  16 100  komut 1000/ 405  yon   +189 rota   +171 hata  +18  rota  7120 mm
   +2869 ms T        D/C/E/F 100 100   6 100  komut 1000/ 642  yon   +189 rota   +171 hata  +19  rota  7120 mm
   +2879 ms T        D/C/E/F 100 100  43 100  komut 1000/ 899  yon   +189 rota   +171 hata  +19  rota  7120 mm
   +2889 ms T        D/C/E/F 100 100  43  96  komut 1000/ 955  yon   +189 rota   +171 hata  +19  rota  7120 mm
   +2899 ms T        D/C/E/F 100 100  62  98  komut  913/1000  yon   +189 rota   +171 hata  +18  rota  7120 mm
   +2911 ms T        D/C/E/F 100 100  51  88  komut 1000/ 974  yon   +188 rota   +171 hata  +17  rota  7120 mm
   +2922 ms T        D/C/E/F 100 100  45  80  komut 1000/ 940  yon   +187 rota   +170 hata  +17  rota  7120 mm
   +2953 ms T        D/C/E/F  90  87  39  77  komut 1000/ 951  yon   +187 rota   +171 hata  +16  rota  7120 mm
   +2963 ms T        D/C/E/F  70  72  34  68  komut 1000/ 960  yon   +186 rota   +171 hata  +15  rota  7120 mm
   +2975 ms T        D/C/E/F  70  76  37  69  komut 1000/ 898  yon   +185 rota   +171 hata  +15  rota  7120 mm
   +2987 ms T        D/C/E/F  84  88  59  74  komut 1000/ 909  yon   +185 rota   +171 hata  +15  rota  7120 mm
   +2997 ms T        D/C/E/F  97 100  74  85  komut 1000/ 939  yon   +185 rota   +171 hata  +15  rota  7120 mm
   +3009 ms T        D/C/E/F 100 100  88 100  komut 1000/ 982  yon   +185 rota   +171 hata  +15  rota  7120 mm
   +3020 ms T        D/C/E/F  99  87  93 100  komut  982/1000  yon   +185 rota   +171 hata  +15  rota  7120 mm
   +3032 ms T        D/C/E/F  89  83  93 100  komut  970/1000  yon   +185 rota   +170 hata  +15  rota  7120 mm
   +3042 ms T        D/C/E/F  91  87  95 100  komut 1000/ 960  yon   +185 rota   +171 hata  +15  rota  7120 mm
   +3055 ms T        D/C/E/F  92  87  92 100  komut 1000/ 956  yon   +186 rota   +171 hata  +15  rota  7120 mm
   +3067 ms T        D/C/E/F  91  89  85 100  komut 1000/ 955  yon   +186 rota   +171 hata  +15  rota  7120 mm
   +3079 ms T        D/C/E/F  90  89  88  97  komut 1000/ 954  yon   +186 rota   +171 hata  +15  rota  7120 mm
   +3089 ms T        D/C/E/F  96  97 100  86  komut 1000/ 930  yon   +186 rota   +170 hata  +16  rota  7120 mm
   +3102 ms T        D/C/E/F 100  97 100  72  komut 1000/ 925  yon   +187 rota   +171 hata  +16  rota  7120 mm
   +3114 ms T        D/C/E/F 100  95 100  35  komut 1000/ 784  yon   +187 rota   +171 hata  +16  rota  7120 mm
   +3126 ms SAG_BAS  D/C/E/F  96  85  99  19  komut  920/-1000  yon   +187 rota   +171 hata  +17  rota  7120 mm
   +3136 ms SAG      D/C/E/F 100  88  98   5  komut  920/-1000  yon   +187 rota   +171 hata  +17  rota  7120 mm
   +3147 ms SAG      D/C/E/F  98  90  98   2  komut  920/-1000  yon   +188 rota   +171 hata  +17  rota  7120 mm
   +3157 ms SAG      D/C/E/F 100  92 100   4  komut  920/-1000  yon   +188 rota   +171 hata  +17  rota  7120 mm
   +3167 ms SAG      D/C/E/F 100  97 100   3  komut  920/   0  yon   +188 rota   +171 hata  +17  rota  7120 mm
   +3178 ms SAG      D/C/E/F 100 100 100   3  komut  920/   0  yon   +188 rota   +171 hata  +17  rota  7120 mm
   +3189 ms SAG      D/C/E/F 100 100 100   1  komut  920/   0  yon   +187 rota   +171 hata  +17  rota  7120 mm
   +3199 ms SAG      D/C/E/F 100 100 100   2  komut  920/   0  yon   +187 rota   +171 hata  +16  rota  7120 mm
   +3209 ms SAG      D/C/E/F 100 100 100   2  komut  920/   0  yon   +186 rota   +170 hata  +16  rota  7120 mm
   +3219 ms SAG      D/C/E/F 100 100 100   0  komut  920/   0  yon   +186 rota   +171 hata  +15  rota  7120 mm
   +3229 ms SAG      D/C/E/F 100  98  91   0  komut  920/   0  yon   +185 rota   +171 hata  +14  rota  7120 mm
   +3239 ms SAG      D/C/E/F  89  93  88   0  komut  920/   0  yon   +184 rota   +171 hata  +13  rota  7120 mm
   +3249 ms SAG      D/C/E/F  97  99  95   0  komut  920/   0  yon   +183 rota   +170 hata  +12  rota  7120 mm
   +3259 ms SAG      D/C/E/F 100 100 100   0  komut  920/   0  yon   +182 rota   +170 hata  +12  rota  7120 mm
   +3270 ms SAG      D/C/E/F  90  96  98   3  komut  920/   0  yon   +180 rota   +170 hata  +10  rota  7120 mm
   +3280 ms SAG      D/C/E/F 100  94  99  19  komut  920/   0  yon   +179 rota   +170 hata   +8  rota  7120 mm
   +3290 ms SAG      D/C/E/F 100  99 100  43  komut  920/   0  yon   +177 rota   +170 hata   +7  rota  7120 mm
   +3300 ms SAG      D/C/E/F 100  97 100  68  komut  920/   0  yon   +176 rota   +171 hata   +5  rota  7120 mm
   +3310 ms SAG      D/C/E/F 100  97  99  96  komut  920/   0  yon   +174 rota   +170 hata   +4  rota  7120 mm
   +3322 ms SAG      D/C/E/F 100 100 100 100  komut  920/   0  yon   +172 rota   +170 hata   +1  rota  7120 mm
   +3332 ms SAG      D/C/E/F 100 100  97 100  komut  920/   0  yon   +170 rota   +170 hata   -1  rota  7120 mm
   +3343 ms SAG      D/C/E/F 100 100  57 100  komut  920/   0  yon   +168 rota   +170 hata   -2  rota  7120 mm
   +3351 ms SAG      D/C/E/F 100 100  13 100  komut  920/   0  yon   +166 rota   +170 hata   -4  rota  7120 mm
   +3364 ms SAG_BIT  D/C/E/F  88 100   0 100  komut    0/1000  yon   +163 rota   +170 hata   -7  rota  7120 mm
   +3375 ms T        D/C/E/F   1 100   1 100  komut    0/1000  yon   +161 rota   +171 hata  -10  rota  7120 mm
   +3386 ms T        D/C/E/F   0 100  42 100  komut    0/1000  yon   +159 rota   +171 hata  -12  rota  7120 mm
   +3396 ms T        D/C/E/F   1  93 100  99  komut    0/1000  yon   +157 rota   +170 hata  -14  rota  7120 mm
   +3408 ms T        D/C/E/F  17  15 100 100  komut  260/1000  yon   +155 rota   +170 hata  -15  rota  7120 mm
   +3421 ms T        D/C/E/F  53   0 100  90  komut  379/1000  yon   +154 rota   +170 hata  -16  rota  7120 mm
   +3434 ms T        D/C/E/F 100   0 100  93  komut  726/1000  yon   +154 rota   +170 hata  -16  rota  7120 mm
   +3444 ms T        D/C/E/F 100   0 100  83  komut  834/1000  yon   +155 rota   +170 hata  -16  rota  7120 mm
   +3455 ms T        D/C/E/F 100   0 100  89  komut  897/1000  yon   +156 rota   +170 hata  -15  rota  7120 mm
   +3468 ms T        D/C/E/F 100   2 100  96  komut  975/1000  yon   +157 rota   +171 hata  -14  rota  7120 mm
   +3479 ms T        D/C/E/F 100  18 100 100  komut 1000/ 953  yon   +158 rota   +170 hata  -12  rota  7120 mm
   +3490 ms T        D/C/E/F 100  55 100 100  komut 1000/ 768  yon   +160 rota   +170 hata  -11  rota  7120 mm
   +3502 ms T        D/C/E/F 100  91 100 100  komut 1000/ 728  yon   +161 rota   +171 hata  -10  rota  7120 mm
   +3515 ms T        D/C/E/F 100 100 100 100  komut 1000/ 821  yon   +162 rota   +170 hata   -8  rota  7120 mm
   +3527 ms T        D/C/E/F  97 100 100 100  komut 1000/ 862  yon   +163 rota   +171 hata   -8  rota  7120 mm
   +3538 ms T        D/C/E/F  94 100 100 100  komut 1000/ 906  yon   +163 rota   +171 hata   -7  rota  7120 mm
   +3550 ms T        D/C/E/F  81  98 100  94  komut 1000/ 938  yon   +164 rota   +170 hata   -7  rota  7120 mm
   +3561 ms T        D/C/E/F  79  90  86  83  komut 1000/ 977  yon   +164 rota   +171 hata   -7  rota  7120 mm
   +3574 ms T        D/C/E/F  80  84  78  77  komut 1000/ 990  yon   +164 rota   +170 hata   -7  rota  7120 mm
   +3586 ms T        D/C/E/F 100  78  75  77  komut 1000/ 990  yon   +164 rota   +170 hata   -6  rota  7120 mm
   +3598 ms T        D/C/E/F 100  86  88  85  komut 1000/ 980  yon   +164 rota   +170 hata   -6  rota  7120 mm
   +3611 ms T        D/C/E/F 100 100 100  99  komut 1000/ 987  yon   +164 rota   +170 hata   -6  rota  7120 mm
   +3622 ms T        D/C/E/F 100 100 100 100  komut 1000/ 987  yon   +164 rota   +170 hata   -6  rota  7120 mm
   +3635 ms T        D/C/E/F 100 100 100 100  komut 1000/ 964  yon   +164 rota   +170 hata   -6  rota  7120 mm
   +3647 ms T        D/C/E/F  99 100 100 100  komut 1000/ 958  yon   +164 rota   +170 hata   -6  rota  7120 mm
   +3660 ms T        D/C/E/F 100 100 100  91  komut 1000/ 977  yon   +165 rota   +170 hata   -6  rota  7120 mm
   +3670 ms T        D/C/E/F 100 100 100  86  komut 1000/ 980  yon   +165 rota   +170 hata   -6  rota  7120 mm
   +3682 ms T        D/C/E/F 100 100 100  81  komut 1000/ 968  yon   +165 rota   +170 hata   -6  rota  7120 mm
   +3693 ms T        D/C/E/F 100 100 100  77  komut 1000/ 956  yon   +165 rota   +170 hata   -5  rota  7120 mm
   +3704 ms T        D/C/E/F 100 100  96  77  komut 1000/ 959  yon   +165 rota   +170 hata   -5  rota  7120 mm
   +3717 ms T        D/C/E/F 100 100  93  94  komut 1000/ 966  yon   +165 rota   +170 hata   -5  rota  7120 mm
   +3729 ms T        D/C/E/F 100 100  97 100  komut 1000/ 965  yon   +166 rota   +170 hata   -5  rota  7120 mm
   +3742 ms T        D/C/E/F 100 100  99 100  komut 1000/ 959  yon   +166 rota   +170 hata   -5  rota  7120 mm
   +3754 ms T        D/C/E/F 100 100 100 100  komut 1000/ 959  yon   +166 rota   +170 hata   -4  rota  7120 mm
   +3766 ms T        D/C/E/F 100 100 100 100  komut 1000/ 955  yon   +166 rota   +170 hata   -4  rota  7120 mm
   +3777 ms T        D/C/E/F 100 100 100 100  komut 1000/ 973  yon   +166 rota   +170 hata   -4  rota  7120 mm
   +3787 ms T        D/C/E/F 100 100 100  92  komut 1000/ 980  yon   +166 rota   +170 hata   -4  rota  7120 mm
   +3811 ms T        D/C/E/F  98 100 100  92  komut 1000/ 960  yon   +166 rota   +170 hata   -4  rota  7120 mm
   +3822 ms T        D/C/E/F  99 100 100  99  komut 1000/ 944  yon   +167 rota   +170 hata   -3  rota  7120 mm
   +3832 ms T        D/C/E/F  99 100 100  96  komut 1000/ 951  yon   +167 rota   +170 hata   -3  rota  7120 mm
   +3842 ms T        D/C/E/F  99 100 100  95  komut 1000/ 960  yon   +168 rota   +170 hata   -3  rota  7120 mm
   +3854 ms T        D/C/E/F 100  97  99  96  komut 1000/ 966  yon   +168 rota   +170 hata   -3  rota  7120 mm
   +3867 ms T        D/C/E/F  99  97  99  93  komut 1000/ 966  yon   +168 rota   +170 hata   -3  rota  7120 mm
   +3879 ms T        D/C/E/F 100  97 100  92  komut 1000/ 967  yon   +168 rota   +170 hata   -2  rota  7120 mm
   +3890 ms T        D/C/E/F 100  95 100  93  komut 1000/ 976  yon   +168 rota   +170 hata   -2  rota  7120 mm
   +3902 ms T        D/C/E/F  99  94  96  95  komut 1000/ 958  yon   +168 rota   +170 hata   -2  rota  7120 mm
   +3912 ms T        D/C/E/F  96  93  96  96  komut 1000/ 962  yon   +168 rota   +170 hata   -2  rota  7120 mm
   +3924 ms T        D/C/E/F  95  89  95  96  komut 1000/ 983  yon   +169 rota   +170 hata   -2  rota  7120 mm
   +3935 ms T        D/C/E/F  91  87  93  93  komut 1000/ 993  yon   +169 rota   +170 hata   -2  rota  7120 mm
   +3947 ms T        D/C/E/F  92  92  92  93  komut 1000/ 987  yon   +169 rota   +170 hata   -2  rota  7120 mm
   +3959 ms T        D/C/E/F  94  93  91  73  komut 1000/ 962  yon   +169 rota   +170 hata   -2  rota  7120 mm
   +3972 ms T        D/C/E/F  97  92  93  65  komut 1000/ 960  yon   +169 rota   +170 hata   -1  rota  7120 mm
   +3983 ms T        D/C/E/F  95  89  94  54  komut 1000/ 878  yon   +169 rota   +170 hata   -1  rota  7120 mm
   +3995 ms T        D/C/E/F  92  86  93  45  komut 1000/ 872  yon   +169 rota   +170 hata   -1  rota  7120 mm
   +4006 ms T        D/C/E/F  90  87  92  41  komut 1000/ 854  yon   +169 rota   +170 hata   -1  rota  7120 mm
   +4019 ms T        D/C/E/F  90  88  93  35  komut 1000/ 834  yon   +170 rota   +170 hata   -1  rota  7120 mm
   +4031 ms T        D/C/E/F  86  86  93  36  komut 1000/ 858  yon   +170 rota   +170 hata   -1  rota  7120 mm
   +4044 ms T        D/C/E/F  90  82  93  35  komut 1000/ 924  yon   +170 rota   +170 hata   -0  rota  7120 mm
   +4049 ms SAG_BAS  D/C/E/F  90  78  93  32  komut  920/-1000  yon   +170 rota   +170 hata   -0  rota  7120 mm
   +4059 ms SAG      D/C/E/F  88  77  90  33  komut  920/-1000  yon   +170 rota   +170 hata   -0  rota  7120 mm
   +4069 ms SAG      D/C/E/F  88  81  90  33  komut  920/-1000  yon   +170 rota   +170 hata   -0  rota  7120 mm
   +4079 ms SAG      D/C/E/F  91  82  92  32  komut  920/-1000  yon   +170 rota   +170 hata   -0  rota  7120 mm
   +4089 ms SAG      D/C/E/F 100  87  96  28  komut  920/-1000  yon   +170 rota   +171 hata   -1  rota  7120 mm
   +4101 ms SAG      D/C/E/F  96  92  95  26  komut  920/   0  yon   +170 rota   +170 hata   -1  rota  7120 mm
   +4112 ms SAG      D/C/E/F  91  89  93  21  komut  920/   0  yon   +169 rota   +171 hata   -1  rota  7120 mm
   +4122 ms SAG      D/C/E/F  88  88  95  15  komut  920/   0  yon   +169 rota   +170 hata   -2  rota  7120 mm
   +4132 ms SAG      D/C/E/F 100 100 100   5  komut  920/   0  yon   +168 rota   +170 hata   -3  rota  7120 mm
   +4145 ms SAG      D/C/E/F  94  92 100   0  komut  920/   0  yon   +167 rota   +171 hata   -4  rota  7120 mm
   +4157 ms SAG      D/C/E/F  86  90  96   0  komut  920/   0  yon   +165 rota   +171 hata   -5  rota  7120 mm
   +4167 ms SAG      D/C/E/F 100  97 100   0  komut  920/   0  yon   +164 rota   +171 hata   -7  rota  7120 mm
   +4177 ms SAG      D/C/E/F  99 100 100   0  komut  920/   0  yon   +163 rota   +170 hata   -8  rota  7120 mm
   +4188 ms SAG      D/C/E/F  92  98  96   0  komut  920/   0  yon   +161 rota   +171 hata  -10  rota  7120 mm
   +4198 ms SAG      D/C/E/F  91  98  94   0  komut  920/   0  yon   +160 rota   +170 hata  -11  rota  7120 mm
   +4209 ms SAG      D/C/E/F  98 100 100   0  komut  920/   0  yon   +158 rota   +170 hata  -13  rota  7120 mm
   +4221 ms SAG      D/C/E/F 100 100 100   0  komut  920/   0  yon   +155 rota   +170 hata  -15  rota  7120 mm
   +4231 ms SAG      D/C/E/F  99 100  96   0  komut  920/   0  yon   +154 rota   +170 hata  -17  rota  7120 mm
   +4243 ms SAG      D/C/E/F 100 100  53   0  komut  920/   0  yon   +151 rota   +170 hata  -20  rota  7120 mm
   +4254 ms SAG      D/C/E/F 100 100   8   0  komut  920/   0  yon   +148 rota   +172 hata  -24  rota  7123 mm
   +4265 ms SAG      D/C/E/F 100 100   0   0  komut  920/   0  yon   +146 rota   +174 hata  -28  rota  7126 mm
   +4276 ms SAG      D/C/E/F 100 100   0   0  komut  920/   0  yon   +143 rota   +175 hata  -31  rota  7128 mm
   +4286 ms SAG      D/C/E/F 100 100   0   0  komut  920/   0  yon   +141 rota   +172 hata  -31  rota  7128 mm
   +4296 ms SAG      D/C/E/F 100  78   0   0  komut  920/   0  yon   +139  (ROTADAN KOPUK)
   +4307 ms SAG      D/C/E/F 100  13   0   0  komut  920/   0  yon   +136  (ROTADAN KOPUK)
   +4317 ms SAG      D/C/E/F 100   0   0   0  komut  920/   0  yon   +133  (ROTADAN KOPUK)
   +4328 ms SAG      D/C/E/F 100   0   0   0  komut  920/   0  yon   +131  (ROTADAN KOPUK)
   +4339 ms SAG      D/C/E/F  61   0   0   0  komut  920/   0  yon   +128  (ROTADAN KOPUK)
   +4350 ms SAG      D/C/E/F   0   0   0   0  komut  920/   0  yon   +125  (ROTADAN KOPUK)
   +4361 ms SAG      D/C/E/F   0   0   0   0  komut  920/   0  yon   +123  (ROTADAN KOPUK)
   +4371 ms SAG      D/C/E/F   0   0   0   0  komut  920/   0  yon   +120  (ROTADAN KOPUK)
   +4381 ms SAG      D/C/E/F   0   0   0   0  komut  920/   0  yon   +118  (ROTADAN KOPUK)
   +4391 ms SAG      D/C/E/F   0   0   0   0  komut  920/   0  yon   +116  (ROTADAN KOPUK)
   +4400 ms SAG      D/C/E/F   0   0   0   0  komut  920/   0  yon   +114  (ROTADAN KOPUK)
   +4406 ms SAG_BIT  D/C/E/F   0   0   0   0  komut 1000/1000  yon   +112  (ROTADAN KOPUK)
   +4416 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +110  (ROTADAN KOPUK)
   +4426 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +108  (ROTADAN KOPUK)
   +4436 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +105  (ROTADAN KOPUK)
   +4447 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +103  (ROTADAN KOPUK)
   +4457 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +101  (ROTADAN KOPUK)
   +4467 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +99  (ROTADAN KOPUK)
   +4477 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +98  (ROTADAN KOPUK)
   +4487 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +97  (ROTADAN KOPUK)
   +4497 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +96  (ROTADAN KOPUK)
   +4507 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +95  (ROTADAN KOPUK)
   +4518 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4529 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4540 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4552 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4562 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4572 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4582 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4592 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4602 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4612 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +94  (ROTADAN KOPUK)
   +4622 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +95  (ROTADAN KOPUK)
   +4632 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +95  (ROTADAN KOPUK)
   +4643 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +95  (ROTADAN KOPUK)
   +4653 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +95  (ROTADAN KOPUK)
   +4664 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +96  (ROTADAN KOPUK)
   +4674 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +96  (ROTADAN KOPUK)
   +4684 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +96  (ROTADAN KOPUK)
   +4712 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +96  (ROTADAN KOPUK)
   +4724 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +97  (ROTADAN KOPUK)
   +4735 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +97  (ROTADAN KOPUK)
   +4746 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +97  (ROTADAN KOPUK)
   +4758 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +98  (ROTADAN KOPUK)
   +4771 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +98  (ROTADAN KOPUK)
   +4781 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +99  (ROTADAN KOPUK)
   +4792 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +99  (ROTADAN KOPUK)
   +4802 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +99  (ROTADAN KOPUK)
   +4812 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon    +99  (ROTADAN KOPUK)
   +4822 ms K        D/C/E/F   0   2   6  14  komut 1000/1000  yon    +99  (ROTADAN KOPUK)
   +4832 ms K        D/C/E/F   0   0   3  10  komut 1000/1000  yon    +99  (ROTADAN KOPUK)
   +4843 ms K        D/C/E/F   0   0   0   1  komut 1000/1000  yon   +100  (ROTADAN KOPUK)
   +4853 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +100  (ROTADAN KOPUK)
   +4864 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +101  (ROTADAN KOPUK)
   +4874 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   +101  (ROTADAN KOPUK)
   +4886 ms T        D/C/E/F   0   0   0   0  komut  729/1000  yon    +99  (ROTADAN KOPUK)
   +4898 ms T        D/C/E/F   0   0   0   0  komut  947/1000  yon    +98  (ROTADAN KOPUK)
   +4910 ms T        D/C/E/F   0   0   0   0  komut 1000/ 985  yon    +98  (ROTADAN KOPUK)
   +4921 ms T        D/C/E/F   0   0   0   0  komut 1000/ 920  yon    +98  (ROTADAN KOPUK)
   +4929 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon    +98  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  720 |  1.3 /  0.3 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  679 | 18.9 /  6.2 |  3.3 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  674 |  3.8 /  1.0 |  7.5 | 0 |  83% | 1
 2 R90S  ->  1 L90S  |  316 |  681 |  2.2 /  0.5 |  0.0 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  554 | 36.0 / 11.5 |  2.1 | 2 |  67% | 1
33 L45S  -> 32 R90S  |  324 |  404 |  8.0 /  2.5 | 20.0 | 0 |   9% | 1
32 R90S  -> 31 L90S  |  316 |  606 |  6.6 /  1.6 |  7.6 | 3 |  65% | 1
31 L90S  -> 30 R90S  |  316 |  525 | 10.7 /  2.3 |  7.8 | 3 |  91% | 1
30 R90S  -> 29 L45S  |  324 |  635 | 22.0 /  6.9 |  5.1 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.73 | SOL |  +74 |  346 | 10 L90C (-16) | kose | 17/38/93/88
  2.98 | SAG |  -68 |  401 | 9 R90C (-23) | kose | 96/93/94/30
  3.54 | SAG |  -70 |  373 | 8 R90C (-64) | kose | 91/91/70/9
  4.18 | SAG |  -33 |  283 | 8 R90C (+132) | kose | 91/93/91/20
  5.08 | SOL |  +76 |  359 | 7 L90C (-24) | kose | 32/36/85/88
  6.49 | SOL |  +74 |  344 | 5 L90C (-20) | kose | 33/27/99/100
  7.30 | SOL |  +59 |  319 | 4 L60S (-46) | kose | 5/24/79/89
  8.11 | SAG |  -52 |  375 | 3 R60S (-90) | kose | 93/100/100/26
  8.96 | SAG |  -85 |  469 | 2 R90S (+4) | kose | 92/97/23/20
  9.88 | SOL |  +97 |  477 | 1 L90S (-47) | kose | 0/87/46/94
 10.63 | SAG |  -25 |  252 | 1 L90S (+225) | ters_kipirti | 100/96/100/33
 11.53 | SOL |  +96 |  465 | 34 L90S (-16) | kose | 29/85/61/87
 12.29 | SOL |  +32 |  251 | 33 L45S (+28) | kose | 32/88/97/87
 12.68 | SAG |  -97 |  505 | 33 L45S (+129) | TERS | 86/80/0/28
 13.46 | SOL |  +91 |  450 | 32 R90S (+233) | TERS | 14/71/55/98
 14.15 | SAG | -119 |  652 | 30 R90S (-73) | kose | 100/100/100/2
 15.20 | SOL |  +48 |  274 | 29 L45S (-57) | kose | 24/89/100/100
 15.80 | SAG |  -24 |  238 | 29 L45S (+52) | ters_kipirti | 96/85/99/19
 16.73 | SAG |  -58 |  357 | 29 L45S (+52) | TERS | 90/78/93/32

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 19 tetik, 6 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.73 | Sol | 17 | 38 | Keskin | S viraj sonu |
| 2 | 2.98 | Sağ | 30 | 94 | Yay | S viraj 2 |
| 3 | 3.54 | Sağ | 9 | 70 | Yay | S viraj 1 |
| 4 | 4.18 | Sağ | 20 | 91 | Yay | S viraj 1 |
| 5 | 5.08 | Sol | 32 | 36 | Keskin | kesikli bölümün alt köşesi |
| 6 | 6.49 | Sol | 33 | 27 | Keskin | sağ üst yuvarlak köşe |
| 7 | 7.30 | Sol | 5 | 24 | Keskin | çapraz sonu |
| 8 | 8.11 | Sağ | 26 | 100 | Yay | çapraz başlangıcı |
| 9 | 8.96 | Sağ | 20 | 23 | Keskin | iç basamak |
| 10 | 9.88 | Sol | 0 | 87 | Yay | üst kenar sonu köşesi |
| 11 | 10.63 | Sağ | 33 | 100 | Yay | üst kenar sonu köşesi |
| 12 | 11.53 | Sol | 29 | 85 | Yay | sol üst köşe (bitişten önce) |
| 13 | 12.29 | Sol | 32 | 88 | Yay | zikzak çıkışı |
| 14 | 12.68 | Sağ | 28 | 0 | Keskin | zikzak çıkışı |
| 15 | 13.46 | Sol | 14 | 71 | Yay | zikzak 3. köşe |
| 16 | 14.15 | Sağ | 2 | 100 | Yay | zikzak 1. köşe |
| 17 | 15.20 | Sol | 24 | 89 | Yay | zikzak girişi |
| 18 | 15.80 | Sağ | 19 | 99 | Yay | zikzak girişi |
| 19 | 16.73 | Sağ | 32 | 93 | Yay | zikzak girişi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.04 | 0.10 | Sol | 67 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.07 | 0.10 | Sağ | 67 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.73 | 1.73 | Sol | 17 | altı | S viraj sonu | 1.73 sn dönüş başladı (okuma 17), 74° / 346 ms |
| 1.76 | 1.77 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.00 | 2.01 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.04 | 2.04 | Sol | 33 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.98 | 2.98 | Sağ | 30 | altı | S viraj 2 | 2.98 sn dönüş başladı (okuma 30), 68° / 401 ms |
| 3.01 | 3.02 | Sağ | 9 | altı | S viraj 2 | Yeni dönüş yok |
| 3.27 | 3.28 | Sağ | 22 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.32 | 3.33 | Sağ | 18 | altı | S viraj 1 | Yeni dönüş yok |
| 3.52 | 3.54 | Sağ | 9 | altı | S viraj 1 | 3.54 sn dönüş başladı (okuma 9), 70° / 373 ms |
| 3.57 | 3.58 | Sağ | 9 | altı | S viraj 1 | Yeni dönüş yok |
| 3.79 | 3.82 | Sağ | 17 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.87 | 3.88 | Sağ | 23 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.18 | 4.18 | Sağ | 20 | altı | S viraj 1 | 4.18 sn dönüş başladı (okuma 20), 33° / 283 ms |
| 4.23 | 4.36 | Sağ | 9 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.40 | 4.41 | Sağ | 27 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.55 | 4.55 | Sağ | 74 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 4.61 | 4.61 | Sağ | 73 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 5.08 | 5.11 | Sol | 9 | altı | kesikli bölümün alt köşesi | 5.08 sn dönüş başladı (okuma 32), 76° / 359 ms |
| 5.23 | 5.24 | Sağ | 17 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.36 | 5.36 | Sol | 62 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.39 | 5.40 | Sol | 24 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.43 | 5.43 | Sağ | 27 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.49 | 6.49 | Sol | 33 | altı | sağ üst yuvarlak köşe | 6.49 sn dönüş başladı (okuma 33), 74° / 344 ms |
| 6.53 | 6.54 | Sol | 25 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.69 | 6.69 | Sağ | 74 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.73 | 6.74 | Sol | 29 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.79 | 6.81 | Sol | 28 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.79 | 6.79 | Sağ | 74 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.98 | 6.98 | Sağ | 74 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 7.09 | 7.09 | Sağ | 73 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 7.24 | 7.26 | Sağ | 68 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.28 | 7.29 | Sol | 39 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.33 | 7.33 | Sol | 40 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.54 | 7.54 | Sol | 51 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.58 | 7.58 | Sol | 47 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.07 | 8.12 | Sağ | 13 | altı | çapraz başlangıcı | 8.11 sn dönüş başladı (okuma 26), 52° / 375 ms, keskin köşe |
| 8.24 | 8.26 | Sağ | 18 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.38 | 8.39 | Sağ | 26 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.44 | 8.45 | Sağ | 32 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.95 | 8.96 | Sağ | 20 | altı | iç basamak | 8.96 sn dönüş başladı (okuma 20), 85° / 469 ms, keskin köşe |
| 8.99 | 8.99 | Sağ | 53 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.32 | 9.33 | Sağ | 19 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.36 | 9.37 | Sağ | 26 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.54 | 9.54 | Sağ | 73 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 9.56 | 9.60 | Sağ | 69 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 9.88 | 9.88 | Sol | 56 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.91 | 9.91 | Sol | 36 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.30 | 10.33 | Sol | 11 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.50 | 10.51 | Sağ | 71 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.62 | 10.64 | Sağ | 14 | altı | üst kenar sonu köşesi | 10.63 sn dönüş başladı (okuma 33), 25° / 252 ms, keskin köşe |
| 10.71 | 10.73 | Sağ | 8 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.74 | 10.74 | Sol | 74 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.80 | 10.83 | Sağ | 13 | altı | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.53 | 11.53 | Sol | 29 | altı | sol üst köşe (bitişten önce) | 11.53 sn dönüş başladı (okuma 29), 96° / 465 ms, keskin köşe |
| 11.56 | 11.56 | Sol | 60 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.79 | 11.81 | Sağ | 72 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 11.93 | 11.93 | Sol | 25 | altı | zikzak çıkışı | Yeni dönüş yok |
| 11.95 | 11.95 | Sol | 46 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 12.26 | 12.30 | Sol | 12 | altı | zikzak çıkışı | 12.29 sn dönüş başladı (okuma 32), 32° / 251 ms, keskin köşe |
| 12.35 | 12.40 | Sol | 15 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.47 | 12.48 | Sol | 26 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.66 | 12.68 | Sağ | 28 | altı | zikzak çıkışı | 12.68 sn dönüş başladı (okuma 28), 97° / 505 ms, keskin köşe |
| 12.71 | 12.72 | Sağ | 9 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 13.09 | 13.10 | Sağ | 17 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.13 | 13.13 | Sağ | 60 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 13.46 | 13.46 | Sol | 14 | altı | zikzak 3. köşe | 13.46 sn dönüş başladı (okuma 14), 91° / 450 ms, keskin köşe |
| 13.48 | 13.48 | Sol | 28 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 13.82 | 13.83 | Sol | 25 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.85 | 13.87 | Sol | 36 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.14 | 14.14 | Sağ | 55 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.17 | 14.18 | Sağ | 25 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.71 | 14.72 | Sağ | 36 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.74 | 14.76 | Sağ | 8 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.19 | 15.20 | Sol | 24 | altı | zikzak girişi | 15.20 sn dönüş başladı (okuma 24), 48° / 274 ms, keskin köşe |
| 15.24 | 15.26 | Sol | 16 | altı | zikzak girişi | Yeni dönüş yok |
| 15.36 | 15.37 | Sol | 22 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.39 | 15.42 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.64 | 15.65 | Sol | 70 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.64 | 15.66 | Sağ | 68 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.78 | 15.80 | Sağ | 19 | altı | zikzak girişi | 15.80 sn dönüş başladı (okuma 19), 24° / 238 ms, keskin köşe |
| 15.96 | 15.98 | Sağ | 19 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 16.09 | 16.10 | Sol | 17 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 16.64 | 16.80 | Sağ | 15 | altı | zikzak girişi | 16.73 sn dönüş başladı (okuma 32), 58° / 357 ms, keskin köşe |
| 17.02 | 17.02 | Sol | 61 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 17.50 | 17.51 | Sağ | 10 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.0, 8 R90C 3.7, 7 L90C 5.1, 6 GAP 5.8, 5 L90C 6.5, 4 L60S 7.4, 3 R60S 8.3, 2 R90S 8.9, 1 L90S 10.0, 34 L90S 11.6, 33 L45S 12.2, 32 R90S 12.8, 31 L90S 13.6, 30 R90S 14.3, 29 L45S 15.3

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test11/2026-12-01-kuzeyking-yarisma-saha-gap-test11_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test11/2026-12-01-kuzeyking-yarisma-saha-gap-test11_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test11/2026-12-01-kuzeyking-yarisma-saha-gap-test11_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test11/2026-12-01-kuzeyking-yarisma-saha-gap-test11_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test11/2026-12-01-kuzeyking-yarisma-saha-gap-test11_olay1.png
