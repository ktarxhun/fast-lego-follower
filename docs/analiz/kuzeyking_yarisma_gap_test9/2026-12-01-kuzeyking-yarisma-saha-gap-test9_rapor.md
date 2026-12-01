# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test9

Kaynak: YOGUN bellek kaydi (2909 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 33.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 91, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 13152 / 14096 mm ilerledi).
Son durum: DUR. Donus 35 (kose 30, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 4, TERS 0), donuslerde toplam 12.5 sn. Ani teker komut degisimi 135 (4.1/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (30.95 - 33.09 sn)
Yer: rota 13156 mm: onceki eleman 13 X (396 mm geride), sonraki 11 L90C (580 mm ileride)
- 300 mm robot yolunda rota 16 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -71 ms robotun SOLUNDA 15 mm, -60 ms robotun SOLUNDA 15 mm, -50 ms robotun SOLUNDA 14 mm, -37 ms robotun SOLUNDA 13 mm, -24 ms robotun SOLUNDA 18 mm
- olaydan onceki 5 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -113 ms T        D/C/E/F  86  75  81  98  komut 1000/ 799  yon   +899 rota   +901 hata   -2  rota 13108 mm
    -100 ms T        D/C/E/F  91  84  73  95  komut 1000/ 753  yon   +900 rota   +901 hata   -1  rota 13115 mm
     -88 ms T        D/C/E/F  84  85  44  92  komut 1000/ 627  yon   +901 rota   +900 hata   +0  rota 13125 mm
     -76 ms T        D/C/E/F  56  80  29  90  komut 1000/ 673  yon   +901 rota   +900 hata   +1  rota 13131 mm
     -71 ms SOL_BAS  D/C/E/F  14  80  29  90  komut -1000/ 880  yon   +902 rota   +900 hata   +1  rota 13135 mm
     -60 ms SOL_BIT  D/C/E/F   0  48  17  91  komut 1000/ 600  yon   +902 rota   +901 hata   +2  rota 13141 mm
     -50 ms T        D/C/E/F   0   3   6  92  komut  817/ 822  yon   +903 rota   +902 hata   +1  rota 13147 mm
     -37 ms T        D/C/E/F  39  18  39  89  komut  839/ 920  yon   +903 rota   +903 hata   +1  rota 13152 mm
     -24 ms T        D/C/E/F  89  71  94  96  komut  854/1000  yon   +904 rota   +903 hata   +1  rota 13152 mm
     -12 ms T        D/C/E/F  92  93 100  93  komut  989/ 890  yon   +904 rota   +903 hata   +2  rota 13152 mm
      +0 ms T        D/C/E/F  93  95 100  88  komut  984/ 895  yon   +904 rota   +904 hata   +0  rota 13156 mm
     +13 ms T        D/C/E/F  92  96 100  91  komut  989/ 890  yon   +905 rota   +906 hata   -1  rota 13160 mm
     +26 ms T        D/C/E/F  93  94 100  89  komut  948/ 931  yon   +905 rota   +906 hata   -1  rota 13160 mm
     +39 ms T        D/C/E/F  89  88 100  90  komut  918/ 961  yon   +905 rota   +906 hata   -1  rota 13160 mm
     +51 ms T        D/C/E/F  83  86 100  88  komut  912/ 967  yon   +906 rota   +906 hata   -0  rota 13160 mm
     +64 ms T        D/C/E/F  82  85 100  90  komut  912/ 967  yon   +906 rota   +906 hata   +0  rota 13160 mm
     +74 ms T        D/C/E/F  87  84 100  94  komut  904/ 975  yon   +906 rota   +906 hata   +0  rota 13160 mm
     +86 ms T        D/C/E/F  92  87 100  93  komut  923/ 956  yon   +907 rota   +906 hata   +1  rota 13160 mm
     +99 ms T        D/C/E/F 100  90 100  91  komut  927/ 952  yon   +907 rota   +906 hata   +1  rota 13160 mm
    +112 ms T        D/C/E/F 100  92 100  88  komut  952/ 927  yon   +907 rota   +906 hata   +1  rota 13160 mm
    +124 ms T        D/C/E/F 100  91 100  87  komut  969/ 910  yon   +908 rota   +906 hata   +2  rota 13160 mm
    +136 ms T        D/C/E/F  94  90  96  83  komut  982/ 897  yon   +908 rota   +906 hata   +2  rota 13160 mm
    +150 ms T        D/C/E/F  91  89  95  85  komut  988/ 891  yon   +909 rota   +906 hata   +3  rota 13160 mm
    +161 ms T        D/C/E/F  98  92  93  87  komut 1000/ 878  yon   +909 rota   +912 hata   -3  rota 13168 mm
    +174 ms T        D/C/E/F 100  89  90  86  komut  983/ 896  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +185 ms T        D/C/E/F 100  93  86  85  komut  990/ 889  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +198 ms T        D/C/E/F 100  99  90  83  komut 1000/ 874  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +207 ms SAG_BAS  D/C/E/F 100  90  80   9  komut  880/-1000  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +215 ms SAG_BIT  D/C/E/F 100  97  99   0  komut  600/1000  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +226 ms T        D/C/E/F  94  63  35   0  komut  947/ 692  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +235 ms SOL_BAS  D/C/E/F  10   0   0   0  komut -1000/ 880  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +243 ms SOL_BIT  D/C/E/F   0   0   0   0  komut 1000/ 600  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +255 ms T        D/C/E/F   0   0   0   0  komut  877/ 882  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +266 ms T        D/C/E/F   0   0   0   0  komut  950/ 929  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +276 ms T        D/C/E/F   0   0   0   0  komut  953/ 926  yon   +910 rota   +912 hata   -2  rota 13168 mm
    +289 ms T        D/C/E/F   0   0   0   0  komut  968/ 911  yon   +911 rota   +912 hata   -2  rota 13168 mm
    +302 ms T        D/C/E/F   0   0   0   0  komut  973/ 906  yon   +911 rota   +912 hata   -1  rota 13168 mm
    +314 ms T        D/C/E/F   0   0   0   0  komut  971/ 908  yon   +911 rota   +912 hata   -1  rota 13168 mm
    +325 ms T        D/C/E/F   0   0   0   0  komut  972/ 907  yon   +911 rota   +912 hata   -1  rota 13168 mm
    +338 ms T        D/C/E/F   0   0   0   0  komut  979/ 900  yon   +912 rota   +912 hata   -1  rota 13168 mm
    +348 ms T        D/C/E/F   0   0   0   0  komut  991/ 888  yon   +912 rota   +912 hata   -0  rota 13168 mm
    +360 ms T        D/C/E/F   0   0   0   0  komut  992/ 887  yon   +912 rota   +912 hata   +0  rota 13168 mm
    +373 ms T        D/C/E/F   0   0   0   0  komut 1000/ 879  yon   +913 rota   +912 hata   +1  rota 13168 mm
    +385 ms T        D/C/E/F   0   0   0   0  komut  967/ 912  yon   +913 rota   +912 hata   +1  rota 13168 mm
    +397 ms T        D/C/E/F   0   0   0   0  komut  957/ 922  yon   +913 rota   +912 hata   +1  rota 13168 mm
    +410 ms T        D/C/E/F   0   0   0   0  komut  964/ 915  yon   +914 rota   +912 hata   +1  rota 13168 mm
    +423 ms T        D/C/E/F   0   0   0   0  komut  976/ 903  yon   +914 rota   +912 hata   +2  rota 13168 mm
    +435 ms T        D/C/E/F   0   0   0   0  komut  963/ 916  yon   +914 rota   +912 hata   +2  rota 13168 mm
    +446 ms T        D/C/E/F   0   0   0   0  komut  955/ 924  yon   +914 rota   +912 hata   +2  rota 13168 mm
    +458 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +914 rota   +912 hata   +2  rota 13168 mm
    +470 ms T        D/C/E/F   0   0   0   0  komut  958/ 921  yon   +915 rota   +912 hata   +2  rota 13168 mm
    +481 ms T        D/C/E/F   0   0   0   0  komut  958/ 921  yon   +915 rota   +912 hata   +3  rota 13168 mm
    +493 ms T        D/C/E/F   0   0   0   0  komut  972/ 907  yon   +915 rota   +912 hata   +3  rota 13168 mm
    +506 ms T        D/C/E/F   0   0   0   0  komut  956/ 923  yon   +915 rota   +912 hata   +3  rota 13168 mm
    +518 ms T        D/C/E/F   0   0   0   0  komut  967/ 912  yon   +915 rota   +912 hata   +3  rota 13168 mm
    +530 ms T        D/C/E/F   0   0   0   0  komut  961/ 918  yon   +915 rota   +912 hata   +3  rota 13168 mm
    +544 ms T        D/C/E/F   0   0   0   0  komut  959/ 920  yon   +916 rota   +912 hata   +3  rota 13168 mm
    +569 ms T        D/C/E/F   0   0   0   0  komut  971/ 908  yon   +916 rota   +912 hata   +4  rota 13168 mm
    +579 ms T        D/C/E/F   0   0   0   0  komut  975/ 904  yon   +917 rota   +912 hata   +4  rota 13168 mm
    +591 ms T        D/C/E/F   0   0   0   0  komut  962/ 917  yon   +917 rota   +912 hata   +5  rota 13168 mm
    +601 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +917 rota   +912 hata   +5  rota 13168 mm
    +614 ms T        D/C/E/F   0   0   0   0  komut  977/ 902  yon   +917 rota   +912 hata   +5  rota 13168 mm
    +627 ms T        D/C/E/F   0   0   0   0  komut  969/ 910  yon   +917 rota   +922 hata   -5  rota 13176 mm
    +639 ms T        D/C/E/F   0   0   0   0  komut  959/ 920  yon   +918 rota   +922 hata   -5  rota 13176 mm
    +651 ms T        D/C/E/F   0   0   0   0  komut  961/ 918  yon   +918 rota   +922 hata   -4  rota 13176 mm
    +663 ms T        D/C/E/F   0   0   0   0  komut  964/ 915  yon   +918 rota   +922 hata   -4  rota 13176 mm
    +675 ms T        D/C/E/F   0   0   0   0  komut  969/ 910  yon   +918 rota   +922 hata   -4  rota 13176 mm
    +686 ms T        D/C/E/F   0   0   0   0  komut  960/ 919  yon   +918 rota   +922 hata   -4  rota 13176 mm
    +698 ms T        D/C/E/F   0   0   0   0  komut  956/ 923  yon   +919 rota   +922 hata   -4  rota 13176 mm
    +710 ms T        D/C/E/F   0   0   0   0  komut  962/ 917  yon   +919 rota   +922 hata   -4  rota 13176 mm
    +722 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +919 rota   +922 hata   -3  rota 13176 mm
    +734 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +919 rota   +922 hata   -3  rota 13176 mm
    +746 ms T        D/C/E/F   0   0   0   0  komut  970/ 909  yon   +919 rota   +922 hata   -3  rota 13176 mm
    +759 ms T        D/C/E/F   0   0   0   0  komut  978/ 901  yon   +920 rota   +922 hata   -3  rota 13176 mm
    +771 ms T        D/C/E/F   0   0   0   0  komut  974/ 905  yon   +920 rota   +922 hata   -2  rota 13176 mm
    +783 ms T        D/C/E/F   0   0   0   0  komut  970/ 909  yon   +920 rota   +922 hata   -2  rota 13176 mm
    +795 ms T        D/C/E/F   0   0   0   0  komut  968/ 911  yon   +920 rota   +922 hata   -2  rota 13176 mm
    +808 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +921 rota   +922 hata   -2  rota 13176 mm
    +820 ms T        D/C/E/F   0   0   0   0  komut  969/ 910  yon   +921 rota   +922 hata   -1  rota 13176 mm
    +833 ms T        D/C/E/F   0   0   0   0  komut  986/ 893  yon   +921 rota   +922 hata   -1  rota 13176 mm
    +844 ms T        D/C/E/F   0   0   0   0  komut  968/ 911  yon   +922 rota   +922 hata   -1  rota 13176 mm
    +855 ms T        D/C/E/F   0   0   0   0  komut  953/ 926  yon   +922 rota   +922 hata   -1  rota 13176 mm
    +866 ms T        D/C/E/F   0   0   0   0  komut  964/ 915  yon   +922 rota   +922 hata   -0  rota 13176 mm
    +879 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +922 rota   +922 hata   -0  rota 13176 mm
    +891 ms T        D/C/E/F   0   0   0   0  komut  958/ 921  yon   +922 rota   +922 hata   -0  rota 13176 mm
    +903 ms T        D/C/E/F   0   0   0   0  komut  953/ 926  yon   +922 rota   +922 hata   +0  rota 13176 mm
    +914 ms T        D/C/E/F   0   0   0   0  komut  958/ 921  yon   +922 rota   +922 hata   +0  rota 13176 mm
    +927 ms T        D/C/E/F   0   0   0   0  komut  974/ 905  yon   +923 rota   +922 hata   +0  rota 13176 mm
    +939 ms T        D/C/E/F   0   0   0   0  komut  964/ 915  yon   +923 rota   +922 hata   +1  rota 13176 mm
    +950 ms T        D/C/E/F   0   0   0   0  komut  961/ 918  yon   +923 rota   +922 hata   +1  rota 13176 mm
    +961 ms T        D/C/E/F   0   0   0   0  komut  967/ 912  yon   +923 rota   +922 hata   +1  rota 13176 mm
    +973 ms T        D/C/E/F   0   0   0   0  komut  970/ 909  yon   +923 rota   +922 hata   +1  rota 13176 mm
    +986 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +924 rota   +922 hata   +1  rota 13176 mm
    +996 ms T        D/C/E/F   0   0   0   0  komut  973/ 906  yon   +924 rota   +922 hata   +2  rota 13176 mm
   +1008 ms T        D/C/E/F   0   0   0   0  komut  969/ 910  yon   +924 rota   +922 hata   +2  rota 13176 mm
   +1021 ms T        D/C/E/F   0   0   0   0  komut  951/ 928  yon   +924 rota   +922 hata   +2  rota 13176 mm
   +1031 ms T        D/C/E/F   0   0   0   0  komut  960/ 919  yon   +924 rota   +922 hata   +2  rota 13176 mm
   +1044 ms T        D/C/E/F   0   0   0   0  komut  969/ 910  yon   +925 rota   +922 hata   +2  rota 13176 mm
   +1056 ms T        D/C/E/F   0   0   0   0  komut  963/ 916  yon   +925 rota   +922 hata   +3  rota 13176 mm
   +1066 ms T        D/C/E/F   0   0   0   0  komut  964/ 915  yon   +925 rota   +922 hata   +3  rota 13176 mm
   +1078 ms T        D/C/E/F   0   0   0   0  komut  973/ 906  yon   +925 rota   +922 hata   +3  rota 13176 mm
   +1091 ms T        D/C/E/F   0   0   0   0  komut  961/ 918  yon   +926 rota   +922 hata   +3  rota 13176 mm
   +1104 ms T        D/C/E/F   0   0   0   0  komut  953/ 926  yon   +926 rota   +922 hata   +3  rota 13176 mm
   +1117 ms T        D/C/E/F   0   0   0   0  komut  945/ 934  yon   +926 rota   +922 hata   +4  rota 13176 mm
   +1129 ms T        D/C/E/F   0   0   0   0  komut  961/ 918  yon   +926 rota   +922 hata   +4  rota 13176 mm
   +1141 ms T        D/C/E/F   0   0   0   0  komut  963/ 916  yon   +926 rota   +922 hata   +4  rota 13176 mm
   +1153 ms T        D/C/E/F   0   0   0   0  komut  976/ 903  yon   +926 rota   +922 hata   +4  rota 13176 mm
   +1164 ms T        D/C/E/F   0   0   0   0  komut  969/ 910  yon   +927 rota   +922 hata   +4  rota 13176 mm
   +1174 ms T        D/C/E/F   0   0   0   0  komut  969/ 910  yon   +927 rota   +922 hata   +4  rota 13176 mm
   +1187 ms T        D/C/E/F   0   0   0   0  komut  978/ 901  yon   +927 rota   +922 hata   +5  rota 13176 mm
   +1199 ms T        D/C/E/F   0   0   0   0  komut  975/ 904  yon   +927 rota   +922 hata   +5  rota 13176 mm
   +1212 ms T        D/C/E/F   0   0   0   0  komut  978/ 901  yon   +928 rota   +922 hata   +5  rota 13176 mm
   +1223 ms T        D/C/E/F   0   0   0   0  komut  975/ 904  yon   +928 rota   +922 hata   +6  rota 13176 mm
   +1234 ms T        D/C/E/F   0   0   0   0  komut  975/ 904  yon   +928 rota   +922 hata   +6  rota 13176 mm
   +1245 ms T        D/C/E/F   0   0   0   0  komut  977/ 902  yon   +928 rota   +922 hata   +6  rota 13176 mm
   +1256 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +929 rota   +922 hata   +6  rota 13176 mm
   +1269 ms T        D/C/E/F   0   0   0   0  komut  958/ 921  yon   +929 rota   +922 hata   +7  rota 13176 mm
   +1281 ms T        D/C/E/F   0   0   0   0  komut  965/ 914  yon   +929 rota   +926 hata   +3  rota 13178 mm
   +1310 ms T        D/C/E/F   0   0   0   0  komut  964/ 915  yon   +929 rota   +936 hata   -7  rota 13184 mm
   +1321 ms T        D/C/E/F   0   0   0   0  komut  960/ 919  yon   +930 rota   +936 hata   -6  rota 13184 mm
   +1333 ms T        D/C/E/F   0   0   0   0  komut  959/ 920  yon   +930 rota   +936 hata   -6  rota 13184 mm
   +1344 ms T        D/C/E/F   0   0   0   0  komut  955/ 924  yon   +930 rota   +936 hata   -6  rota 13184 mm
   +1355 ms T        D/C/E/F   0   0   0   0  komut  956/ 923  yon   +930 rota   +936 hata   -6  rota 13184 mm
   +1368 ms T        D/C/E/F   0   0   0   0  komut  974/ 905  yon   +930 rota   +936 hata   -6  rota 13184 mm
   +1381 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +931 rota   +936 hata   -5  rota 13184 mm
   +1393 ms T        D/C/E/F   0   0   0   0  komut  965/ 914  yon   +931 rota   +936 hata   -5  rota 13184 mm
   +1404 ms T        D/C/E/F   0   0   0   0  komut  952/ 927  yon   +931 rota   +936 hata   -5  rota 13184 mm
   +1415 ms T        D/C/E/F   0   0   0   0  komut  969/ 910  yon   +931 rota   +936 hata   -5  rota 13184 mm
   +1427 ms T        D/C/E/F   0   0   0   0  komut  965/ 914  yon   +931 rota   +936 hata   -5  rota 13184 mm
   +1438 ms T        D/C/E/F   0   0   0   0  komut  961/ 918  yon   +932 rota   +936 hata   -4  rota 13184 mm
   +1449 ms T        D/C/E/F   0   0   0   0  komut  965/ 914  yon   +932 rota   +936 hata   -4  rota 13184 mm
   +1460 ms T        D/C/E/F   0   0   0   0  komut  967/ 912  yon   +932 rota   +936 hata   -4  rota 13184 mm
   +1473 ms T        D/C/E/F   0   0   0   0  komut  972/ 907  yon   +932 rota   +936 hata   -4  rota 13184 mm
   +1486 ms T        D/C/E/F   0   0   0   0  komut  967/ 912  yon   +932 rota   +936 hata   -4  rota 13184 mm
   +1498 ms T        D/C/E/F   0   0   0   0  komut  964/ 915  yon   +933 rota   +936 hata   -3  rota 13184 mm
   +1510 ms T        D/C/E/F   0   0   0   0  komut  972/ 907  yon   +933 rota   +936 hata   -3  rota 13184 mm
   +1520 ms T        D/C/E/F   0   0   0   0  komut  972/ 907  yon   +933 rota   +936 hata   -3  rota 13184 mm
   +1530 ms T        D/C/E/F   0   0   0   0  komut  971/ 908  yon   +933 rota   +936 hata   -3  rota 13184 mm
   +1542 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +934 rota   +936 hata   -2  rota 13184 mm
   +1555 ms T        D/C/E/F   0   0   0   0  komut  956/ 923  yon   +934 rota   +936 hata   -2  rota 13184 mm
   +1567 ms T        D/C/E/F   0   0   0   0  komut  963/ 916  yon   +934 rota   +936 hata   -2  rota 13184 mm
   +1579 ms T        D/C/E/F   0   0   0   0  komut  975/ 904  yon   +934 rota   +936 hata   -2  rota 13184 mm
   +1590 ms T        D/C/E/F   0   0   0   0  komut  977/ 902  yon   +934 rota   +936 hata   -2  rota 13184 mm
   +1602 ms T        D/C/E/F   0   0   0   0  komut  970/ 909  yon   +935 rota   +936 hata   -1  rota 13184 mm
   +1614 ms T        D/C/E/F   0   0   0   0  komut  972/ 907  yon   +935 rota   +936 hata   -1  rota 13184 mm
   +1626 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +935 rota   +936 hata   -1  rota 13184 mm
   +1637 ms T        D/C/E/F   0   0   0   0  komut  958/ 921  yon   +935 rota   +936 hata   -1  rota 13184 mm
   +1649 ms T        D/C/E/F   0   0   0   0  komut  957/ 922  yon   +935 rota   +936 hata   -0  rota 13184 mm
   +1662 ms T        D/C/E/F   0   0   0   0  komut  959/ 920  yon   +936 rota   +936 hata   -0  rota 13184 mm
   +1675 ms T        D/C/E/F   0   0   0   0  komut  958/ 921  yon   +936 rota   +936 hata   -0  rota 13184 mm
   +1686 ms T        D/C/E/F   0   0   0   0  komut  965/ 914  yon   +936 rota   +936 hata   +0  rota 13184 mm
   +1698 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +936 rota   +936 hata   +0  rota 13184 mm
   +1711 ms T        D/C/E/F   0   0   0   0  komut  966/ 913  yon   +936 rota   +936 hata   +0  rota 13184 mm
   +1724 ms T        D/C/E/F   0   0   0   0  komut  961/ 918  yon   +937 rota   +936 hata   +1  rota 13184 mm
   +1735 ms T        D/C/E/F   0   0   0   0  komut  973/ 906  yon   +937 rota   +936 hata   +1  rota 13184 mm
   +1747 ms T        D/C/E/F   0   0   0   0  komut  989/ 890  yon   +937 rota   +936 hata   +1  rota 13184 mm
   +1758 ms T        D/C/E/F   0   0   0   0  komut  992/ 887  yon   +937 rota   +936 hata   +2  rota 13184 mm
   +1771 ms T        D/C/E/F   0   0   0   0  komut  977/ 902  yon   +938 rota   +936 hata   +2  rota 13184 mm
   +1783 ms T        D/C/E/F   0   0   0   0  komut  970/ 909  yon   +938 rota   +936 hata   +2  rota 13184 mm
   +1794 ms T        D/C/E/F   0   0   0   0  komut  982/ 897  yon   +938 rota   +936 hata   +3  rota 13184 mm
   +1806 ms T        D/C/E/F   0   0   0   0  komut  968/ 911  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1818 ms T        D/C/E/F   0   0   0   0  komut  952/ 927  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1829 ms T        D/C/E/F   0   0   0   0  komut  939/ 940  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1840 ms T        D/C/E/F   0   0   0   0  komut  941/ 938  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1851 ms T        D/C/E/F   0   0   0   0  komut  945/ 934  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1862 ms T        D/C/E/F   0   0   0   0  komut  948/ 931  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1874 ms T        D/C/E/F   0   0   0   0  komut  941/ 938  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1884 ms T        D/C/E/F   0   0   0   0  komut  935/ 944  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1894 ms T        D/C/E/F   0   0   0   0  komut  944/ 935  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1907 ms T        D/C/E/F   0   0   0   0  komut  959/ 920  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1919 ms T        D/C/E/F   0   0   0   0  komut  962/ 917  yon   +939 rota   +936 hata   +3  rota 13184 mm
   +1931 ms T        D/C/E/F   0   0   0   0  komut  960/ 919  yon   +939 rota   +936 hata   +4  rota 13184 mm
   +1943 ms T        D/C/E/F   0   0   0   0  komut  969/ 910  yon   +940 rota   +936 hata   +4  rota 13184 mm
   +1955 ms T        D/C/E/F   0   0   0   0  komut  967/ 912  yon   +940 rota   +936 hata   +4  rota 13184 mm
   +1968 ms T        D/C/E/F   0   0   0   0  komut  952/ 927  yon   +940 rota   +936 hata   +4  rota 13184 mm
   +1979 ms T        D/C/E/F   0   0   0   0  komut  951/ 928  yon   +940 rota   +936 hata   +4  rota 13184 mm
   +1989 ms T        D/C/E/F   0   0   0   0  komut  962/ 917  yon   +940 rota   +936 hata   +4  rota 13184 mm
   +1999 ms T        D/C/E/F   0   0   0   0  komut  970/ 909  yon   +940 rota   +936 hata   +4  rota 13184 mm
   +2025 ms T        D/C/E/F   0   0   0   0  komut  968/ 911  yon   +941 rota   +936 hata   +5  rota 13184 mm
   +2037 ms T        D/C/E/F   0   0   0   0  komut 1000/ 867  yon   +942 rota   +936 hata   +6  rota 13184 mm
   +2047 ms T        D/C/E/F   0   0   0   0  komut 1000/ 852  yon   +942 rota   +936 hata   +6  rota 13184 mm
   +2058 ms T        D/C/E/F   0   0   0   0  komut 1000/ 845  yon   +943 rota   +936 hata   +7  rota 13184 mm
   +2070 ms T        D/C/E/F   0   0   0   0  komut 1000/ 846  yon   +943 rota   +947 hata   -3  rota 13190 mm
   +2082 ms T        D/C/E/F   0   0   0   0  komut 1000/ 829  yon   +944 rota   +950 hata   -6  rota 13192 mm
   +2094 ms T        D/C/E/F   0   0   0   0  komut 1000/ 857  yon   +945 rota   +950 hata   -5  rota 13192 mm
   +2106 ms T        D/C/E/F   0   0   0   0  komut 1000/ 870  yon   +946 rota   +950 hata   -5  rota 13192 mm
   +2117 ms T        D/C/E/F   0   0   0   0  komut  996/ 883  yon   +946 rota   +950 hata   -4  rota 13192 mm
   +2129 ms T        D/C/E/F   0   0   0   0  komut  988/ 891  yon   +947 rota   +950 hata   -4  rota 13192 mm
   +2142 ms T        D/C/E/F   0   0   0   0  komut  984/ 895  yon   +947 rota   +950 hata   -3  rota 13192 mm
   +2150 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   +947 rota   +950 hata   -3  rota 13192 mm
```

## Kavsaklar
- eleman 27 X, 18.0 sn: K algisi VAR, donus -, yon degisimi -3 -> duz gecti
- eleman 23 X, 20.9 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 26.8 sn: K algisi VAR, donus [('SAG', 0)], yon degisimi +0 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 30.1 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  631 | 11.2 /  3.6 |  9.7 | 3 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  669 |  6.5 /  1.9 | 10.0 | 3 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  643 |  5.4 /  1.8 | 11.3 | 3 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  631 |  5.9 /  1.8 | 10.2 | 2 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  546 | 33.4 /  8.5 |  8.0 | 6 |  77% | 0
33 L45S  -> 32 R90S  |  324 |  471 | 10.0 /  3.1 | 19.2 | 1 |  95% | 0
32 R90S  -> 31 L90S  |  316 |  403 | 28.0 /  8.0 | 16.0 | 1 |  69% | 0
31 L90S  -> 30 R90S  |  316 |  567 |  6.3 /  2.1 | 16.9 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  478 | 17.6 /  5.8 | 11.3 | 2 |  85% | 0
28 L90S  -> 27 X     |  344 |  609 | 17.4 /  5.4 |  4.7 | 2 | 100% | 0
24 L90C  -> 23 X     |  280 |  598 | 11.5 /  3.7 | 13.3 | 1 | 100% | 0
23 X     -> 22 R90C  |  452 |  628 |  9.9 /  3.3 |  9.2 | 3 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  610 | 11.8 /  3.9 |  7.2 | 4 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  411 | 37.6 / 14.0 |  4.7 | 3 |  41% | 1
17 X     -> 16 L90S  |  292 |  679 |  4.1 /  1.5 |  6.1 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  384 | 37.8 / 13.4 |  6.3 | 1 |  38% | 1
13 X     -> 12 L90S  |  388 |  675 |  5.2 /  1.7 |  7.8 | 3 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.73 | SOL |  +57 |  292 | 10 L90C (-11) | kose | 32/66/96/90
  3.12 | SAG |  -70 |  409 | 9 R90C (+16) | kose | 86/91/71/30
  3.71 | SAG |  -66 |  370 | 8 R90C (-18) | kose | 89/80/58/10
  5.12 | SOL |  +64 |  323 | 7 L90C (+24) | kose | 33/26/83/94
  6.63 | SOL |  +68 |  377 | 5 L90C (+8) | kose | 28/20/77/74
  7.53 | SOL |  +52 |  294 | 4 L60S (-33) | kose | 15/9/90/97
  8.55 | SAG |  -52 |  325 | 3 R60S (-27) | kose | 100/98/0/33
  9.31 | SAG |  -84 |  538 | 2 R90S (-45) | kose | 92/38/78/31
 10.37 | SOL | +104 |  595 | 1 L90S (-43) | kose | 32/90/3/92
 11.10 | SAG |  -26 |  227 | 1 L90S (+120) | ters_kipirti | 87/79/82/33
 12.19 | SOL |  +96 |  518 | 34 L90S (-16) | kose | 30/56/80/79
 13.03 | SOL |  +29 |  221 | 33 L45S (+28) | kose | 23/83/83/86
 13.47 | SAG | -108 |  664 | 32 R90S (-60) | kose | 84/70/71/12
 14.40 | SOL |  +98 |  464 | 31 L90S (-48) | kose | 31/0/85/79
 15.15 | SAG |  -96 |  595 | 30 R90S (-48) | kose | 87/36/61/9
 16.12 | SOL |  +48 |  286 | 29 L45S (-43) | kose | 7/100/100/100
 17.01 | SOL | +100 |  527 | 28 L90S (-8) | kose | 0/60/100/100
 18.55 | SOL |  +71 |  372 | 26 L90C (+4) | kose | 20/63/89/95
 19.11 | SOL |  +63 |  336 | 25 L90C (-129) | kose | 24/48/95/94
 19.71 | SOL |  +83 |  419 | 24 L90C (-116) | kose | 17/62/88/100
 20.36 | SOL |   +1 |   29 | 24 L90C (+156) | kose | 3/17/99/86
 21.76 | SAG |  -72 |  429 | 22 R90C (-17) | kose | 95/88/60/33
 22.77 | SOL |  +85 |  416 | 21 L90C (+32) | kose | 6/52/81/92
 23.33 | SOL |  +43 |  237 | 20 L90C (+48) | kose | 17/26/83/86
 24.71 | SOL | +101 |  562 | 19 L90S (-32) | kose | 5/64/85/80
 25.53 | SAG |  -28 |  275 | 19 L90S (+207) | ters_kipirti | 82/84/100/20
 26.02 | SAG |  -80 |  493 | 18 R90S (-15) | kose | 84/46/10/23
 26.80 | SAG |   -0 |    6 | 17 X (-52) | kavsakta | 73/89/20/23
 27.37 | SOL |  +92 |  521 | 16 L90S (-47) | kose | 17/63/5/93
 28.21 | SOL |  +93 |  536 | 15 L90S (-57) | kose | 5/82/4/80
 29.08 | SOL |  +97 |  568 | 14 L90S (-57) | kose | 19/67/0/87
 29.86 | SAG |  -27 |  249 | 14 L90S (+185) | ters_kipirti | 88/81/86/29
 30.88 | SOL |   +1 |   11 | 12 L90S (-13) | kose | 14/80/29/90
 31.16 | SAG |   +0 |    8 | 12 L90S (+20) | ters_kipirti | 100/90/80/9
 31.19 | SOL |   +0 |    8 | 12 L90S (+20) | kose | 10/0/0/0

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 35 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.73 | Sol | 32 | 66 | Yay | S viraj sonu |
| 2 | 3.12 | Sağ | 30 | 71 | Yay | S viraj 2 |
| 3 | 3.71 | Sağ | 10 | 58 | Yay | S viraj 1 |
| 4 | 5.12 | Sol | 33 | 26 | Keskin | kesikli bölümün alt köşesi |
| 5 | 6.63 | Sol | 28 | 20 | Keskin | sağ üst yuvarlak köşe |
| 6 | 7.53 | Sol | 15 | 9 | Keskin | çapraz sonu |
| 7 | 8.55 | Sağ | 33 | 0 | Keskin | çapraz başlangıcı |
| 8 | 9.31 | Sağ | 31 | 78 | Yay | iç basamak |
| 9 | 10.37 | Sol | 32 | 90 | Yay | üst kenar sonu köşesi |
| 10 | 11.10 | Sağ | 33 | 82 | Yay | üst kenar sonu köşesi |
| 11 | 12.19 | Sol | 30 | 56 | Yay | sol üst köşe (bitişten önce) |
| 12 | 13.03 | Sol | 23 | 83 | Yay | zikzak çıkışı |
| 13 | 13.47 | Sağ | 12 | 71 | Yay | zikzak 3. köşe |
| 14 | 14.40 | Sol | 31 | 0 | Keskin | zikzak 2. köşe |
| 15 | 15.15 | Sağ | 9 | 61 | Yay | zikzak 1. köşe |
| 16 | 16.12 | Sol | 7 | 100 | Yay | zikzak girişi |
| 17 | 17.01 | Sol | 0 | 60 | Yay | sol kenar köşesi |
| 18 | 18.55 | Sol | 20 | 63 | Yay | yuvarlak kare 3. köşe |
| 19 | 19.11 | Sol | 24 | 48 | Keskin | yuvarlak kare 2. köşe |
| 20 | 19.71 | Sol | 17 | 62 | Yay | yuvarlak kare 1. köşe |
| 21 | 20.36 | Sol | 3 | 17 | Keskin | yuvarlak kare 1. köşe |
| 22 | 21.76 | Sağ | 33 | 60 | Yay | yuvarlak kare girişi |
| 23 | 22.77 | Sol | 6 | 52 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 23.33 | Sol | 17 | 26 | Keskin | sol alt yuvarlak köşe |
| 25 | 24.71 | Sol | 5 | 64 | Yay | alt basamak |
| 26 | 25.53 | Sağ | 20 | 100 | Yay | alt basamak |
| 27 | 26.02 | Sağ | 23 | 10 | Keskin | kare çıkışı |
| 28 | 26.80 | Sağ | 23 | 20 | Keskin | sağ kare kavşağı (2. geçiş) |
| 29 | 27.37 | Sol | 17 | 63 | Yay | sağ kare 3. köşe |
| 30 | 28.21 | Sol | 5 | 82 | Yay | sağ kare 2. köşe |
| 31 | 29.08 | Sol | 19 | 67 | Yay | sağ kare 1. köşe |
| 32 | 29.86 | Sağ | 29 | 86 | Yay | sağ kare 1. köşe |
| 33 | 30.88 | Sol | 14 | 80 | Yay | sağ kare girişi |
| 34 | 31.16 | Sağ | 9 | 80 | Yay | sağ kare girişi |
| 35 | 31.19 | Sol | 10 | 0 | Keskin | sağ kare girişi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.02 | 0.02 | Sol | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.02 | 0.16 | Sağ | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.04 | 0.16 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.72 | 1.74 | Sol | 11 | altı | S viraj sonu | 1.73 sn dönüş başladı (okuma 32), 57° / 292 ms |
| 1.79 | 1.93 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.97 | 1.99 | Sol | 17 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.10 | 2.12 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.11 | 3.12 | Sağ | 30 | altı | S viraj 2 | 3.12 sn dönüş başladı (okuma 30), 70° / 409 ms |
| 3.16 | 3.16 | Sağ | 20 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.41 | 3.42 | Sağ | 33 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.48 | 3.48 | Sağ | 26 | altı | S viraj 1 | Yeni dönüş yok |
| 3.69 | 3.71 | Sağ | 10 | altı | S viraj 1 | 3.71 sn dönüş başladı (okuma 10), 66° / 370 ms |
| 3.75 | 3.75 | Sağ | 28 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.97 | 4.00 | Sağ | 8 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.04 | 4.05 | Sağ | 30 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.21 | 4.21 | Sağ | 72 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.04 | 5.09 | Sol | 65 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.06 | 5.08 | Sağ | 72 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.11 | 5.12 | Sol | 33 | altı | kesikli bölümün alt köşesi | 5.12 sn dönüş başladı (okuma 33), 64° / 323 ms |
| 5.17 | 5.19 | Sol | 32 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.25 | 5.25 | Sağ | 41 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.35 | 5.36 | Sol | 26 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.40 | 5.41 | Sol | 23 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.43 | 5.43 | Sağ | 38 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.67 | 5.68 | Sağ | 71 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.01 | 6.06 | Sağ | 70 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 6.09 | 6.18 | Sağ | 67 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 6.63 | 6.63 | Sol | 28 | altı | sağ üst yuvarlak köşe | 6.63 sn dönüş başladı (okuma 28), 68° / 377 ms |
| 6.63 | 6.63 | Sağ | 74 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.67 | 6.68 | Sol | 21 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.86 | 6.86 | Sağ | 74 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.88 | 6.90 | Sağ | 67 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.90 | 6.92 | Sol | 26 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.93 | 6.93 | Sağ | 74 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.97 | 6.97 | Sol | 30 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.18 | 7.18 | Sağ | 74 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 7.52 | 7.53 | Sol | 15 | altı | çapraz sonu | 7.53 sn dönüş başladı (okuma 15), 52° / 294 ms, keskin köşe |
| 7.57 | 7.59 | Sol | 20 | altı | çapraz sonu | Yeni dönüş yok |
| 7.71 | 7.72 | Sol | 47 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.77 | 7.78 | Sol | 14 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.83 | 7.83 | Sağ | 74 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.86 | 7.87 | Sağ | 74 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.01 | 8.02 | Sağ | 72 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 8.55 | 8.55 | Sağ | 33 | altı | çapraz başlangıcı | 8.55 sn dönüş başladı (okuma 33), 52° / 325 ms, keskin köşe |
| 8.59 | 8.60 | Sağ | 27 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.75 | 8.78 | Sağ | 8 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.81 | 8.83 | Sağ | 9 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.31 | 9.31 | Sağ | 31 | altı | iç basamak | 9.31 sn dönüş başladı (okuma 31), 84° / 538 ms, keskin köşe |
| 9.35 | 9.35 | Sağ | 50 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.75 | 9.76 | Sağ | 35 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.80 | 9.81 | Sağ | 32 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.93 | 9.93 | Sağ | 70 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 9.98 | 10.02 | Sağ | 70 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 10.20 | 10.21 | Sağ | 73 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.37 | 10.37 | Sol | 32 | altı | üst kenar sonu köşesi | 10.37 sn dönüş başladı (okuma 32), 104° / 595 ms, keskin köşe |
| 10.39 | 10.39 | Sol | 43 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.48 | 10.48 | Sol | 71 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.52 | 10.52 | Sol | 73 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.87 | 10.87 | Sol | 50 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.90 | 10.91 | Sol | 9 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.06 | 11.13 | Sağ | 11 | altı | üst kenar sonu köşesi | 11.10 sn dönüş başladı (okuma 33), 26° / 227 ms, keskin köşe |
| 11.25 | 11.27 | Sağ | 12 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.42 | 11.42 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.46 | 11.46 | Sol | 72 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 11.48 | 11.48 | Sağ | 72 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 12.19 | 12.19 | Sol | 30 | altı | sol üst köşe (bitişten önce) | 12.19 sn dönüş başladı (okuma 30), 96° / 518 ms, keskin köşe |
| 12.20 | 12.21 | Sağ | 68 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.22 | 12.23 | Sol | 21 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.62 | 12.62 | Sol | 45 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 12.65 | 12.66 | Sol | 9 | altı | zikzak çıkışı | Yeni dönüş yok |
| 12.80 | 12.80 | Sol | 74 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 12.82 | 12.90 | Sol | 69 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 12.86 | 12.88 | Sağ | 71 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 12.97 | 13.04 | Sol | 14 | altı | zikzak çıkışı | 13.03 sn dönüş başladı (okuma 23), 29° / 221 ms, keskin köşe |
| 13.15 | 13.18 | Sol | 10 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 13.18 | 13.18 | Sağ | 72 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 13.20 | 13.21 | Sağ | 70 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 13.47 | 13.47 | Sağ | 12 | altı | zikzak 3. köşe | 13.47 sn dönüş başladı (okuma 12), 108° / 664 ms, keskin köşe |
| 13.50 | 13.55 | Sağ | 44 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 14.04 | 14.05 | Sağ | 22 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 14.08 | 14.09 | Sağ | 25 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 14.36 | 14.36 | Sağ | 73 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.40 | 14.40 | Sol | 31 | altı | zikzak 2. köşe | 14.40 sn dönüş başladı (okuma 31), 98° / 464 ms, keskin köşe |
| 14.43 | 14.43 | Sol | 36 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.77 | 14.78 | Sol | 18 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.81 | 14.82 | Sol | 22 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 15.15 | 15.15 | Sağ | 9 | altı | zikzak 1. köşe | 15.15 sn dönüş başladı (okuma 9), 96° / 595 ms, keskin köşe |
| 15.17 | 15.18 | Sağ | 14 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 15.65 | 15.65 | Sağ | 56 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 15.68 | 15.69 | Sağ | 19 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.97 | 16.09 | Sağ | 65 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 16.11 | 16.11 | Sol | 63 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 16.15 | 16.15 | Sol | 34 | altı | zikzak girişi | Yeni dönüş yok |
| 16.31 | 16.31 | Sol | 52 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 16.35 | 16.36 | Sol | 29 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 17.00 | 17.00 | Sol | 37 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 17.03 | 17.04 | Sol | 24 | altı | sol kenar köşesi | Yeni dönüş yok |
| 17.11 | 17.11 | Sağ | 74 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 17.46 | 17.46 | Sol | 29 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.48 | 17.48 | Sol | 29 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.06 | 18.06 | Sağ | 37 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 18.06 | 18.06 | Sol | 16 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 18.08 | 18.08 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 18.09 | 18.09 | Sol | 41 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 18.54 | 18.55 | Sol | 20 | altı | yuvarlak kare 3. köşe | 18.55 sn dönüş başladı (okuma 20), 71° / 372 ms |
| 18.59 | 18.60 | Sol | 25 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.83 | 18.83 | Sol | 43 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.87 | 18.88 | Sol | 21 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 19.00 | 19.02 | Sağ | 70 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 19.11 | 19.11 | Sol | 24 | altı | yuvarlak kare 2. köşe | 19.11 sn dönüş başladı (okuma 24), 63° / 336 ms |
| 19.16 | 19.21 | Sol | 8 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 19.29 | 19.33 | Sol | 17 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 19.39 | 19.42 | Sol | 16 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 19.68 | 19.71 | Sol | 17 | altı | yuvarlak kare 1. köşe | 19.71 sn dönüş başladı (okuma 17), 83° / 419 ms |
| 19.76 | 19.77 | Sol | 28 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 20.04 | 20.05 | Sol | 13 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.08 | 20.08 | Sol | 46 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.21 | 20.21 | Sağ | 74 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.35 | 20.35 | Sol | 45 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.38 | 20.39 | Sağ | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.39 | 20.39 | Sol | 51 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.42 | 20.42 | Sağ | 52 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.46 | 20.46 | Sağ | 74 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.69 | 20.71 | Sağ | 70 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 21.07 | 21.07 | Sağ | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 21.36 | 21.36 | Sağ | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 21.43 | 21.43 | Sağ | 72 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare girişi arası | Yeni dönüş yok |
| 21.76 | 21.76 | Sağ | 33 | altı | yuvarlak kare girişi | 21.76 sn dönüş başladı (okuma 33), 72° / 429 ms |
| 21.80 | 21.80 | Sağ | 44 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 22.09 | 22.10 | Sağ | 34 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 22.14 | 22.15 | Sağ | 12 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 22.27 | 22.27 | Sağ | 72 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 22.75 | 22.77 | Sol | 34 | altı | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.80 | 22.83 | Sol | 14 | altı | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.09 | 23.11 | Sol | 11 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 23.15 | 23.18 | Sol | 8 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 23.32 | 23.33 | Sol | 17 | altı | sol alt yuvarlak köşe | 23.33 sn dönüş başladı (okuma 17), 43° / 237 ms |
| 23.38 | 23.46 | Sol | 9 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 23.52 | 23.53 | Sol | 24 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 23.77 | 23.77 | Sağ | 73 | üstü veya eşit | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 24.73 | 24.75 | Sağ | 72 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 24.73 | 24.75 | Sol | 10 | altı | alt basamak | Yeni dönüş yok |
| 24.78 | 24.79 | Sağ | 73 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 24.82 | 24.82 | Sağ | 74 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 25.19 | 25.19 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 25.23 | 25.23 | Sol | 54 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 25.51 | 25.53 | Sağ | 20 | altı | alt basamak | 25.53 sn dönüş başladı (okuma 20), 28° / 275 ms, keskin köşe |
| 25.60 | 25.65 | Sağ | 16 | altı | alt basamak sonrası | Yeni dönüş yok |
| 25.73 | 25.75 | Sağ | 9 | altı | kare çıkışı | Yeni dönüş yok |
| 25.97 | 25.98 | Sağ | 72 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 26.01 | 26.02 | Sağ | 23 | altı | kare çıkışı | 26.02 sn dönüş başladı (okuma 23), 80° / 493 ms, keskin köşe |
| 26.04 | 26.05 | Sol | 73 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 26.05 | 26.05 | Sağ | 42 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 26.42 | 26.42 | Sağ | 14 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 26.46 | 26.47 | Sağ | 16 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 26.79 | 26.81 | Sağ | 23 | altı | sağ kare kavşağı (2. geçiş) | 26.80 sn dönüş başladı (okuma 23), 0° / 6 ms |
| 26.80 | 26.81 | Sol | 21 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 26.83 | 26.84 | Sağ | 29 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 26.84 | 26.84 | Sol | 44 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 27.37 | 27.37 | Sol | 17 | altı | sağ kare 3. köşe | 27.37 sn dönüş başladı (okuma 17), 92° / 521 ms, keskin köşe |
| 27.39 | 27.40 | Sol | 15 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 27.81 | 27.81 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 27.84 | 27.84 | Sol | 15 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 28.20 | 28.20 | Sol | 59 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 28.23 | 28.24 | Sol | 23 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 28.66 | 28.67 | Sol | 17 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 28.82 | 28.93 | Sağ | 64 | üstü veya eşit | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 28.96 | 28.97 | Sağ | 72 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 29.08 | 29.08 | Sol | 19 | altı | sağ kare 1. köşe | 29.08 sn dönüş başladı (okuma 19), 97° / 568 ms, keskin köşe |
| 29.11 | 29.11 | Sol | 8 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 29.57 | 29.57 | Sol | 24 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 29.83 | 29.87 | Sağ | 14 | altı | sağ kare 1. köşe | 29.86 sn dönüş başladı (okuma 29), 27° / 249 ms, keskin köşe |
| 29.99 | 29.99 | Sol | 27 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 30.01 | 30.01 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 30.02 | 30.04 | Sağ | 18 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 30.20 | 30.20 | Sağ | 74 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 30.24 | 30.24 | Sağ | 72 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 30.88 | 30.88 | Sol | 14 | altı | sağ kare girişi | 30.88 sn dönüş başladı (okuma 14), 1° / 11 ms, keskin köşe |
| 30.91 | 30.91 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 31.16 | 31.16 | Sağ | 9 | altı | sağ kare girişi | 31.16 sn dönüş başladı (okuma 9), 0° / 8 ms, keskin köşe |
| 31.19 | 31.19 | Sol | 10 | altı | sağ kare girişi | 31.19 sn dönüş başladı (okuma 10), 0° / 8 ms, keskin köşe |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.7, 9 R90C 3.1, 8 R90C 3.7, 7 L90C 5.0, 6 GAP 5.7, 5 L90C 6.5, 4 L60S 7.6, 3 R60S 8.6, 2 R90S 9.5, 1 L90S 10.5, 34 L90S 12.3, 33 L45S 12.9, 32 R90S 13.6, 31 L90S 14.5, 30 R90S 15.3, 29 L45S 16.2, 28 L90S 17.1, 27 X 18.1, 26 L90C 18.5, 25 L90C 19.2, 24 L90C 19.8, 23 X 21.1, 22 R90C 21.8, 21 L90C 22.7, 20 L90C 23.2, 19 L90S 24.8, 18 R90S 26.1, 17 X 26.9, 16 L90S 27.5, 15 L90S 28.3, 14 L90S 29.2, 13 X 30.3, 12 L90S 30.9

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test9/2026-12-01-kuzeyking-yarisma-saha-gap-test9_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test9/2026-12-01-kuzeyking-yarisma-saha-gap-test9_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test9/2026-12-01-kuzeyking-yarisma-saha-gap-test9_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test9/2026-12-01-kuzeyking-yarisma-saha-gap-test9_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test9/2026-12-01-kuzeyking-yarisma-saha-gap-test9_olay1.png
