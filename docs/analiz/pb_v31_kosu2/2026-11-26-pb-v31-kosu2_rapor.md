# Kosu analizi: 2026-11-26-pb-v31-kosu2

Kaynak: YOGUN bellek kaydi (2402 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 85 mm, ic +-12, dis +-36. Beyaz 89, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 5.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 12460 / 14096 mm ilerledi).
Son durum: DUR. Donus 40 (kose 30, duzlukte duzeltme 2, kavsakta 3, ters taraf kipirtisi 5, TERS 0), donuslerde toplam 8.6 sn. Ani teker komut degisimi 440 (15.9/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (25.51 - 27.24 sn)
Yer: rota 12224 mm: onceki eleman 16 L90S (320 mm geride), sonraki 14 L90S (248 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -92 ms robotun SOLUNDA 11 mm, -78 ms robotun SAGINDA 1 mm, -68 ms robotun SAGINDA 16 mm, -53 ms robotun SAGINDA 12 mm, -43 ms robotun SAGINDA 12 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -113 ms SOL      D/C/E/F 100  49  85  87  komut -560/1000  yon   +802 rota   +805 hata   -3  rota 12220 mm
    -102 ms SOL_BIT  D/C/E/F 100   2  87  86  komut 1000/ 550  yon   +806 rota   +806 hata   +0  rota 12224 mm
     -92 ms T        D/C/E/F  96  10  87  88  komut  675/1000  yon   +810 rota   +810 hata   +0  rota 12224 mm
     -78 ms T        D/C/E/F 100  64  85  81  komut  843/1000  yon   +814 rota   +809 hata   +6  rota 12224 mm
     -68 ms T        D/C/E/F  93  88  66  83  komut 1000/ 288  yon   +818 rota   +807 hata  +10  rota 12224 mm
     -53 ms T        D/C/E/F 100  93   0  88  komut 1000/  75  yon   +821 rota   +807 hata  +14  rota 12224 mm
     -43 ms T        D/C/E/F 100  93  30  89  komut 1000/ 282  yon   +824 rota   +807 hata  +16  rota 12224 mm
     -33 ms T        D/C/E/F 100  93  76  86  komut 1000/ 420  yon   +825 rota   +807 hata  +18  rota 12224 mm
     -23 ms T        D/C/E/F  96  93  96  95  komut  839/1000  yon   +826 rota   +807 hata  +19  rota 12224 mm
     -10 ms T        D/C/E/F  94  93  93  81  komut  839/1000  yon   +828 rota   +807 hata  +20  rota 12224 mm
      +0 ms T        D/C/E/F  93  94  97  45  komut 1000/ -41  yon   +828 rota   +807 hata  +21  rota 12224 mm
     +10 ms T        D/C/E/F  95  94  96  26  komut 1000/-641  yon   +829 rota   +807 hata  +22  rota 12224 mm
     +23 ms T        D/C/E/F  92  92  96  11  komut 1000/-1000  yon   +829 rota   +807 hata  +22  rota 12224 mm
     +36 ms T        D/C/E/F  93  92  94   3  komut 1000/-1000  yon   +829 rota   +807 hata  +21  rota 12224 mm
     +48 ms T        D/C/E/F  95  92  95   1  komut 1000/-1000  yon   +828 rota   +807 hata  +21  rota 12224 mm
     +62 ms T        D/C/E/F  96  94  95   1  komut 1000/-1000  yon   +827 rota   +808 hata  +20  rota 12224 mm
     +72 ms T        D/C/E/F  94  95  97   5  komut 1000/-1000  yon   +826 rota   +808 hata  +17  rota 12224 mm
     +85 ms T        D/C/E/F  96  94  96  14  komut 1000/-988  yon   +824 rota   +808 hata  +15  rota 12224 mm
     +95 ms T        D/C/E/F  94  95  98  32  komut 1000/-418  yon   +822 rota   +810 hata  +12  rota 12224 mm
    +105 ms T        D/C/E/F  98  95 100  52  komut 1000/ 230  yon   +820 rota   +808 hata  +12  rota 12224 mm
    +111 ms SAG_BAS  D/C/E/F  97  92  97  74  komut 1000/-1000  yon   +819 rota   +807 hata  +12  rota 12224 mm
    +124 ms SAG      D/C/E/F  97  93  99  92  komut 1000/   0  yon   +816 rota   +808 hata   +8  rota 12224 mm
    +136 ms SAG      D/C/E/F  97  91  96  90  komut 1000/   0  yon   +813 rota   +807 hata   +6  rota 12224 mm
    +148 ms SAG      D/C/E/F 100  92  84  96  komut 1000/   0  yon   +810 rota   +808 hata   +2  rota 12224 mm
    +160 ms SAG      D/C/E/F  97  89  51  87  komut 1000/   0  yon   +807 rota   +808 hata   -0  rota 12224 mm
    +167 ms SAG      D/C/E/F  97  89  17  95  komut 1000/   0  yon   +806 rota   +807 hata   -1  rota 12224 mm
    +178 ms SAG_BIT  D/C/E/F  98  88   0  91  komut  550/1000  yon   +803 rota   +808 hata   -5  rota 12224 mm
    +192 ms T        D/C/E/F  92  85   0  95  komut 1000/ 617  yon   +800 rota   +807 hata   -6  rota 12224 mm
    +202 ms T        D/C/E/F  99  85  27  95  komut 1000/ 698  yon   +799 rota   +807 hata   -8  rota 12224 mm
    +215 ms T        D/C/E/F  95  83  82  93  komut  505/1000  yon   +796 rota   +807 hata  -11  rota 12224 mm
    +225 ms T        D/C/E/F  92  72  81  80  komut  478/1000  yon   +795 rota   +807 hata  -13  rota 12224 mm
    +238 ms T        D/C/E/F  93   7  84  89  komut  249/1000  yon   +793 rota   +807 hata  -14  rota 12224 mm
    +251 ms T        D/C/E/F 100   0  87  89  komut  219/1000  yon   +791 rota   +807 hata  -16  rota 12224 mm
    +261 ms T        D/C/E/F  92   3  87  87  komut  362/1000  yon   +790 rota   +807 hata  -17  rota 12224 mm
    +271 ms T        D/C/E/F  40  21  88  87  komut -557/1000  yon   +790 rota   +807 hata  -17  rota 12224 mm
    +281 ms T        D/C/E/F   7  44  87  93  komut -1000/1000  yon   +790 rota   +807 hata  -18  rota 12224 mm
    +293 ms T        D/C/E/F   0  68  85  86  komut -1000/1000  yon   +790 rota   +807 hata  -17  rota 12224 mm
    +303 ms T        D/C/E/F   3  68  88  90  komut -1000/1000  yon   +790 rota   +807 hata  -16  rota 12224 mm
    +317 ms T        D/C/E/F  24  70  87  87  komut -1000/1000  yon   +792 rota   +807 hata  -15  rota 12224 mm
    +331 ms T        D/C/E/F  76  62  87  89  komut 1000/ 895  yon   +794 rota   +807 hata  -13  rota 12224 mm
    +345 ms T        D/C/E/F  93  37  87  86  komut  941/1000  yon   +796 rota   +808 hata  -11  rota 12224 mm
    +355 ms T        D/C/E/F  95  19  87  90  komut  887/1000  yon   +798 rota   +807 hata   -9  rota 12224 mm
    +365 ms T        D/C/E/F  94  16  88  83  komut  921/1000  yon   +800 rota   +808 hata   -7  rota 12224 mm
    +376 ms T        D/C/E/F 100  30  91  88  komut  954/1000  yon   +802 rota   +807 hata   -5  rota 12224 mm
    +386 ms T        D/C/E/F  92  54  88  84  komut 1000/ 712  yon   +804 rota   +808 hata   -4  rota 12224 mm
    +396 ms T        D/C/E/F  94  79  88  84  komut 1000/ 637  yon   +805 rota   +807 hata   -2  rota 12224 mm
    +406 ms T        D/C/E/F  87  87  86  80  komut 1000/ 627  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +416 ms T        D/C/E/F  88  86  87  82  komut 1000/ 627  yon   +808 rota   +807 hata   +0  rota 12224 mm
    +426 ms T        D/C/E/F  95  84  94  89  komut 1000/ 842  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +451 ms T        D/C/E/F  92  67  93  84  komut  767/1000  yon   +809 rota   +807 hata   +2  rota 12224 mm
    +464 ms T        D/C/E/F  98  77  97  89  komut  689/1000  yon   +809 rota   +807 hata   +1  rota 12224 mm
    +474 ms T        D/C/E/F  96  95  98  91  komut  934/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +484 ms T        D/C/E/F  95  95  96  87  komut 1000/ 984  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +494 ms T        D/C/E/F  96  96  95  87  komut 1000/ 918  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +504 ms T        D/C/E/F 100  97  96  86  komut 1000/ 902  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +518 ms T        D/C/E/F  97  96  96  88  komut 1000/ 953  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +528 ms T        D/C/E/F  97  97  96  87  komut 1000/ 992  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +538 ms T        D/C/E/F  97  96  96  89  komut  991/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +548 ms T        D/C/E/F  97  94  97  90  komut 1000/ 999  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +558 ms T        D/C/E/F  99  94  98  87  komut 1000/ 993  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +568 ms T        D/C/E/F  98  94  99  90  komut  986/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +581 ms T        D/C/E/F  97  91  98  87  komut  945/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +591 ms T        D/C/E/F  96  90  98  90  komut  995/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +601 ms T        D/C/E/F  99  88  95  85  komut 1000/ 961  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +611 ms T        D/C/E/F  98  86  95  83  komut  999/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +621 ms T        D/C/E/F  97  69  84  22  komut 1000/-1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +631 ms T        D/C/E/F  64  10  26   8  komut 1000/-1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +637 ms K        D/C/E/F   8   7   5  66  komut 1000/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +650 ms T        D/C/E/F   4  63  60  87  komut  954/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +660 ms T        D/C/E/F  50  83  87  87  komut  802/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +671 ms T        D/C/E/F  95  83  88  87  komut  770/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
    +681 ms T        D/C/E/F  95  82  87  85  komut  770/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
    +692 ms T        D/C/E/F  95  82  89  89  komut  770/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
    +705 ms T        D/C/E/F  97  84  90  89  komut  770/1000  yon   +806 rota   +807 hata   -1  rota 12224 mm
    +718 ms T        D/C/E/F  96  82  87  88  komut  809/1000  yon   +806 rota   +807 hata   -1  rota 12224 mm
    +728 ms T        D/C/E/F  96  83  86  89  komut  981/1000  yon   +806 rota   +807 hata   -1  rota 12224 mm
    +742 ms T        D/C/E/F  99  86  87  82  komut 1000/ 814  yon   +806 rota   +807 hata   -1  rota 12224 mm
    +755 ms T        D/C/E/F  97  87  87  83  komut 1000/ 770  yon   +806 rota   +807 hata   -1  rota 12224 mm
    +766 ms T        D/C/E/F  98  88  86  85  komut 1000/ 770  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +779 ms T        D/C/E/F  96  88  86  86  komut 1000/ 962  yon   +807 rota   +807 hata   -0  rota 12224 mm
    +789 ms T        D/C/E/F  94  87  86  89  komut  886/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
    +799 ms T        D/C/E/F  93  88  87  88  komut  897/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
    +812 ms T        D/C/E/F  95  89  87  88  komut  938/1000  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +822 ms T        D/C/E/F  94  90  85  85  komut  967/1000  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +833 ms T        D/C/E/F  96  92  87  85  komut  991/1000  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +843 ms T        D/C/E/F  97  94  88  86  komut 1000/ 992  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +853 ms T        D/C/E/F  98  96  88  86  komut 1000/ 936  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +863 ms T        D/C/E/F  98  97  90  88  komut 1000/ 954  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +876 ms T        D/C/E/F  97  95  91  87  komut  953/1000  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +886 ms T        D/C/E/F  96  95  90  87  komut 1000/ 993  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +899 ms T        D/C/E/F  96  94  92  86  komut 1000/ 977  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +909 ms T        D/C/E/F  97  95  94  87  komut  961/1000  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +919 ms T        D/C/E/F  98  94  94  85  komut  974/1000  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +929 ms T        D/C/E/F  96  94  95  85  komut 1000/ 975  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +939 ms T        D/C/E/F  98  95  94  85  komut 1000/ 948  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +950 ms T        D/C/E/F  97  93  96  83  komut 1000/ 962  yon   +807 rota   +807 hata   -1  rota 12224 mm
    +960 ms T        D/C/E/F  97  93  96  85  komut 1000/ 973  yon   +807 rota   +807 hata   -0  rota 12224 mm
    +971 ms T        D/C/E/F  96  95  97  87  komut 1000/ 972  yon   +807 rota   +807 hata   -0  rota 12224 mm
    +984 ms T        D/C/E/F  97  94  96  86  komut  986/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
    +994 ms T        D/C/E/F  95  94  95  86  komut  970/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1004 ms T        D/C/E/F  96  92  95  85  komut 1000/ 998  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1017 ms T        D/C/E/F  97  92  97  85  komut 1000/ 969  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1027 ms T        D/C/E/F  98  91  97  87  komut  992/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1038 ms T        D/C/E/F  97  89  94  86  komut  979/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1051 ms T        D/C/E/F  97  88  93  89  komut 1000/ 978  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1061 ms T        D/C/E/F  96  88  95  88  komut 1000/ 977  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1071 ms T        D/C/E/F  96  86  93  87  komut  976/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1081 ms T        D/C/E/F  96  86  92  87  komut  975/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1094 ms T        D/C/E/F  96  85  89  86  komut 1000/ 989  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1108 ms T        D/C/E/F  97  87  88  85  komut 1000/ 987  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1121 ms T        D/C/E/F  99  86  87  85  komut 1000/ 986  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1131 ms T        D/C/E/F  97  81  86  85  komut 1000/ 995  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1145 ms T        D/C/E/F  98  82  84  86  komut  967/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1155 ms T        D/C/E/F  94  83  85  87  komut 1000/ 985  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1169 ms T        D/C/E/F   0  54  81  34  komut   76/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1174 ms K        D/C/E/F   0  54  37   0  komut 1000/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1184 ms T        D/C/E/F  19   3   0  29  komut 1000/ 988  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1194 ms T        D/C/E/F  94   9  25  80  komut  977/1000  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1207 ms T        D/C/E/F  98  85  79  86  komut 1000/ 957  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1220 ms T        D/C/E/F  97  84  83  85  komut 1000/ 956  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1231 ms T        D/C/E/F  94  84  84  83  komut 1000/ 886  yon   +807 rota   +807 hata   -0  rota 12224 mm
   +1241 ms T        D/C/E/F  96  87  84  83  komut 1000/ 861  yon   +807 rota   +807 hata   +0  rota 12224 mm
   +1254 ms T        D/C/E/F  99  86  87  86  komut 1000/ 967  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1268 ms T        D/C/E/F  96  84  85  85  komut  935/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1278 ms T        D/C/E/F  98  86  85  86  komut  997/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1288 ms T        D/C/E/F  96  85  87  88  komut 1000/ 974  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1302 ms T        D/C/E/F  95  87  88  88  komut 1000/ 980  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1315 ms T        D/C/E/F  97  88  90  87  komut 1000/ 989  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1328 ms T        D/C/E/F  96  93  92  86  komut  995/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1341 ms T        D/C/E/F  97  90  93  87  komut  926/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1363 ms T        D/C/E/F  95  91  94  88  komut  988/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1374 ms T        D/C/E/F 100  90  96  86  komut 1000/ 969  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1388 ms T        D/C/E/F  99  92  96  82  komut 1000/ 963  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1401 ms T        D/C/E/F  97  93  97  90  komut 1000/ 987  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1413 ms T        D/C/E/F  97  92  96  83  komut 1000/ 983  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1423 ms T        D/C/E/F  96  93  96  89  komut 1000/ 999  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1436 ms T        D/C/E/F  94  92  96  88  komut 1000/ 992  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1446 ms T        D/C/E/F  97  94  96  85  komut  988/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1456 ms T        D/C/E/F  96  92  96  87  komut  982/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1467 ms T        D/C/E/F  97  93  96  85  komut 1000/ 968  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1477 ms T        D/C/E/F  98  90  96  87  komut 1000/ 971  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1487 ms T        D/C/E/F  98  90  96  87  komut  997/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1497 ms T        D/C/E/F  99  88  95  90  komut  979/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1511 ms T        D/C/E/F  98  89  93  88  komut 1000/ 978  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1521 ms T        D/C/E/F  97  85  93  85  komut 1000/ 967  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1534 ms T        D/C/E/F  99  85  93  87  komut  950/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1544 ms T        D/C/E/F  96  83  91  87  komut  931/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1555 ms T        D/C/E/F  94  85  90  87  komut  943/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1567 ms T        D/C/E/F  95  82  90  88  komut 1000/ 953  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1581 ms T        D/C/E/F  93  80  87  85  komut  997/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1591 ms T        D/C/E/F  74  79  87  63  komut 1000/ 677  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1597 ms K        D/C/E/F  10  51  80   5  komut 1000/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1610 ms T        D/C/E/F   0   1  24   0  komut 1000/ 986  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1620 ms T        D/C/E/F  42   2   0  46  komut 1000/ 926  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1630 ms T        D/C/E/F  92  51  21  84  komut 1000/ 934  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1640 ms T        D/C/E/F  93  80  85  88  komut  997/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1654 ms T        D/C/E/F  81  74  78  84  komut  777/1000  yon   +807 rota   +807 hata   +0  rota 12224 mm
   +1664 ms T        D/C/E/F  88  71  81  88  komut  779/1000  yon   +807 rota   +807 hata   +0  rota 12224 mm
   +1674 ms T        D/C/E/F  91  77  84  84  komut 1000/ 882  yon   +807 rota   +807 hata   +0  rota 12224 mm
   +1687 ms T        D/C/E/F  93  82  85  86  komut 1000/ 869  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1697 ms T        D/C/E/F  91  82  85  84  komut 1000/ 947  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1707 ms T        D/C/E/F  93  83  85  86  komut 1000/ 966  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1717 ms T        D/C/E/F  93  82  84  84  komut 1000/ 956  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1730 ms T        D/C/E/F  90  85  83  86  komut 1000/ 963  yon   +808 rota   +807 hata   +1  rota 12224 mm
   +1743 ms T        D/C/E/F  90  87  86  86  komut  986/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
   +1753 ms T        D/C/E/F  91  85  87  88  komut  950/1000  yon   +808 rota   +807 hata   +1  rota 12224 mm
   +1763 ms T        D/C/E/F  90  88  89  85  komut  947/1000  yon   +808 rota   +807 hata   +0  rota 12224 mm
   +1773 ms T        D/C/E/F  90  91  89  86  komut  932/1000  yon   +808 rota   +810 hata   -2  rota 12230 mm
```

## Kavsaklar
- eleman 27 X, 16.2 sn: K algisi yok, donus [('SAG', -33)], yon degisimi -38 -> ZIKZAKLA gecti (1 donus)
- eleman 23 X, 19.2 sn: K algisi VAR, donus -, yon degisimi +3 -> duz gecti
- eleman 17 X, 23.7 sn: K algisi VAR, donus -, yon degisimi +19 -> duz gecti
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  744 |  3.6 /  0.8 |  0.0 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  461 | 39.6 / 14.3 |  6.0 | 2 |  75% | 2
 4 L60S  ->  3 R60S  |  396 |  744 |  1.5 /  0.3 |  0.0 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  428 | 39.1 / 13.3 |  7.2 | 2 |  77% | 1
 1 L90S  -> 34 L90S  |  616 |  690 | 21.0 /  6.9 |  2.2 | 1 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  728 |  3.1 /  0.8 |  0.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  546 | 22.5 /  7.1 |  8.9 | 1 |  68% | 0
31 L90S  -> 30 R90S  |  316 |  462 | 16.6 /  4.9 |  0.0 | 0 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  426 | 50.2 / 16.8 |  5.8 | 1 |  81% | 1
28 L90S  -> 27 X     |  344 |  532 | 25.8 /  8.0 |  9.3 | 2 |  69% | 1
24 L90C  -> 23 X     |  280 |  633 |  7.2 /  2.8 |  8.9 | 0 | 100% | 0
23 X     -> 22 R90C  |  452 |  758 |  1.7 /  0.4 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  758 |  8.6 /  2.9 |  2.6 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  593 | 16.0 /  4.8 |  9.8 | 1 |  94% | 0
17 X     -> 16 L90S  |  292 |  750 |  6.2 /  2.2 |  6.3 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.45 | SOL |  +71 |  307 | 10 L90C (+20) | kose | 76/78/89/77
  2.68 | SAG |  -91 |  405 | 9 R90C (+2) | kose | 92/74/95/83
  3.51 | SAG |  -74 |  324 | 8 R90C (+28) | kose | 89/81/78/78
  4.03 | SOL |  +16 |   75 | 8 R90C (+238) | ters_kipirti | 86/95/89/85
  4.49 | SAG |  -15 |   76 | - | duzeltme | 95/98/92/69
  4.84 | SOL |  +46 |  200 | 7 L90C (-19) | kose | 72/82/87/90
  5.24 | SOL |  +58 |  241 | 7 L90C (+103) | kose | 74/82/85/84
  5.54 | SAG |  -34 |  246 | 6 GAP (-94) | duzeltme | 100/89/97/79
  6.47 | SOL |  +16 |   59 | 5 L90C (+62) | kose | 85/78/99/91
  6.82 | SOL |  +32 |  159 | 5 L90C (+128) | kose | 73/97/98/89
  7.29 | SOL |  +16 |   54 | 4 L60S (+42) | kose | 78/90/95/87
  7.92 | SAG |  -62 |  289 | 3 R60S (-6) | kose | 100/77/88/75
  8.42 | SOL |  +15 |   66 | 2 R90S (-137) | ters_kipirti | 84/80/86/89
  8.76 | SAG | -107 |  441 | 2 R90S (-20) | kose | 97/91/71/85
  9.40 | SOL |  +15 |   65 | 2 R90S (+216) | ters_kipirti | 92/86/86/85
  9.68 | SOL |  +70 |  316 | 1 L90S (+11) | kose | 73/68/89/83
 10.88 | SOL |  +87 |  356 | 34 L90S (-11) | kose | 99/83/91/83
 11.36 | SOL |  +16 |   56 | 33 L45S (+40) | kose | 88/94/97/85
 11.90 | SAG | -110 |  474 | 32 R90S (-12) | kose | 94/87/94/69
 12.70 | SOL |  +17 |   85 | 31 L90S (-9) | kose | 74/99/94/89
 13.02 | SOL |  +64 |  297 | 31 L90S (+32) | kose | 85/75/82/82
 14.36 | SAG |  -16 |   63 | 29 L45S (-122) | ters_kipirti | 79/77/85/72
 15.25 | SOL |  +15 |   75 | 29 L45S (+70) | kose | 87/88/85/86
 15.50 | SOL |  +51 |  244 | 28 L90S (+24) | kose | 75/90/88/82
 16.09 | SOL |  +14 |  113 | 27 X (-130) | kavsakta | 91/78/80/85
 16.31 | SAG |  -33 |  156 | 27 X (-44) | kavsakta | 97/94/92/70
 16.77 | SOL |  +16 |   77 | 27 X (+124) | kavsakta | 88/100/97/90
 17.11 | SOL |  +42 |  189 | 26 L90C (+32) | kose | 67/84/89/87
 17.79 | SOL |  +16 |   54 | 25 L90C (+31) | kose | 90/92/95/84
 18.18 | SOL |  +16 |   62 | 25 L90C (+116) | kose | 90/96/94/82
 18.63 | SOL |  +82 |  365 | 24 L90C (-6) | kose | 73/94/96/83
 19.89 | SAG |  -73 |  301 | 22 R90C (+9) | kose | 95/87/86/71
 20.50 | SOL |  +83 |  361 | 21 L90C (-5) | kose | 90/94/95/88
 21.16 | SOL |  +71 |  294 | 20 L90C (+19) | kose | 82/81/82/87
 22.18 | SOL |  +94 |  400 | 19 L90S (-24) | kose | 92/82/85/90
 22.91 | SAG |  -15 |   76 | 18 R90S (-3) | kose | 97/89/92/71
 23.19 | SAG |  -66 |  303 | 18 R90S (+28) | kose | 88/90/91/79
 24.32 | SOL |  +93 |  399 | 16 L90S (-20) | kose | 95/84/88/85
 25.03 | SOL |  +77 |  382 | 15 L90S (-5) | kose | 88/83/91/87
 25.62 | SAG |  -16 |   67 | 15 L90S (+72) | ters_kipirti | 97/92/97/74

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 40 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.45 | Sol | 76 | 78 | Yay | S viraj sonu |
| 2 | 2.68 | Sağ | 83 | 95 | Yay | S viraj 2 |
| 3 | 3.51 | Sağ | 78 | 78 | Yay | S viraj 1 |
| 4 | 4.03 | Sol | 86 | 95 | Yay | S viraj 1 |
| 5 | 4.49 | Sağ | 69 | 92 | Yay | kesikli bölümün alt köşesi |
| 6 | 4.84 | Sol | 72 | 82 | Yay | kesikli bölümün alt köşesi |
| 7 | 5.24 | Sol | 74 | 82 | Yay | kesikli bölümün alt köşesi |
| 8 | 5.54 | Sağ | 79 | 97 | Yay | kesikli bölüm |
| 9 | 6.47 | Sol | 85 | 78 | Yay | sağ üst yuvarlak köşe |
| 10 | 6.82 | Sol | 73 | 97 | Yay | sağ üst yuvarlak köşe |
| 11 | 7.29 | Sol | 78 | 90 | Yay | çapraz sonu |
| 12 | 7.92 | Sağ | 75 | 88 | Yay | çapraz başlangıcı |
| 13 | 8.42 | Sol | 84 | 80 | Yay | iç basamak |
| 14 | 8.76 | Sağ | 85 | 71 | Yay | iç basamak |
| 15 | 9.40 | Sol | 92 | 86 | Yay | iç basamak |
| 16 | 9.68 | Sol | 73 | 68 | Yay | üst kenar sonu köşesi |
| 17 | 10.88 | Sol | 99 | 83 | Yay | sol üst köşe (bitişten önce) |
| 18 | 11.36 | Sol | 88 | 94 | Yay | zikzak çıkışı |
| 19 | 11.90 | Sağ | 69 | 94 | Yay | zikzak 3. köşe |
| 20 | 12.70 | Sol | 74 | 99 | Yay | zikzak 2. köşe |
| 21 | 13.02 | Sol | 85 | 75 | Yay | zikzak 2. köşe |
| 22 | 14.36 | Sağ | 72 | 85 | Yay | zikzak girişi |
| 23 | 15.25 | Sol | 87 | 88 | Yay | zikzak girişi |
| 24 | 15.50 | Sol | 75 | 90 | Yay | sol kenar köşesi |
| 25 | 16.09 | Sol | 91 | 78 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 26 | 16.31 | Sağ | 70 | 92 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 27 | 16.77 | Sol | 88 | 100 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 28 | 17.11 | Sol | 67 | 84 | Yay | yuvarlak kare 3. köşe |
| 29 | 17.79 | Sol | 90 | 92 | Yay | yuvarlak kare 2. köşe |
| 30 | 18.18 | Sol | 90 | 96 | Yay | yuvarlak kare 2. köşe |
| 31 | 18.63 | Sol | 73 | 94 | Yay | yuvarlak kare 1. köşe |
| 32 | 19.89 | Sağ | 71 | 86 | Yay | yuvarlak kare girişi |
| 33 | 20.50 | Sol | 90 | 94 | Yay | sol alt yuvarlak köşe 2 |
| 34 | 21.16 | Sol | 82 | 81 | Yay | sol alt yuvarlak köşe |
| 35 | 22.18 | Sol | 92 | 82 | Yay | alt basamak |
| 36 | 22.91 | Sağ | 71 | 92 | Yay | kare çıkışı |
| 37 | 23.19 | Sağ | 79 | 91 | Yay | kare çıkışı |
| 38 | 24.32 | Sol | 95 | 84 | Yay | sağ kare 3. köşe |
| 39 | 25.03 | Sol | 88 | 83 | Yay | sağ kare 2. köşe |
| 40 | 25.62 | Sağ | 74 | 97 | Yay | sağ kare 2. köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.12 | Sağ | 63 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.07 | 0.12 | Sol | 67 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.33 | 1.34 | Sol | 62 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.36 | 1.37 | Sağ | 49 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.36 | 1.37 | Sol | 47 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.41 | 1.41 | Sol | 43 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.42 | 1.42 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.44 | 1.45 | Sol | 24 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.49 | 1.49 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.67 | 1.68 | Sol | 34 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.72 | 1.72 | Sol | 45 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.78 | 1.79 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.28 | 2.36 | Sağ | 57 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.63 | 2.65 | Sağ | 25 | altı | S viraj 2 | Yeni dönüş yok |
| 2.67 | 2.67 | Sağ | 47 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.79 | 2.80 | Sol | 67 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.02 | 3.02 | Sağ | 63 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.04 | 3.04 | Sağ | 22 | altı | S viraj 1 | Yeni dönüş yok |
| 3.34 | 3.36 | Sol | 67 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.47 | 3.47 | Sağ | 49 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.77 | 3.77 | Sağ | 72 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.79 | 3.80 | Sağ | 9 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.95 | 4.02 | Sol | 30 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 4.36 | 4.40 | Sağ | 14 | altı | S viraj 1 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.46 | 4.49 | Sağ | 8 | altı | kesikli bölümün alt köşesi | 4.49 sn dönüş başladı (okuma 69), 15° / 76 ms |
| 4.76 | 4.78 | Sol | 14 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.82 | 4.84 | Sol | 18 | altı | kesikli bölümün alt köşesi | 4.84 sn dönüş başladı (okuma 72), 46° / 200 ms |
| 4.91 | 4.95 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.00 | 5.02 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.18 | 5.19 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.23 | 5.24 | Sol | 27 | altı | kesikli bölümün alt köşesi | 5.24 sn dönüş başladı (okuma 74), 58° / 241 ms |
| 5.51 | 5.51 | Sağ | 34 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.54 | 5.54 | Sağ | 32 | altı | kesikli bölüm | Yeni dönüş yok |
| 6.23 | 6.27 | Sol | 16 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.32 | 6.39 | Sol | 11 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.44 | 6.46 | Sol | 11 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.75 | 6.76 | Sol | 15 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.79 | 6.88 | Sol | 14 | altı | sağ üst yuvarlak köşe | 6.82 sn dönüş başladı (okuma 73), 32° / 159 ms |
| 6.91 | 6.93 | Sol | 11 | altı | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 7.06 | 7.10 | Sağ | 58 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.18 | 7.19 | Sol | 24 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.27 | 7.28 | Sol | 15 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.89 | 7.89 | Sağ | 26 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.91 | 7.91 | Sağ | 35 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 8.12 | 8.14 | Sağ | 32 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.16 | 8.16 | Sağ | 33 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.31 | 8.33 | Sol | 11 | altı | iç basamak | Yeni dönüş yok |
| 8.39 | 8.41 | Sol | 17 | altı | iç basamak | Yeni dönüş yok |
| 8.72 | 8.72 | Sağ | 41 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.76 | 8.76 | Sağ | 60 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.13 | 9.13 | Sağ | 41 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.15 | 9.15 | Sağ | 70 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.29 | 9.33 | Sol | 12 | altı | iç basamak sonrası | Yeni dönüş yok |
| 9.37 | 9.39 | Sol | 12 | altı | iç basamak sonrası | Yeni dönüş yok |
| 9.64 | 9.64 | Sol | 53 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.67 | 9.68 | Sol | 26 | altı | üst kenar sonu köşesi | 9.68 sn dönüş başladı (okuma 73), 70° / 316 ms, keskin köşe |
| 9.90 | 9.91 | Sol | 21 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.11 | 10.19 | Sağ | 62 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.29 | 10.38 | Sağ | 49 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.78 | 10.78 | Sol | 67 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.83 | 10.83 | Sol | 22 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.86 | 10.86 | Sol | 67 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.18 | 11.19 | Sol | 67 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 11.28 | 11.29 | Sol | 29 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.34 | 11.36 | Sol | 22 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.88 | 11.88 | Sağ | 46 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.90 | 11.90 | Sağ | 69 | üstü veya eşit | zikzak 3. köşe | 11.90 sn dönüş başladı (okuma 69), 110° / 474 ms, keskin köşe |
| 12.30 | 12.32 | Sağ | 28 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 12.55 | 12.57 | Sol | 12 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.69 | 12.70 | Sol | 50 | üstü veya eşit | zikzak 2. köşe | 12.70 sn dönüş başladı (okuma 74), 17° / 85 ms, keskin köşe |
| 12.98 | 12.98 | Sol | 58 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.01 | 13.01 | Sol | 35 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.24 | 13.24 | Sol | 35 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.52 | 13.55 | Sağ | 13 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 13.60 | 13.67 | Sağ | 8 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 13.71 | 13.79 | Sağ | 12 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.85 | 13.86 | Sağ | 24 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.18 | 14.20 | Sağ | 25 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.20 | 14.20 | Sol | 73 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.23 | 14.30 | Sağ | 8 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.34 | 14.37 | Sağ | 20 | altı | zikzak girişi | 14.36 sn dönüş başladı (okuma 72), 16° / 63 ms, keskin köşe |
| 14.40 | 14.41 | Sağ | 71 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.53 | 14.55 | Sol | 14 | altı | zikzak girişi | Yeni dönüş yok |
| 14.57 | 14.57 | Sağ | 73 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.59 | 14.65 | Sağ | 64 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.64 | 14.68 | Sol | 12 | altı | zikzak girişi | Yeni dönüş yok |
| 14.68 | 14.70 | Sağ | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.74 | 14.76 | Sol | 22 | altı | zikzak girişi | Yeni dönüş yok |
| 14.84 | 14.84 | Sol | 74 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.12 | 15.14 | Sol | 24 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.23 | 15.24 | Sol | 23 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.31 | 15.36 | Sol | 61 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 15.47 | 15.48 | Sol | 8 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 15.65 | 15.70 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.03 | 16.03 | Sol | 31 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 16.06 | 16.08 | Sağ | 48 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 16.25 | 16.26 | Sağ | 20 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 16.28 | 16.36 | Sağ | 17 | altı | yuvarlak kare kavşağı (2. geçiş) | 16.31 sn dönüş başladı (okuma 70), 33° / 156 ms |
| 16.39 | 16.39 | Sağ | 35 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 16.62 | 16.64 | Sol | 47 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.75 | 16.77 | Sol | 9 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.93 | 16.99 | Sağ | 58 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 17.07 | 17.07 | Sol | 14 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.09 | 17.11 | Sol | 9 | altı | yuvarlak kare 3. köşe | 17.11 sn dönüş başladı (okuma 67), 42° / 189 ms |
| 17.19 | 17.21 | Sol | 26 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.25 | 17.27 | Sol | 27 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.55 | 17.57 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.61 | 17.73 | Sol | 8 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 17.76 | 17.79 | Sol | 11 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 17.92 | 17.95 | Sağ | 62 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.03 | 18.05 | Sol | 46 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.17 | 18.18 | Sol | 21 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.34 | 18.38 | Sağ | 66 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 18.60 | 18.63 | Sol | 17 | altı | yuvarlak kare 1. köşe | 18.63 sn dönüş başladı (okuma 73), 82° / 365 ms |
| 18.71 | 18.73 | Sağ | 61 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.93 | 18.93 | Sol | 15 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.95 | 18.95 | Sol | 35 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.35 | 19.35 | Sol | 43 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 19.36 | 19.36 | Sağ | 45 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 19.37 | 19.37 | Sol | 26 | altı | yuvarlak kare kavşağı (1. geçiş) sonrası | Kavşak |
| 19.38 | 19.38 | Sağ | 20 | altı | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 19.80 | 19.82 | Sağ | 58 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 19.84 | 19.85 | Sağ | 25 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 19.88 | 19.89 | Sağ | 36 | üstü veya eşit | yuvarlak kare girişi | 19.89 sn dönüş başladı (okuma 71), 73° / 301 ms |
| 20.11 | 20.12 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.15 | 20.15 | Sağ | 37 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.46 | 20.46 | Sol | 43 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 20.49 | 20.49 | Sol | 48 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 20.78 | 20.78 | Sol | 43 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.81 | 20.81 | Sol | 31 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.11 | 21.11 | Sol | 41 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.14 | 21.14 | Sol | 12 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.38 | 21.38 | Sol | 52 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.41 | 21.41 | Sol | 22 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.12 | 22.12 | Sol | 66 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 22.51 | 22.51 | Sol | 59 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.78 | 22.80 | Sağ | 15 | altı | kare çıkışı | Yeni dönüş yok |
| 22.88 | 22.91 | Sağ | 19 | altı | kare çıkışı | 22.91 sn dönüş başladı (okuma 71), 15° / 76 ms, keskin köşe |
| 23.03 | 23.07 | Sol | 60 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.15 | 23.15 | Sağ | 44 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.18 | 23.18 | Sağ | 44 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.41 | 23.41 | Sağ | 73 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.45 | 23.46 | Sağ | 25 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.66 | 23.71 | Sol | 13 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.75 | 23.76 | Sol | 21 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.76 | 23.76 | Sağ | 52 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.79 | 23.79 | Sağ | 47 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.28 | 24.28 | Sol | 22 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 24.30 | 24.30 | Sol | 50 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 24.65 | 24.65 | Sol | 19 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.68 | 24.68 | Sol | 49 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.92 | 24.99 | Sağ | 13 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 25.00 | 25.00 | Sol | 31 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 25.35 | 25.35 | Sol | 35 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.37 | 25.37 | Sol | 24 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.51 | 25.54 | Sağ | 11 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.60 | 25.62 | Sağ | 14 | altı | sağ kare 2. köşe | 25.62 sn dönüş başladı (okuma 74), 16° / 67 ms, keskin köşe |
| 25.78 | 25.78 | Sol | 40 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.83 | 25.83 | Sol | 24 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 26.13 | 26.15 | Sağ | 8 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Kavşak |
| 26.14 | 26.15 | Sol | 8 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Kavşak |
| 26.17 | 26.17 | Sol | 50 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 26.68 | 26.68 | Sağ | 34 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 26.70 | 26.70 | Sağ | 29 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 26.70 | 26.70 | Sol | 19 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.10 | 27.10 | Sağ | 63 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.10 | 27.11 | Sol | 10 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Kavşak |
| 27.13 | 27.13 | Sağ | 46 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.13 | 27.13 | Sol | 42 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.42 | 27.47 | Sağ | 10 | altı | sağ kare 1. köşe | Kavşak |
| 27.42 | 27.49 | Sol | 10 | altı | sağ kare 1. köşe | Kavşak |
| 27.53 | 27.58 | Sol | 10 | altı | sağ kare 1. köşe | Kavşak |
| 27.55 | 27.60 | Sağ | 8 | altı | sağ kare 1. köşe | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.5, 8 R90C 3.2, 7 L90C 4.9, 6 GAP 5.8, 5 L90C 6.4, 4 L60S 7.0, 3 R60S 7.9, 2 R90S 8.8, 1 L90S 9.7, 34 L90S 10.9, 33 L45S 11.3, 32 R90S 12.0, 31 L90S 12.7, 30 R90S 13.7, 29 L45S 14.8, 28 L90S 15.3, 27 X 16.5, 26 L90C 17.0, 25 L90C 17.8, 24 L90C 18.6, 23 X 19.3, 22 R90C 19.9, 21 L90C 20.5, 20 L90C 21.1, 19 L90S 22.2, 18 R90S 22.9, 17 X 23.9, 16 L90S 24.4, 15 L90S 25.0

Gorseller:
- docs/analiz/pb_v31_kosu2/2026-11-26-pb-v31-kosu2_kart.png
- docs/analiz/pb_v31_kosu2/2026-11-26-pb-v31-kosu2_donusler.png
- docs/analiz/pb_v31_kosu2/2026-11-26-pb-v31-kosu2_genel.png
- docs/analiz/pb_v31_kosu2/2026-11-26-pb-v31-kosu2_yon.png
- docs/analiz/pb_v31_kosu2/2026-11-26-pb-v31-kosu2_olay1.png
