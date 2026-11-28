# Kosu analizi: 2026-11-26-pb-v26-test1

Kaynak: YOGUN bellek kaydi (2026 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 22.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 87, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 2.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 11248 / 14096 mm ilerledi).
Son durum: DUR. Donus 26 (kose 22, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 4, TERS 0), donuslerde toplam 8.3 sn. Ani teker komut degisimi 112 (5.1/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (20.27 - 21.90 sn)
Yer: rota 11240 mm: onceki eleman 19 L90S (312 mm geride), sonraki 18 R90S (28 mm ileride)
- 300 mm robot yolunda rota 8 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -133 ms robotun SAGINDA 22 mm, -121 ms robotun SAGINDA 34 mm
- olaydan onceki 11 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -111 ms T        D/C/E/F  93  90  87  87  komut 1000/ 940  yon   +720 rota   +721 hata   -1  rota 11182 mm
     -99 ms T        D/C/E/F  93  88  88  90  komut 1000/ 993  yon   +720 rota   +721 hata   -1  rota 11191 mm
     -88 ms T        D/C/E/F  90  87  85  86  komut 1000/ 946  yon   +721 rota   +721 hata   -1  rota 11200 mm
     -77 ms T        D/C/E/F  94  86  89  84  komut 1000/ 952  yon   +721 rota   +722 hata   -0  rota 11205 mm
     -65 ms T        D/C/E/F  94  84  90  88  komut 1000/ 980  yon   +722 rota   +722 hata   -0  rota 11217 mm
     -54 ms T        D/C/E/F  94  83  88  85  komut 1000/ 974  yon   +722 rota   +722 hata   +0  rota 11224 mm
     -43 ms T        D/C/E/F  93  83  87  88  komut 1000/ 959  yon   +722 rota   +722 hata   +0  rota 11233 mm
     -32 ms T        D/C/E/F  93  82  86  88  komut 1000/ 986  yon   +722 rota   +722 hata   +0  rota 11240 mm
     -22 ms T        D/C/E/F  93  82  87  88  komut 1000/ 997  yon   +722 rota   +722 hata   +0  rota 11240 mm
     -11 ms T        D/C/E/F  91  81  86  88  komut 1000/ 997  yon   +722 rota   +722 hata   +0  rota 11240 mm
      +0 ms T        D/C/E/F  91  77  85  88  komut  963/1000  yon   +722 rota   +722 hata   +0  rota 11240 mm
     +10 ms T        D/C/E/F  90  79  82  88  komut  993/1000  yon   +722 rota   +722 hata   +0  rota 11240 mm
     +23 ms T        D/C/E/F  88  79  82  88  komut  999/1000  yon   +722 rota   +722 hata   -0  rota 11240 mm
     +35 ms T        D/C/E/F  88  79  80  87  komut 1000/ 998  yon   +722 rota   +722 hata   -0  rota 11240 mm
     +47 ms T        D/C/E/F  92  79  81  87  komut  996/1000  yon   +722 rota   +722 hata   -0  rota 11240 mm
     +58 ms T        D/C/E/F  92  80  81  89  komut  995/1000  yon   +722 rota   +722 hata   -0  rota 11240 mm
     +69 ms T        D/C/E/F  90  78  80  86  komut  999/1000  yon   +722 rota   +722 hata   -0  rota 11240 mm
     +80 ms T        D/C/E/F  93  77  82  87  komut  995/1000  yon   +722 rota   +722 hata   -0  rota 11240 mm
     +91 ms T        D/C/E/F  91  80  81  88  komut  998/1000  yon   +722 rota   +722 hata   -0  rota 11240 mm
    +103 ms T        D/C/E/F  91  80  80  88  komut 1000/ 987  yon   +722 rota   +722 hata   -0  rota 11240 mm
    +115 ms T        D/C/E/F  92  82  81  88  komut 1000/ 991  yon   +722 rota   +722 hata   +0  rota 11240 mm
    +126 ms T        D/C/E/F  94  83  83  87  komut 1000/ 993  yon   +722 rota   +722 hata   +0  rota 11240 mm
    +137 ms T        D/C/E/F  94  85  83  89  komut 1000/ 987  yon   +722 rota   +723 hata   -0  rota 11248 mm
    +148 ms T        D/C/E/F  93  87  83  88  komut 1000/ 985  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +160 ms T        D/C/E/F  93  88  85  89  komut 1000/ 998  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +171 ms T        D/C/E/F  92  91  84  89  komut 1000/ 964  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +182 ms T        D/C/E/F  94  92  86  88  komut 1000/ 968  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +193 ms T        D/C/E/F  95  92  87  90  komut 1000/ 986  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +204 ms T        D/C/E/F  95  92  87  89  komut  984/1000  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +216 ms T        D/C/E/F  95  94  89  90  komut 1000/ 999  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +228 ms T        D/C/E/F  95  94  90  89  komut  996/1000  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +239 ms T        D/C/E/F  94  96  92  89  komut  994/1000  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +250 ms T        D/C/E/F  93  95  95  91  komut  992/1000  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +261 ms T        D/C/E/F  94  95  94  87  komut 1000/ 999  yon   +723 rota   +723 hata   -0  rota 11248 mm
    +272 ms T        D/C/E/F  94  95  94  90  komut  998/1000  yon   +723 rota   +723 hata   -0  rota 11248 mm
    +283 ms T        D/C/E/F  95  94  93  87  komut 1000/ 994  yon   +723 rota   +723 hata   -0  rota 11248 mm
    +294 ms T        D/C/E/F  95  93  94  88  komut 1000/ 984  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +304 ms T        D/C/E/F  95  92  94  87  komut 1000/ 993  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +315 ms T        D/C/E/F  94  93  94  89  komut 1000/ 997  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +326 ms T        D/C/E/F  92  92  93  90  komut 1000/ 993  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +356 ms T        D/C/E/F  93  90  93  89  komut 1000/ 998  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +363 ms SOL_BAS  D/C/E/F  20  86  90  35  komut -1000/1000  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +367 ms SOL_BIT  D/C/E/F  20  41  48   0  komut  960/ 960  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +379 ms K        D/C/E/F   0   0   0  21  komut  960/ 960  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +389 ms T        D/C/E/F  48  26  21  79  komut  943/1000  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +401 ms T        D/C/E/F  93  80  84  87  komut  892/1000  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +413 ms T        D/C/E/F  65  83  73  65  komut 1000/ 840  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +425 ms T        D/C/E/F  82  61  64  83  komut 1000/ 978  yon   +723 rota   +723 hata   +0  rota 11248 mm
    +435 ms T        D/C/E/F  92  79  85  84  komut 1000/ 973  yon   +723 rota   +723 hata   +1  rota 11248 mm
    +448 ms T        D/C/E/F  92  80  84  84  komut 1000/ 984  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +459 ms T        D/C/E/F  93  78  84  85  komut 1000/ 986  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +470 ms T        D/C/E/F  92  80  83  84  komut 1000/ 989  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +482 ms T        D/C/E/F  95  82  83  86  komut 1000/ 985  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +493 ms T        D/C/E/F  91  83  82  87  komut 1000/ 994  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +506 ms T        D/C/E/F  92  81  81  87  komut  991/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +517 ms T        D/C/E/F  94  83  81  87  komut  991/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +530 ms T        D/C/E/F  95  83  81  85  komut  988/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +543 ms T        D/C/E/F  97  84  83  88  komut  998/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +555 ms T        D/C/E/F  95  85  81  89  komut 1000/ 989  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +565 ms T        D/C/E/F  96  84  81  88  komut 1000/ 991  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +576 ms T        D/C/E/F  97  83  83  87  komut  999/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +588 ms T        D/C/E/F  95  83  84  88  komut 1000/ 996  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +601 ms T        D/C/E/F  95  84  84  89  komut 1000/ 989  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +613 ms T        D/C/E/F  95  87  82  89  komut  994/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +624 ms T        D/C/E/F  96  88  85  87  komut 1000/ 993  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +636 ms T        D/C/E/F  95  87  85  90  komut 1000/ 991  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +647 ms T        D/C/E/F  95  89  86  87  komut  999/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +658 ms T        D/C/E/F  91  90  87  89  komut 1000/ 998  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +670 ms T        D/C/E/F  93  91  87  88  komut 1000/ 996  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +682 ms T        D/C/E/F  92  90  90  88  komut  996/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +693 ms T        D/C/E/F  92  91  91  89  komut  986/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +704 ms T        D/C/E/F  92  92  92  87  komut  992/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +715 ms T        D/C/E/F  93  92  93  88  komut  995/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +725 ms T        D/C/E/F  93  90  95  86  komut 1000/ 998  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +738 ms T        D/C/E/F  94  91  94  88  komut  996/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +751 ms T        D/C/E/F  92  91  96  89  komut  994/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +762 ms T        D/C/E/F  91  92  95  87  komut  991/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +774 ms T        D/C/E/F  92  92  96  89  komut  994/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +786 ms T        D/C/E/F  93  92  95  87  komut 1000/ 999  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +796 ms T        D/C/E/F  94  94  94  89  komut 1000/ 988  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +808 ms T        D/C/E/F  94  93  95  89  komut 1000/ 986  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +819 ms T        D/C/E/F  95  92  96  89  komut 1000/ 977  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +831 ms T        D/C/E/F  94  92  95  89  komut 1000/ 989  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +843 ms T        D/C/E/F  94  91  96  90  komut 1000/ 991  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +854 ms T        D/C/E/F  93  91  94  90  komut 1000/ 992  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +865 ms T        D/C/E/F  93  89  94  89  komut 1000/ 997  yon   +724 rota   +723 hata   +2  rota 11248 mm
    +875 ms T        D/C/E/F  94  90  92  89  komut  994/1000  yon   +724 rota   +723 hata   +2  rota 11248 mm
    +887 ms T        D/C/E/F  94  86  91  90  komut  993/1000  yon   +724 rota   +723 hata   +2  rota 11248 mm
    +898 ms T        D/C/E/F  95  87  91  90  komut  991/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +908 ms T        D/C/E/F  95  85  88  90  komut  987/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +920 ms T        D/C/E/F  95  84  88  88  komut  995/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +932 ms T        D/C/E/F  95  84  86  89  komut 1000/ 999  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +944 ms T        D/C/E/F  95  83  83  89  komut 1000/ 999  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +956 ms T        D/C/E/F  95  83  85  87  komut 1000/ 998  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +968 ms T        D/C/E/F  95  82  83  87  komut 1000/ 990  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +980 ms T        D/C/E/F  94  82  84  88  komut 1000/ 997  yon   +724 rota   +723 hata   +1  rota 11248 mm
    +992 ms T        D/C/E/F  92  82  85  88  komut 1000/ 999  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1004 ms T        D/C/E/F  92  80  83  88  komut 1000/ 990  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1016 ms T        D/C/E/F  93  79  84  89  komut 1000/ 996  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1027 ms T        D/C/E/F  91  81  83  88  komut  999/1000  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1040 ms T        D/C/E/F  92  79  84  87  komut 1000/ 998  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1050 ms T        D/C/E/F  93  82  84  88  komut 1000/ 998  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1061 ms T        D/C/E/F  94  83  84  87  komut  994/1000  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1074 ms T        D/C/E/F  93  84  84  89  komut 1000/ 998  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1085 ms T        D/C/E/F  93  85  84  89  komut 1000/ 998  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1096 ms T        D/C/E/F  93  87  87  88  komut  996/1000  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1107 ms T        D/C/E/F  93  87  87  88  komut  992/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1119 ms T        D/C/E/F  94  88  88  87  komut 1000/ 998  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1132 ms T        D/C/E/F  94  91  91  87  komut 1000/ 994  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1142 ms T        D/C/E/F  95  91  91  87  komut 1000/ 999  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1162 ms T        D/C/E/F  93  91  91  88  komut 1000/ 999  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1173 ms T        D/C/E/F  93  92  94  88  komut 1000/ 999  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1185 ms T        D/C/E/F  94  95  95  89  komut 1000/ 999  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1198 ms T        D/C/E/F  95  96  97  87  komut  999/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1209 ms T        D/C/E/F  95  96  96  87  komut  997/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1219 ms T        D/C/E/F  95  95  97  88  komut  996/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1229 ms T        D/C/E/F  96  96  96  89  komut 1000/ 998  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1241 ms T        D/C/E/F  94  97  95  89  komut  996/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1252 ms T        D/C/E/F  94  95  96  87  komut  999/1000  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1263 ms T        D/C/E/F  96  96  96  90  komut 1000/ 991  yon   +724 rota   +723 hata   +1  rota 11248 mm
   +1273 ms T        D/C/E/F  95  96  94  88  komut 1000/ 994  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1284 ms T        D/C/E/F  97  94  95  90  komut  999/1000  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1295 ms T        D/C/E/F  97  92  94  86  komut 1000/ 988  yon   +724 rota   +723 hata   +2  rota 11248 mm
   +1305 ms T        D/C/E/F  94  90  93  89  komut 1000/ 988  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1316 ms T        D/C/E/F  95  89  93  87  komut 1000/ 997  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1328 ms T        D/C/E/F  95  87  95  88  komut  970/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1339 ms T        D/C/E/F  94  85  92  89  komut  962/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1351 ms T        D/C/E/F  94  83  91  89  komut  970/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1362 ms T        D/C/E/F  94  81  90  89  komut  951/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1372 ms T        D/C/E/F  93  81  87  87  komut  979/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1382 ms T        D/C/E/F  93  79  86  86  komut  975/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1394 ms T        D/C/E/F  94  78  86  87  komut  975/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1405 ms T        D/C/E/F  92  80  84  86  komut 1000/ 989  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1416 ms T        D/C/E/F  93  80  84  88  komut 1000/ 972  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1427 ms T        D/C/E/F  89  78  82  87  komut 1000/ 987  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1439 ms T        D/C/E/F  92  77  83  87  komut  971/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1450 ms T        D/C/E/F  94  78  82  87  komut  992/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1462 ms T        D/C/E/F  94  79  82  88  komut 1000/ 983  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1473 ms T        D/C/E/F  93  80  82  88  komut 1000/ 994  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1485 ms T        D/C/E/F  91  82  82  87  komut  954/1000  yon   +725 rota   +723 hata   +2  rota 11248 mm
   +1495 ms T        D/C/E/F  74  72  78  79  komut  843/1000  yon   +725 rota   +723 hata   +2  rota 11251 mm
   +1508 ms T        D/C/E/F  71  67  67  64  komut  788/1000  yon   +723 rota   +723 hata   +1  rota 11259 mm
   +1520 ms T        D/C/E/F  84  73  71  72  komut  783/1000  yon   +721 rota   +721 hata   +1  rota 11272 mm
   +1532 ms T        D/C/E/F  81  78  72  74  komut  776/1000  yon   +720 rota   +721 hata   -1  rota 11272 mm
   +1544 ms T        D/C/E/F  84  81  76  74  komut  880/1000  yon   +718 rota   +717 hata   +0  rota 11280 mm
   +1555 ms T        D/C/E/F  89  81  74  76  komut 1000/ 976  yon   +717 rota   +717 hata   -0  rota 11280 mm
   +1566 ms T        D/C/E/F  85  81  77  75  komut 1000/ 855  yon   +717 rota   +717 hata   -0  rota 11280 mm
   +1577 ms T        D/C/E/F  91  85  78  75  komut 1000/ 876  yon   +718 rota   +717 hata   +0  rota 11280 mm
   +1589 ms T        D/C/E/F  98  87  82  78  komut  987/1000  yon   +718 rota   +717 hata   +1  rota 11280 mm
   +1601 ms T        D/C/E/F  90  87  81  76  komut  924/1000  yon   +717 rota   +717 hata   -0  rota 11280 mm
   +1613 ms T        D/C/E/F  90  92  91  82  komut  751/1000  yon   +716 rota   +717 hata   -2  rota 11280 mm
   +1624 ms T        D/C/E/F  94  96  97 100  komut  616/1000  yon   +714 rota   +712 hata   +2  rota 11287 mm
   +1637 ms T        D/C/E/F  85  91  97 100  komut  503/1000  yon   +710 rota   +711 hata   -1  rota 11288 mm
   +1649 ms T        D/C/E/F  59  81  92 100  komut  400/1000  yon   +706 rota   +708 hata   -2  rota 11290 mm
   +1659 ms T        D/C/E/F  43  49  57  90  komut  400/1000  yon   +703 rota   +702 hata   +1  rota 11296 mm
   +1668 ms SOL_BAS  D/C/E/F  26  49  57  54  komut -1000/1000  yon   +700 rota   +701 hata   -0  rota 11296 mm
```

## Kavsaklar
- eleman 27 X, 13.9 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 16.4 sn: K algisi VAR, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  796 |  2.3 /  0.9 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  769 |  4.8 /  1.4 |  4.6 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  723 |  8.7 /  2.4 |  4.4 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  700 |  6.5 /  1.7 |  7.9 | 0 |  72% | 1
 1 L90S  -> 34 L90S  |  616 |  780 |  3.7 /  1.0 |  0.0 | 3 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  735 |  3.1 /  0.8 |  0.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  752 |  3.5 /  0.7 |  6.2 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  627 | 15.2 /  4.3 |  6.4 | 0 |  65% | 1
30 R90S  -> 29 L45S  |  324 |  712 |  3.4 /  0.9 |  0.0 | 4 | 100% | 0
28 L90S  -> 27 X     |  344 |  711 | 11.5 /  3.1 |  4.7 | 2 |  90% | 1
24 L90C  -> 23 X     |  280 |  748 |  5.7 /  1.7 |  0.0 | 1 |  89% | 0
23 X     -> 22 R90C  |  452 |  814 |  0.7 /  0.2 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  779 |  2.6 /  0.7 |  0.0 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  782 |  2.2 /  0.6 |  0.0 | 2 |  92% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.21 | SOL |  +83 |  387 | 10 L90C (-22) | kose | 33/14/84/81
  2.39 | SAG |  -89 |  410 | 9 R90C (-8) | kose | 92/91/66/0
  3.07 | SAG |  -80 |  357 | 8 R90C (+12) | kose | 90/83/59/27
  4.24 | SOL |  +74 |  329 | 7 L90C (-23) | kose | 31/40/88/84
  5.35 | SOL |  +77 |  421 | 5 L90C (-21) | kose | 0/52/90/85
  6.07 | SOL |  +51 |  261 | 4 L60S (-41) | kose | 3/41/70/87
  6.82 | SAG |  -52 |  278 | 3 R60S (-33) | kose | 92/64/48/23
  7.48 | SAG |  -94 |  426 | 2 R90S (-4) | kose | 92/87/50/6
  8.14 | SOL |  +87 |  370 | 1 L90S (-148) | kose | 1/42/85/83
  9.22 | SOL | +138 |  580 | 34 L90S (-53) | kose | 24/77/60/85
 10.21 | SAG |  -96 |  433 | 32 R90S (-26) | kose | 89/83/47/6
 10.96 | SOL |  +99 |  448 | 31 L90S (-56) | kose | 4/60/82/83
 11.66 | SAG | -107 |  457 | 30 R90S (-138) | kose | 89/87/42/2
 12.52 | SOL |  +38 |  202 | 29 L45S (-28) | kose | 22/41/82/89
 13.12 | SOL |  +99 |  446 | 28 L90S (-47) | kose | 0/79/85/85
 13.76 | SAG |   +0 |    6 | 28 L90S (+213) | ters_kipirti | 82/65/71/33
 14.29 | SOL |  +87 |  412 | 26 L90C (-19) | kose | 18/38/82/87
 14.98 | SOL |  +78 |  338 | 25 L90C (-1) | kose | 0/57/93/86
 15.66 | SOL |  +84 |  380 | 24 L90C (-33) | kose | 3/67/80/84
 16.82 | SAG |  -68 |  294 | 22 R90C (-9) | kose | 95/91/57/24
 17.42 | SOL |  +69 |  314 | 21 L90C (-20) | kose | 24/59/90/87
 17.96 | SOL |  +75 |  341 | 20 L90C (-40) | kose | 31/61/82/90
 18.99 | SOL |  +92 |  435 | 19 L90S (-53) | kose | 33/71/79/85
 20.11 | SOL |   +0 |   17 | 18 R90S (-124) | ters_kipirti | 26/92/92/86
 20.64 | SOL |   +0 |    4 | 18 R90S (-20) | ters_kipirti | 20/86/90/35
 21.94 | SOL |   -1 |    4 | 18 R90S (+28) | ters_kipirti | 26/49/57/54

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 26 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.21 | Sol | 33 | 14 | Keskin | S viraj sonu |
| 2 | 2.39 | Sağ | 0 | 66 | Yay | S viraj 2 |
| 3 | 3.07 | Sağ | 27 | 59 | Yay | S viraj 1 |
| 4 | 4.24 | Sol | 31 | 40 | Keskin | kesikli bölümün alt köşesi |
| 5 | 5.35 | Sol | 0 | 52 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.07 | Sol | 3 | 41 | Keskin | çapraz sonu |
| 7 | 6.82 | Sağ | 23 | 48 | Keskin | çapraz başlangıcı |
| 8 | 7.48 | Sağ | 6 | 50 | Yay | iç basamak |
| 9 | 8.14 | Sol | 1 | 42 | Keskin | üst kenar sonu köşesi |
| 10 | 9.22 | Sol | 24 | 77 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.21 | Sağ | 6 | 47 | Keskin | zikzak 3. köşe |
| 12 | 10.96 | Sol | 4 | 60 | Yay | zikzak 2. köşe |
| 13 | 11.66 | Sağ | 2 | 42 | Keskin | zikzak 1. köşe |
| 14 | 12.52 | Sol | 22 | 41 | Keskin | zikzak girişi |
| 15 | 13.12 | Sol | 0 | 79 | Yay | sol kenar köşesi |
| 16 | 13.76 | Sağ | 33 | 71 | Yay | sol kenar köşesi |
| 17 | 14.29 | Sol | 18 | 38 | Keskin | yuvarlak kare 3. köşe |
| 18 | 14.98 | Sol | 0 | 57 | Yay | yuvarlak kare 2. köşe |
| 19 | 15.66 | Sol | 3 | 67 | Yay | yuvarlak kare 1. köşe |
| 20 | 16.82 | Sağ | 24 | 57 | Yay | yuvarlak kare girişi |
| 21 | 17.42 | Sol | 24 | 59 | Yay | sol alt yuvarlak köşe 2 |
| 22 | 17.96 | Sol | 31 | 61 | Yay | sol alt yuvarlak köşe |
| 23 | 18.99 | Sol | 33 | 71 | Yay | alt basamak |
| 24 | 20.11 | Sol | 26 | 92 | Yay | kare çıkışı |
| 25 | 20.64 | Sol | 20 | 86 | Yay | kare çıkışı |
| 26 | 21.94 | Sol | 26 | 49 | Keskin | kare çıkışı |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.12 | Sağ | 65 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.11 | 0.12 | Sol | 70 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.14 | 1.14 | Sol | 64 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.18 | 1.18 | Sol | 46 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.18 | 1.19 | Sağ | 50 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.21 | 1.21 | Sol | 33 | altı | S viraj sonu | 1.21 sn dönüş başladı (okuma 33), 83° / 387 ms |
| 1.23 | 1.23 | Sağ | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.23 | 1.26 | Sol | 13 | altı | S viraj sonu | Yeni dönüş yok |
| 1.53 | 1.53 | Sol | 50 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.56 | 1.56 | Sol | 33 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.61 | 1.63 | Sol | 46 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.32 | 2.34 | Sağ | 65 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.38 | 2.38 | Sağ | 34 | altı | S viraj 2 | Yeni dönüş yok |
| 2.41 | 2.41 | Sağ | 56 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.44 | 2.45 | Sol | 65 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.72 | 2.72 | Sağ | 24 | altı | S viraj 1 | Yeni dönüş yok |
| 2.74 | 2.75 | Sağ | 10 | altı | S viraj 1 | Yeni dönüş yok |
| 3.02 | 3.04 | Sağ | 57 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.07 | 3.07 | Sağ | 27 | altı | S viraj 1 | 3.07 sn dönüş başladı (okuma 27), 80° / 357 ms |
| 3.10 | 3.10 | Sağ | 8 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.35 | 3.36 | Sağ | 15 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.38 | 3.38 | Sağ | 45 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.24 | 4.24 | Sol | 31 | altı | kesikli bölümün alt köşesi | 4.24 sn dönüş başladı (okuma 31), 74° / 329 ms |
| 4.26 | 4.27 | Sol | 16 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.50 | 4.51 | Sol | 27 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.53 | 4.54 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.35 | 5.35 | Sol | 45 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.36 | 5.38 | Sol | 16 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.68 | 5.70 | Sol | 36 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.72 | 5.74 | Sol | 16 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.06 | 6.06 | Sol | 38 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.09 | 6.10 | Sol | 10 | altı | çapraz sonu | Yeni dönüş yok |
| 6.24 | 6.25 | Sol | 16 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.28 | 6.29 | Sol | 24 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.82 | 6.82 | Sağ | 23 | altı | çapraz başlangıcı | 6.82 sn dönüş başladı (okuma 23), 52° / 278 ms, keskin köşe |
| 6.85 | 6.86 | Sağ | 34 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.99 | 7.00 | Sağ | 28 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.04 | 7.04 | Sağ | 41 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.47 | 7.47 | Sağ | 63 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.50 | 7.50 | Sağ | 55 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.83 | 7.83 | Sağ | 43 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.86 | 7.86 | Sağ | 54 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.09 | 8.11 | Sol | 72 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.14 | 8.14 | Sol | 52 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.16 | 8.16 | Sol | 51 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.44 | 8.45 | Sol | 20 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.46 | 8.47 | Sol | 15 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.16 | 9.19 | Sol | 61 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.22 | 9.22 | Sol | 24 | altı | sol üst köşe (bitişten önce) | 9.22 sn dönüş başladı (okuma 24), 138° / 580 ms, keskin köşe |
| 9.24 | 9.24 | Sol | 35 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.73 | 9.74 | Sol | 19 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.76 | 9.76 | Sol | 22 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.12 | 10.16 | Sağ | 59 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.23 | 10.23 | Sağ | 54 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.55 | 10.56 | Sağ | 17 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.59 | 10.60 | Sağ | 28 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.96 | 10.96 | Sol | 62 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 10.98 | 10.98 | Sol | 56 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.35 | 11.35 | Sol | 21 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.37 | 11.37 | Sol | 33 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.58 | 11.61 | Sağ | 65 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.65 | 11.65 | Sağ | 51 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.68 | 11.68 | Sağ | 48 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.04 | 12.05 | Sağ | 25 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.07 | 12.08 | Sağ | 15 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.20 | 12.20 | Sol | 71 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.39 | 12.45 | Sağ | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.39 | 12.45 | Sol | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.51 | 12.52 | Sol | 22 | altı | zikzak girişi | 12.52 sn dönüş başladı (okuma 22), 38° / 202 ms, keskin köşe |
| 12.57 | 12.61 | Sol | 12 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.67 | 12.67 | Sol | 24 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.07 | 13.08 | Sol | 67 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.11 | 13.11 | Sol | 42 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.13 | 13.13 | Sol | 27 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.49 | 13.49 | Sol | 56 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.53 | 13.53 | Sol | 61 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.76 | 13.79 | Sağ | 20 | altı | sol kenar köşesi | 13.76 sn dönüş başladı (okuma 33), 0° / 6 ms, keskin köşe |
| 13.77 | 13.77 | Sol | 25 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.79 | 13.79 | Sol | 28 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.28 | 14.29 | Sol | 18 | altı | yuvarlak kare 3. köşe | 14.29 sn dönüş başladı (okuma 18), 87° / 412 ms |
| 14.31 | 14.31 | Sol | 41 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.53 | 14.56 | Sağ | 60 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.63 | 14.64 | Sol | 16 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.66 | 14.66 | Sol | 50 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.90 | 14.93 | Sol | 69 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.98 | 14.98 | Sol | 41 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.00 | 15.01 | Sol | 11 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.04 | 15.04 | Sağ | 74 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.06 | 15.06 | Sol | 67 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.16 | 15.18 | Sol | 66 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.24 | 15.24 | Sol | 27 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.28 | 15.28 | Sol | 51 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.38 | 15.41 | Sağ | 66 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.45 | 15.56 | Sağ | 62 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.60 | 15.62 | Sol | 64 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.65 | 15.65 | Sol | 51 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.68 | 15.68 | Sol | 37 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.75 | 15.77 | Sağ | 63 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.97 | 15.97 | Sol | 47 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.99 | 15.99 | Sol | 32 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.35 | 16.36 | Sol | 11 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 16.36 | 16.36 | Sağ | 24 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 16.38 | 16.38 | Sağ | 43 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.38 | 16.38 | Sol | 63 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.76 | 16.78 | Sağ | 57 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.81 | 16.82 | Sağ | 24 | altı | yuvarlak kare girişi | 16.82 sn dönüş başladı (okuma 24), 68° / 294 ms |
| 16.85 | 16.86 | Sağ | 32 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.03 | 17.04 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.37 | 17.37 | Sol | 70 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.41 | 17.42 | Sol | 24 | altı | sol alt yuvarlak köşe 2 | 17.42 sn dönüş başladı (okuma 24), 69° / 314 ms |
| 17.44 | 17.45 | Sol | 16 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.66 | 17.67 | Sol | 25 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.70 | 17.70 | Sol | 29 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.96 | 17.96 | Sol | 31 | altı | sol alt yuvarlak köşe | 17.96 sn dönüş başladı (okuma 31), 75° / 341 ms |
| 18.00 | 18.01 | Sol | 23 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.21 | 18.23 | Sol | 14 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.27 | 18.27 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.99 | 18.99 | Sol | 33 | altı | alt basamak | 18.99 sn dönüş başladı (okuma 33), 92° / 435 ms, keskin köşe |
| 19.01 | 19.01 | Sol | 22 | altı | alt basamak | Yeni dönüş yok |
| 19.38 | 19.38 | Sol | 23 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.80 | 19.82 | Sağ | 55 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 20.11 | 20.11 | Sol | 26 | altı | kare çıkışı | 20.11 sn dönüş başladı (okuma 26), 0° / 17 ms, keskin köşe |
| 20.13 | 20.13 | Sağ | 15 | altı | kare çıkışı | Yeni dönüş yok |
| 20.15 | 20.15 | Sağ | 60 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.64 | 20.64 | Sağ | 35 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.64 | 20.64 | Sol | 20 | altı | kare çıkışı | 20.64 sn dönüş başladı (okuma 20), 0° / 4 ms, keskin köşe |
| 20.65 | 20.65 | Sağ | 21 | altı | kare çıkışı | Kavşak |
| 20.66 | 20.66 | Sol | 48 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.69 | 20.69 | Sağ | 65 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.69 | 20.69 | Sol | 65 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.77 | 21.78 | Sol | 71 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.78 | 21.82 | Sağ | 64 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.92 | 21.96 | Sol | 12 | altı | kare çıkışı | 21.94 sn dönüş başladı (okuma 26), 1° / 4 ms, keskin köşe |
| 21.94 | 21.95 | Sağ | 22 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.4, 8 R90C 3.0, 7 L90C 4.3, 6 GAP 4.8, 5 L90C 5.4, 4 L60S 6.1, 3 R60S 6.9, 2 R90S 7.5, 1 L90S 8.2, 34 L90S 9.3, 33 L45S 9.7, 32 R90S 10.3, 31 L90S 11.0, 30 R90S 11.8, 29 L45S 12.6, 28 L90S 13.2, 27 X 14.0, 26 L90C 14.3, 25 L90C 15.0, 24 L90C 15.7, 23 X 16.5, 22 R90C 16.8, 21 L90C 17.4, 20 L90C 18.1, 19 L90S 19.1, 18 R90S 21.8

Gorseller:
- docs/analiz/pb_v26_test1/2026-11-26-pb-v26-test1_kart.png
- docs/analiz/pb_v26_test1/2026-11-26-pb-v26-test1_donusler.png
- docs/analiz/pb_v26_test1/2026-11-26-pb-v26-test1_genel.png
- docs/analiz/pb_v26_test1/2026-11-26-pb-v26-test1_yon.png
- docs/analiz/pb_v26_test1/2026-11-26-pb-v26-test1_olay1.png
