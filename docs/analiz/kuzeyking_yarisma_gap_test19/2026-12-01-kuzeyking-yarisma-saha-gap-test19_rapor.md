# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test19

Kaynak: YOGUN bellek kaydi (2586 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 29.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 100, siyah 21.
Hizalama: robot ve rota yonu arasinda ortalama 4.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 13151 / 14096 mm ilerledi).
Son durum: DUR. Donus 36 (kose 28, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 3, TERS 3), donuslerde toplam 12.4 sn. Ani teker komut degisimi 132 (4.5/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (24.87 - 29.13 sn)
Yer: rota 12424 mm: onceki eleman 15 L90S (268 mm geride), sonraki 13 X (336 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -97 derece farkli
- geri girdigi yer: rota 13192 mm, eleman 13 X'den 432 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SAG dondu (-129 derece, 673 ms); burada beklenen eleman 14 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 100/96/98/9
- olaydan once cizgi: -99 ms robotun SAGINDA 18 mm, -89 ms robotun SAGINDA 13 mm, -33 ms robotun SAGINDA 40 mm, -19 ms robotun SAGINDA 40 mm, -11 ms robotun SAGINDA 40 mm
- olaydan onceki 9 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -111 ms T        D/C/E/F 100  94  90  91  komut  863/1000  yon   +832 rota   +829 hata   +3  rota 12424 mm
     -99 ms T        D/C/E/F  99  94  90  87  komut  839/1000  yon   +831 rota   +829 hata   +2  rota 12424 mm
     -89 ms T        D/C/E/F  99  94  93  92  komut  868/1000  yon   +831 rota   +829 hata   +2  rota 12424 mm
     -76 ms T        D/C/E/F 100 100  93  89  komut  924/ 955  yon   +830 rota   +829 hata   +1  rota 12424 mm
     -65 ms T        D/C/E/F 100 100  96  90  komut  898/ 981  yon   +830 rota   +829 hata   +1  rota 12424 mm
     -54 ms T        D/C/E/F 100 100  98  84  komut  901/ 978  yon   +830 rota   +829 hata   +1  rota 12424 mm
     -44 ms T        D/C/E/F 100 100 100  85  komut  931/ 948  yon   +830 rota   +829 hata   +1  rota 12424 mm
     -33 ms T        D/C/E/F 100 100 100  67  komut 1000/ 857  yon   +830 rota   +829 hata   +1  rota 12424 mm
     -19 ms T        D/C/E/F 100 100 100  58  komut 1000/ 824  yon   +830 rota   +829 hata   +1  rota 12424 mm
     -11 ms SAG_BAS  D/C/E/F 100 100 100  22  komut  880/-1000  yon   +830 rota   +829 hata   +1  rota 12424 mm
      +0 ms SAG      D/C/E/F 100 100 100  26  komut  880/-1000  yon   +830 rota   +829 hata   +1  rota 12424 mm
     +10 ms SAG      D/C/E/F 100 100  12  68  komut  880/-1000  yon   +830 rota   +829 hata   +1  rota 12424 mm
     +20 ms SAG      D/C/E/F  98  49   1  91  komut  880/-1000  yon   +830 rota   +829 hata   +1  rota 12424 mm
     +30 ms SAG      D/C/E/F  55   3  19  88  komut  880/   0  yon   +830 rota   +829 hata   +1  rota 12424 mm
     +41 ms SAG_BIT  D/C/E/F   6   4  73  90  komut  940/ 940  yon   +830 rota   +829 hata   +1  rota 12424 mm
     +53 ms T        D/C/E/F   0  37 100  93  komut  340/1000  yon   +829 rota   +829 hata   +0  rota 12424 mm
     +65 ms T        D/C/E/F  28  91 100  89  komut  705/1000  yon   +829 rota   +829 hata   -1  rota 12424 mm
     +76 ms T        D/C/E/F  84 100 100  91  komut  947/ 932  yon   +828 rota   +829 hata   -1  rota 12424 mm
     +88 ms T        D/C/E/F 100 100 100  91  komut  855/1000  yon   +827 rota   +829 hata   -2  rota 12424 mm
    +101 ms T        D/C/E/F 100 100 100  91  komut  854/1000  yon   +826 rota   +829 hata   -3  rota 12424 mm
    +114 ms T        D/C/E/F 100 100 100  91  komut  872/1000  yon   +826 rota   +829 hata   -3  rota 12424 mm
    +126 ms T        D/C/E/F 100 100 100  90  komut  938/ 941  yon   +825 rota   +829 hata   -4  rota 12424 mm
    +138 ms T        D/C/E/F 100 100 100  91  komut  969/ 910  yon   +825 rota   +829 hata   -4  rota 12424 mm
    +151 ms T        D/C/E/F 100 100 100  92  komut 1000/ 879  yon   +826 rota   +829 hata   -4  rota 12424 mm
    +164 ms T        D/C/E/F 100 100 100  94  komut 1000/ 871  yon   +826 rota   +829 hata   -3  rota 12424 mm
    +175 ms T        D/C/E/F 100 100 100  93  komut  982/ 897  yon   +826 rota   +829 hata   -3  rota 12424 mm
    +187 ms T        D/C/E/F 100  99 100  95  komut  964/ 915  yon   +827 rota   +829 hata   -2  rota 12424 mm
    +200 ms T        D/C/E/F 100  98 100  96  komut  961/ 918  yon   +827 rota   +829 hata   -2  rota 12424 mm
    +212 ms T        D/C/E/F 100  98 100  97  komut  958/ 921  yon   +827 rota   +829 hata   -2  rota 12424 mm
    +224 ms T        D/C/E/F 100  96 100  97  komut  952/ 927  yon   +827 rota   +829 hata   -2  rota 12424 mm
    +234 ms T        D/C/E/F 100  97 100  97  komut  955/ 924  yon   +827 rota   +829 hata   -2  rota 12424 mm
    +246 ms T        D/C/E/F 100  96 100  97  komut  958/ 921  yon   +828 rota   +829 hata   -2  rota 12424 mm
    +259 ms T        D/C/E/F 100  96 100  97  komut  948/ 931  yon   +828 rota   +829 hata   -1  rota 12424 mm
    +270 ms T        D/C/E/F 100  97 100  97  komut  948/ 931  yon   +828 rota   +829 hata   -1  rota 12424 mm
    +283 ms T        D/C/E/F 100  97 100  96  komut  959/ 920  yon   +828 rota   +829 hata   -1  rota 12424 mm
    +297 ms T        D/C/E/F 100  98 100  95  komut  955/ 924  yon   +828 rota   +829 hata   -1  rota 12424 mm
    +310 ms T        D/C/E/F 100 100 100  96  komut  953/ 926  yon   +828 rota   +829 hata   -1  rota 12424 mm
    +322 ms T        D/C/E/F 100  99  99  96  komut  957/ 922  yon   +828 rota   +829 hata   -1  rota 12424 mm
    +335 ms T        D/C/E/F 100  98  99  96  komut  965/ 914  yon   +828 rota   +829 hata   -1  rota 12424 mm
    +348 ms T        D/C/E/F 100 100  99  96  komut  966/ 913  yon   +829 rota   +829 hata   -0  rota 12424 mm
    +360 ms T        D/C/E/F 100 100  97  96  komut  967/ 912  yon   +829 rota   +829 hata   -0  rota 12424 mm
    +372 ms T        D/C/E/F 100 100  99  95  komut  962/ 917  yon   +829 rota   +829 hata   -0  rota 12424 mm
    +385 ms T        D/C/E/F 100 100  99  96  komut  965/ 914  yon   +829 rota   +829 hata   +0  rota 12424 mm
    +396 ms T        D/C/E/F 100 100 100  95  komut  964/ 915  yon   +830 rota   +829 hata   +0  rota 12424 mm
    +409 ms T        D/C/E/F 100 100 100  95  komut  967/ 912  yon   +830 rota   +829 hata   +1  rota 12424 mm
    +422 ms T        D/C/E/F 100 100 100  96  komut  968/ 911  yon   +830 rota   +829 hata   +1  rota 12424 mm
    +432 ms T        D/C/E/F 100 100 100  96  komut  966/ 913  yon   +830 rota   +829 hata   +1  rota 12424 mm
    +445 ms T        D/C/E/F 100 100 100  96  komut  970/ 909  yon   +830 rota   +829 hata   +1  rota 12424 mm
    +459 ms T        D/C/E/F 100 100 100  96  komut  962/ 917  yon   +831 rota   +829 hata   +1  rota 12424 mm
    +470 ms T        D/C/E/F 100 100 100  96  komut  961/ 918  yon   +831 rota   +829 hata   +2  rota 12424 mm
    +482 ms T        D/C/E/F 100 100 100  95  komut  965/ 914  yon   +831 rota   +829 hata   +2  rota 12424 mm
    +504 ms T        D/C/E/F 100 100 100  95  komut  958/ 921  yon   +831 rota   +829 hata   +2  rota 12424 mm
    +517 ms T        D/C/E/F 100 100 100  94  komut  959/ 920  yon   +832 rota   +829 hata   +2  rota 12424 mm
    +529 ms T        D/C/E/F 100 100 100  94  komut  963/ 916  yon   +832 rota   +829 hata   +2  rota 12424 mm
    +542 ms T        D/C/E/F 100 100 100  95  komut  971/ 908  yon   +832 rota   +829 hata   +3  rota 12424 mm
    +554 ms T        D/C/E/F 100 100 100  95  komut  966/ 913  yon   +832 rota   +829 hata   +3  rota 12424 mm
    +565 ms T        D/C/E/F 100 100 100  95  komut  971/ 908  yon   +832 rota   +829 hata   +3  rota 12424 mm
    +577 ms T        D/C/E/F 100 100 100  94  komut  968/ 911  yon   +832 rota   +829 hata   +3  rota 12424 mm
    +590 ms T        D/C/E/F 100 100 100  95  komut  969/ 910  yon   +833 rota   +829 hata   +3  rota 12424 mm
    +603 ms T        D/C/E/F 100 100 100  94  komut  971/ 908  yon   +833 rota   +829 hata   +4  rota 12424 mm
    +615 ms T        D/C/E/F 100 100 100  93  komut  959/ 920  yon   +833 rota   +829 hata   +4  rota 12424 mm
    +627 ms T        D/C/E/F 100 100 100  93  komut  959/ 920  yon   +833 rota   +829 hata   +4  rota 12424 mm
    +639 ms T        D/C/E/F 100 100 100  93  komut  963/ 916  yon   +834 rota   +829 hata   +4  rota 12424 mm
    +652 ms T        D/C/E/F 100 100 100  93  komut  968/ 911  yon   +834 rota   +829 hata   +5  rota 12424 mm
    +664 ms T        D/C/E/F 100 100 100  92  komut  961/ 918  yon   +834 rota   +829 hata   +5  rota 12424 mm
    +676 ms T        D/C/E/F 100  99 100  93  komut  954/ 925  yon   +834 rota   +829 hata   +5  rota 12424 mm
    +689 ms T        D/C/E/F 100  98 100  94  komut  958/ 921  yon   +834 rota   +829 hata   +5  rota 12424 mm
    +699 ms T        D/C/E/F 100  96 100  93  komut  962/ 917  yon   +834 rota   +829 hata   +5  rota 12424 mm
    +711 ms T        D/C/E/F 100  97  99  92  komut  963/ 916  yon   +835 rota   +829 hata   +5  rota 12424 mm
    +723 ms T        D/C/E/F 100  97  99  91  komut  962/ 917  yon   +835 rota   +829 hata   +6  rota 12424 mm
    +735 ms T        D/C/E/F 100  99  99  91  komut  976/ 903  yon   +835 rota   +829 hata   +6  rota 12424 mm
    +748 ms T        D/C/E/F 100  97  97  91  komut  978/ 901  yon   +835 rota   +829 hata   +6  rota 12424 mm
    +762 ms T        D/C/E/F 100  97  99  92  komut  970/ 909  yon   +836 rota   +829 hata   +6  rota 12424 mm
    +774 ms T        D/C/E/F 100  97  99  92  komut  973/ 906  yon   +836 rota   +829 hata   +7  rota 12424 mm
    +784 ms T        D/C/E/F 100  96 100  93  komut  977/ 902  yon   +836 rota   +829 hata   +7  rota 12424 mm
    +794 ms T        D/C/E/F 100  95  98  92  komut  973/ 906  yon   +836 rota   +829 hata   +7  rota 12424 mm
    +806 ms T        D/C/E/F 100  95  99  92  komut  964/ 915  yon   +837 rota   +829 hata   +7  rota 12424 mm
    +818 ms T        D/C/E/F 100  94  98  51  komut 1000/ 808  yon   +837 rota   +829 hata   +7  rota 12424 mm
    +826 ms SAG_BAS  D/C/E/F 100  96  98   9  komut  880/-1000  yon   +837 rota   +829 hata   +8  rota 12424 mm
    +836 ms SAG      D/C/E/F 100  94  95   2  komut  880/-1000  yon   +837 rota   +829 hata   +8  rota 12424 mm
    +847 ms SAG      D/C/E/F  99  97  93  26  komut  880/-1000  yon   +837 rota   +829 hata   +8  rota 12424 mm
    +857 ms SAG      D/C/E/F 100  98  54  72  komut  880/-1000  yon   +837 rota   +829 hata   +8  rota 12424 mm
    +867 ms SAG      D/C/E/F 100  96   8  89  komut  880/   0  yon   +837 rota   +829 hata   +8  rota 12424 mm
    +879 ms SAG      D/C/E/F 100  82   2  90  komut  880/   0  yon   +837 rota   +829 hata   +8  rota 12424 mm
    +890 ms SAG      D/C/E/F  93   4  18  94  komut  880/   0  yon   +837 rota   +829 hata   +7  rota 12424 mm
    +900 ms SAG      D/C/E/F  57   5  70  89  komut  880/   0  yon   +836 rota   +829 hata   +7  rota 12424 mm
    +911 ms SAG      D/C/E/F   8  46 100  92  komut  880/   0  yon   +836 rota   +829 hata   +7  rota 12424 mm
    +922 ms SAG      D/C/E/F   0  96 100  92  komut  880/   0  yon   +835 rota   +830 hata   +5  rota 12424 mm
    +933 ms SAG      D/C/E/F  77 100 100  94  komut  880/   0  yon   +834 rota   +829 hata   +5  rota 12424 mm
    +944 ms SAG      D/C/E/F  94 100 100  96  komut  880/   0  yon   +833 rota   +829 hata   +4  rota 12424 mm
    +956 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +832 rota   +830 hata   +2  rota 12424 mm
    +967 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +831 rota   +829 hata   +1  rota 12424 mm
    +979 ms SAG      D/C/E/F 100 100 100  98  komut  880/   0  yon   +830 rota   +829 hata   +0  rota 12424 mm
    +991 ms SAG      D/C/E/F 100 100 100  99  komut  880/   0  yon   +828 rota   +829 hata   -1  rota 12424 mm
   +1002 ms SAG      D/C/E/F  99 100 100 100  komut  880/   0  yon   +826 rota   +829 hata   -3  rota 12424 mm
   +1013 ms SAG      D/C/E/F 100 100 100  98  komut  880/   0  yon   +825 rota   +829 hata   -5  rota 12424 mm
   +1024 ms SAG      D/C/E/F 100 100 100  98  komut  880/   0  yon   +823 rota   +829 hata   -6  rota 12424 mm
   +1035 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +821 rota   +830 hata   -9  rota 12424 mm
   +1046 ms SAG      D/C/E/F 100 100 100  99  komut  880/   0  yon   +819 rota   +829 hata  -10  rota 12424 mm
   +1058 ms SAG      D/C/E/F 100 100 100  98  komut  880/   0  yon   +816 rota   +829 hata  -13  rota 12424 mm
   +1069 ms SAG      D/C/E/F 100 100 100  98  komut  880/   0  yon   +814 rota   +829 hata  -15  rota 12424 mm
   +1082 ms SAG      D/C/E/F 100 100 100  99  komut  880/   0  yon   +811 rota   +830 hata  -19  rota 12424 mm
   +1094 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +808 rota   +829 hata  -21  rota 12424 mm
   +1105 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +806 rota   +830 hata  -24  rota 12424 mm
   +1115 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +803 rota   +830 hata  -26  rota 12424 mm
   +1125 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +800 rota   +827 hata  -26  rota 12456 mm
   +1135 ms SAG      D/C/E/F 100 100 100  94  komut  880/   0  yon   +798 rota   +823 hata  -25  rota 12504 mm
   +1145 ms SAG      D/C/E/F 100  98 100  93  komut  880/   0  yon   +795  (ROTADAN KOPUK)
   +1157 ms SAG      D/C/E/F 100  98 100  92  komut  880/   0  yon   +792  (ROTADAN KOPUK)
   +1167 ms SAG      D/C/E/F 100  97 100  93  komut  880/   0  yon   +790  (ROTADAN KOPUK)
   +1177 ms SAG      D/C/E/F 100  95 100  92  komut  880/   0  yon   +787  (ROTADAN KOPUK)
   +1190 ms SAG      D/C/E/F 100  95 100  92  komut  880/   0  yon   +784  (ROTADAN KOPUK)
   +1200 ms SAG      D/C/E/F 100  95  99  91  komut  880/   0  yon   +782  (ROTADAN KOPUK)
   +1211 ms SAG      D/C/E/F 100  95  98  92  komut  880/   0  yon   +779  (ROTADAN KOPUK)
   +1222 ms SAG      D/C/E/F 100  95  99  92  komut  880/   0  yon   +776  (ROTADAN KOPUK)
   +1232 ms SAG      D/C/E/F 100  96  98  91  komut  880/   0  yon   +774  (ROTADAN KOPUK)
   +1260 ms SAG      D/C/E/F 100  96  99  91  komut  880/   0  yon   +771  (ROTADAN KOPUK)
   +1271 ms SAG      D/C/E/F 100  96  97  90  komut  880/   0  yon   +764 rota   +770 hata   -6  rota 13191 mm
   +1283 ms SAG      D/C/E/F 100  96  98  91  komut  880/   0  yon   +762 rota   +764 hata   -3  rota 13188 mm
   +1294 ms SAG      D/C/E/F 100  99  98  90  komut  880/   0  yon   +759 rota   +759 hata   +0  rota 13185 mm
   +1304 ms SAG      D/C/E/F 100 100  97  91  komut  880/   0  yon   +756 rota   +758 hata   -2  rota 13184 mm
   +1315 ms SAG      D/C/E/F 100 100  98  90  komut  880/   0  yon   +754 rota   +757 hata   -4  rota 13184 mm
   +1326 ms SAG      D/C/E/F 100 100 100  91  komut  880/   0  yon   +751 rota   +754 hata   -3  rota 13182 mm
   +1336 ms SAG      D/C/E/F 100 100 100  91  komut  880/   0  yon   +748 rota   +750 hata   -2  rota 13180 mm
   +1347 ms SAG      D/C/E/F 100 100 100  92  komut  880/   0  yon   +746 rota   +745 hata   +1  rota 13177 mm
   +1358 ms SAG      D/C/E/F 100 100 100  91  komut  880/   0  yon   +743 rota   +739 hata   +3  rota 13173 mm
   +1370 ms SAG      D/C/E/F 100 100 100  91  komut  880/   0  yon   +740 rota   +733 hata   +7  rota 13168 mm
   +1382 ms SAG      D/C/E/F 100 100 100  91  komut  880/   0  yon   +737 rota   +731 hata   +6  rota 13166 mm
   +1393 ms SAG      D/C/E/F 100 100 100  89  komut  880/   0  yon   +734 rota   +728 hata   +6  rota 13162 mm
   +1404 ms SAG      D/C/E/F 100 100 100  72  komut  880/   0  yon   +731 rota   +726 hata   +5  rota 13158 mm
   +1415 ms SAG      D/C/E/F 100 100 100  31  komut  880/   0  yon   +729 rota   +724 hata   +4  rota 13155 mm
   +1425 ms SAG      D/C/E/F 100 100 100   2  komut  880/   0  yon   +726 rota   +724 hata   +3  rota 13151 mm
   +1436 ms SAG      D/C/E/F 100 100 100   4  komut  880/   0  yon   +723 rota   +723 hata   +1  rota 13148 mm
   +1448 ms SAG      D/C/E/F 100 100 100  34  komut  880/   0  yon   +721 rota   +722 hata   -1  rota 13145 mm
   +1459 ms SAG      D/C/E/F 100 100 100  76  komut  880/   0  yon   +718 rota   +722 hata   -4  rota 13141 mm
   +1470 ms SAG      D/C/E/F 100 100 100  94  komut  880/   0  yon   +715 rota   +721 hata   -7  rota 13137 mm
   +1481 ms SAG      D/C/E/F 100 100  69  95  komut  880/   0  yon   +712 rota   +722 hata   -9  rota 13133 mm
   +1489 ms SAG      D/C/E/F  97 100  18  95  komut  880/   0  yon   +710 rota   +721 hata  -11  rota 13131 mm
   +1499 ms SAG_BIT  D/C/E/F  96 100   4  93  komut    0/1000  yon   +708 rota   +721 hata  -14  rota 13127 mm
   +1511 ms T        D/C/E/F  93 100  16  94  komut    0/1000  yon   +705 rota   +721 hata  -16  rota 13124 mm
   +1522 ms T        D/C/E/F  99 100  66  93  komut    0/1000  yon   +703 rota   +722 hata  -19  rota 13120 mm
   +1532 ms T        D/C/E/F  97  60 100  94  komut    0/1000  yon   +700 rota   +721 hata  -21  rota 13117 mm
   +1542 ms T        D/C/E/F 100  15 100  94  komut    0/1000  yon   +699 rota   +721 hata  -23  rota 13114 mm
   +1554 ms T        D/C/E/F 100   4 100  93  komut  265/1000  yon   +697 rota   +721 hata  -24  rota 13110 mm
   +1566 ms T        D/C/E/F  94  14 100  90  komut  473/1000  yon   +697 rota   +722 hata  -25  rota 13105 mm
   +1579 ms T        D/C/E/F 100  28 100  95  komut  667/1000  yon   +697 rota   +722 hata  -25  rota 13101 mm
   +1592 ms T        D/C/E/F  96  39 100  93  komut  757/1000  yon   +697 rota   +722 hata  -25  rota 13095 mm
   +1604 ms T        D/C/E/F 100  47 100  90  komut  824/1000  yon   +698 rota   +722 hata  -25  rota 13090 mm
   +1614 ms T        D/C/E/F 100  54 100  94  komut  878/1000  yon   +698 rota   +722 hata  -24  rota 13085 mm
   +1627 ms T        D/C/E/F  99  51 100  91  komut  878/1000  yon   +699 rota   +722 hata  -23  rota 13078 mm
   +1638 ms T        D/C/E/F 100  44 100  94  komut  833/1000  yon   +700 rota   +723 hata  -22  rota 13072 mm
   +1652 ms T        D/C/E/F 100  38 100  95  komut  785/1000  yon   +702 rota   +723 hata  -21  rota 13065 mm
   +1665 ms T        D/C/E/F 100  30 100  95  komut  726/1000  yon   +703 rota   +723 hata  -20  rota 13056 mm
   +1678 ms T        D/C/E/F 100  30 100  94  komut  751/1000  yon   +704 rota   +723 hata  -19  rota 13050 mm
   +1689 ms T        D/C/E/F 100  27 100  93  komut  752/1000  yon   +705 rota   +723 hata  -18  rota 13042 mm
   +1702 ms T        D/C/E/F 100  24  99  93  komut  743/1000  yon   +706 rota   +723 hata  -17  rota 13036 mm
   +1714 ms T        D/C/E/F 100  13 100  95  komut  709/1000  yon   +707 rota   +723 hata  -15  rota 13026 mm
   +1727 ms T        D/C/E/F  92   7 100  93  komut  675/1000  yon   +708 rota   +723 hata  -14  rota 13020 mm
   +1739 ms T        D/C/E/F  41   3 100  94  komut  538/1000  yon   +710 rota   +723 hata  -13  rota 13011 mm
   +1744 ms SOL_BAS  D/C/E/F   5   2 100  94  komut -1000/ 880  yon   +710 rota   +723 hata  -13  rota 13009 mm
   +1754 ms SOL      D/C/E/F   3   2 100  92  komut -1000/ 880  yon   +711 rota   +723 hata  -11  rota 13001 mm
   +1764 ms SOL      D/C/E/F  24   1  81  53  komut -1000/ 880  yon   +712 rota   +722 hata  -10  rota 12994 mm
   +1768 ms SOL_BIT  D/C/E/F  24   1  24   5  komut  940/ 940  yon   +713 rota   +723 hata  -10  rota 12994 mm
   +1780 ms T        D/C/E/F  72   2   2   2  komut 1000/ 656  yon   +714 rota   +723 hata   -9  rota 12988 mm
   +1793 ms T        D/C/E/F 100  14  13  49  komut 1000/ 573  yon   +716 rota   +723 hata   -7  rota 12983 mm
   +1804 ms T        D/C/E/F 100  36  95  85  komut  770/1000  yon   +717 rota   +723 hata   -6  rota 12975 mm
   +1817 ms T        D/C/E/F 100  58  96  88  komut  931/ 948  yon   +719 rota   +723 hata   -4  rota 12970 mm
   +1829 ms T        D/C/E/F 100  80  95  90  komut 1000/ 756  yon   +720 rota   +723 hata   -3  rota 12962 mm
   +1842 ms T        D/C/E/F 100 100  78  89  komut 1000/ 617  yon   +722 rota   +723 hata   -1  rota 12954 mm
   +1855 ms T        D/C/E/F 100 100  34  92  komut 1000/ 452  yon   +723 rota   +723 hata   +0  rota 12945 mm
   +1868 ms T        D/C/E/F 100 100  14  94  komut 1000/ 437  yon   +724 rota   +723 hata   +1  rota 12939 mm
   +1881 ms T        D/C/E/F 100 100   3  95  komut 1000/ 415  yon   +724 rota   +723 hata   +2  rota 12930 mm
   +1894 ms T        D/C/E/F 100 100   3  94  komut 1000/ 536  yon   +725 rota   +723 hata   +2  rota 12923 mm
   +1905 ms T        D/C/E/F 100 100   3  92  komut 1000/ 570  yon   +724 rota   +723 hata   +2  rota 12916 mm
   +1916 ms T        D/C/E/F 100 100   3  95  komut 1000/ 602  yon   +724 rota   +723 hata   +1  rota 12911 mm
   +1926 ms T        D/C/E/F 100 100   4  92  komut 1000/ 630  yon   +723 rota   +723 hata   +1  rota 12905 mm
   +1938 ms T        D/C/E/F 100 100   4  93  komut 1000/ 640  yon   +722 rota   +723 hata   -0  rota 12898 mm
   +1952 ms T        D/C/E/F 100 100   7  93  komut 1000/ 663  yon   +721 rota   +722 hata   -1  rota 12891 mm
   +1964 ms T        D/C/E/F 100 100  17  93  komut 1000/ 733  yon   +720 rota   +723 hata   -3  rota 12882 mm
   +1978 ms T        D/C/E/F 100 100  48  94  komut  998/ 881  yon   +719 rota   +722 hata   -3  rota 12876 mm
   +1990 ms T        D/C/E/F 100 100  69  94  komut  906/ 973  yon   +718 rota   +722 hata   -5  rota 12867 mm
   +2010 ms T        D/C/E/F 100 100  69  94  komut  907/ 972  yon   +717 rota   +722 hata   -5  rota 12864 mm
   +2022 ms T        D/C/E/F 100  64 100  93  komut  612/1000  yon   +715 rota   +722 hata   -7  rota 12847 mm
   +2034 ms T        D/C/E/F 100  47 100  93  komut  578/1000  yon   +714 rota   +722 hata   -8  rota 12838 mm
   +2045 ms T        D/C/E/F 100  31 100  92  komut  592/1000  yon   +714 rota   +722 hata   -8  rota 12829 mm
   +2057 ms T        D/C/E/F 100  16 100  93  komut  558/1000  yon   +714 rota   +723 hata   -8  rota 12822 mm
   +2069 ms T        D/C/E/F 100  13 100  93  komut  591/1000  yon   +714 rota   +723 hata   -8  rota 12812 mm
   +2082 ms T        D/C/E/F 100  13 100  94  komut  644/1000  yon   +715 rota   +723 hata   -8  rota 12806 mm
   +2095 ms T        D/C/E/F 100  23 100  96  komut  732/1000  yon   +716 rota   +723 hata   -7  rota 12796 mm
   +2107 ms T        D/C/E/F 100  34 100  95  komut  799/1000  yon   +717 rota   +723 hata   -6  rota 12791 mm
   +2117 ms T        D/C/E/F 100  45 100  91  komut  864/1000  yon   +718 rota   +723 hata   -5  rota 12783 mm
   +2130 ms T        D/C/E/F 100  61 100  92  komut  943/ 936  yon   +719 rota   +723 hata   -4  rota 12774 mm
   +2142 ms T        D/C/E/F 100  79  91  92  komut 1000/ 754  yon   +720 rota   +723 hata   -3  rota 12768 mm
   +2152 ms T        D/C/E/F 100  93  74  92  komut 1000/ 666  yon   +721 rota   +723 hata   -1  rota 12761 mm
   +2164 ms T        D/C/E/F 100  98  53  92  komut 1000/ 553  yon   +723 rota   +723 hata   -0  rota 12688 mm
   +2177 ms T        D/C/E/F 100  97  31  94  komut 1000/ 453  yon   +724 rota   +723 hata   +1  rota 12625 mm
   +2190 ms T        D/C/E/F 100  98   2  94  komut 1000/ 417  yon   +725 rota   +723 hata   +2  rota 12606 mm
   +2202 ms T        D/C/E/F 100  96   2  95  komut 1000/ 480  yon   +725 rota   +723 hata   +2  rota 12599 mm
   +2214 ms T        D/C/E/F 100  97   2  95  komut 1000/ 541  yon   +725 rota   +723 hata   +2  rota 12590 mm
   +2227 ms T        D/C/E/F 100  99   2  94  komut 1000/ 567  yon   +725 rota   +723 hata   +2  rota 12584 mm
   +2239 ms T        D/C/E/F 100  97   2  95  komut 1000/ 589  yon   +724 rota   +723 hata   +2  rota 12574 mm
   +2252 ms T        D/C/E/F 100  99   1  94  komut 1000/ 593  yon   +724 rota   +723 hata   +1  rota 12567 mm
   +2265 ms T        D/C/E/F 100 100   2  95  komut 1000/ 623  yon   +723 rota   +723 hata   +0  rota 12559 mm
   +2278 ms T        D/C/E/F 100 100   2  94  komut 1000/ 633  yon   +722 rota   +723 hata   -1  rota 12551 mm
   +2288 ms T        D/C/E/F 100 100   2  95  komut 1000/ 646  yon   +721 rota   +723 hata   -2  rota 12543 mm
   +2301 ms T        D/C/E/F 100 100   2  95  komut 1000/ 657  yon   +720 rota   +723 hata   -3  rota 12537 mm
   +2313 ms T        D/C/E/F 100 100   4  95  komut 1000/ 671  yon   +718 rota   +723 hata   -5  rota 12528 mm
   +2325 ms T        D/C/E/F  99 100   4  95  komut 1000/ 671  yon   +717 rota   +723 hata   -6  rota 12522 mm
   +2337 ms T        D/C/E/F 100 100   5  93  komut 1000/ 673  yon   +716 rota   +723 hata   -7  rota 12517 mm
   +2349 ms T        D/C/E/F 100 100   6  92  komut 1000/ 682  yon   +715 rota   +723 hata   -8  rota 12507 mm
   +2362 ms T        D/C/E/F 100 100  24  89  komut 1000/ 765  yon   +714 rota   +723 hata   -9  rota 12502 mm
   +2374 ms T        D/C/E/F 100 100  39  82  komut 1000/ 844  yon   +712 rota   +723 hata  -11  rota 12493 mm
   +2387 ms SAG_BAS  D/C/E/F 100 100  57  29  komut  880/-1000  yon   +711 rota   +723 hata  -12  rota 12487 mm
   +2398 ms SAG      D/C/E/F 100 100  99   6  komut  880/-1000  yon   +710 rota   +721 hata  -11  rota 12478 mm
   +2408 ms SAG      D/C/E/F 100 100 100   0  komut  880/-1000  yon   +709 rota   +719 hata  -10  rota 12471 mm
   +2418 ms SAG      D/C/E/F 100 100 100   0  komut  880/-1000  yon   +708 rota   +714 hata   -6  rota 12465 mm
   +2428 ms SAG      D/C/E/F 100 100 100  14  komut  880/   0  yon   +707 rota   +710 hata   -3  rota 12461 mm
   +2439 ms SAG      D/C/E/F 100 100 100  47  komut  880/   0  yon   +706 rota   +707 hata   -1  rota 12459 mm
   +2451 ms SAG      D/C/E/F 100 100 100  77  komut  880/   0  yon   +705 rota   +704 hata   +2  rota 12456 mm
   +2463 ms SAG      D/C/E/F 100 100 100  91  komut  880/   0  yon   +704 rota   +704 hata   +0  rota 12456 mm
   +2473 ms SAG      D/C/E/F 100 100 100  93  komut  880/   0  yon   +703 rota   +704 hata   -1  rota 12456 mm
   +2485 ms SAG      D/C/E/F 100 100 100  93  komut  880/   0  yon   +701 rota   +704 hata   -3  rota 12456 mm
   +2496 ms SAG      D/C/E/F 100 100 100  94  komut  880/   0  yon   +700 rota   +700 hata   -1  rota 12454 mm
   +2506 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +698 rota   +695 hata   +3  rota 12451 mm
   +2516 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +697 rota   +691 hata   +6  rota 12448 mm
   +2526 ms SAG      D/C/E/F 100 100 100  98  komut  880/   0  yon   +695 rota   +690 hata   +5  rota 12448 mm
   +2536 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +694 rota   +691 hata   +2  rota 12448 mm
   +2548 ms SAG      D/C/E/F 100  97 100  98  komut  880/   0  yon   +691 rota   +691 hata   +1  rota 12448 mm
   +2561 ms SAG      D/C/E/F 100  96 100  94  komut  880/   0  yon   +689 rota   +690 hata   -1  rota 12448 mm
   +2571 ms SAG      D/C/E/F 100  97 100  95  komut  880/   0  yon   +687 rota   +688 hata   -1  rota 12446 mm
   +2582 ms SAG      D/C/E/F 100  96 100  96  komut  880/   0  yon   +685 rota   +680 hata   +4  rota 12442 mm
   +2593 ms SAG      D/C/E/F 100  94 100  96  komut  880/   0  yon   +682 rota   +676 hata   +6  rota 12440 mm
   +2603 ms SAG      D/C/E/F 100  95  98  95  komut  880/   0  yon   +680 rota   +677 hata   +4  rota 12440 mm
   +2614 ms SAG      D/C/E/F 100  94  99  93  komut  880/   0  yon   +678 rota   +676 hata   +1  rota 12440 mm
   +2624 ms SAG      D/C/E/F 100  94  97  92  komut  880/   0  yon   +675 rota   +676 hata   -1  rota 12440 mm
   +2634 ms SAG      D/C/E/F 100  95  97  91  komut  880/   0  yon   +673 rota   +676 hata   -3  rota 12440 mm
   +2646 ms SAG      D/C/E/F 100  94  98  89  komut  880/   0  yon   +670 rota   +673 hata   -3  rota 12438 mm
   +2659 ms SAG      D/C/E/F 100  94  98  74  komut  880/   0  yon   +667 rota   +667 hata   -0  rota 12435 mm
   +2669 ms SAG      D/C/E/F 100  95  96  42  komut  880/   0  yon   +664 rota   +662 hata   +2  rota 12432 mm
   +2681 ms SAG      D/C/E/F 100  97  96   9  komut  880/   0  yon   +662 rota   +662 hata   -1  rota 12432 mm
   +2691 ms SAG      D/C/E/F 100  96  97   2  komut  880/   0  yon   +659 rota   +661 hata   -2  rota 12431 mm
   +2701 ms SAG      D/C/E/F 100  99  96   4  komut  880/   0  yon   +656 rota   +657 hata   -0  rota 12429 mm
   +2711 ms SAG      D/C/E/F 100 100  96  72  komut  880/   0  yon   +654 rota   +650 hata   +4  rota 12424 mm
   +2721 ms SAG      D/C/E/F 100 100  96  90  komut  880/   0  yon   +651 rota   +647 hata   +4  rota 12421 mm
   +2731 ms SAG      D/C/E/F 100 100  87  90  komut  880/   0  yon   +649 rota   +644 hata   +5  rota 12419 mm
   +2759 ms SAG      D/C/E/F 100 100   1  90  komut  880/   0  yon   +642 rota   +638 hata   +4  rota 12411 mm
   +2761 ms SAG      D/C/E/F 100 100   1  90  komut  880/   0  yon   +642 rota   +638 hata   +4  rota 12411 mm
   +2771 ms SAG_BIT  D/C/E/F 100 100   1  89  komut  150/1000  yon   +639 rota   +636 hata   +3  rota 12406 mm
   +2782 ms T        D/C/E/F 100 100  77  87  komut  150/1000  yon   +636 rota   +634 hata   +2  rota 12403 mm
   +2792 ms T        D/C/E/F 100  74  97  89  komut  150/1000  yon   +633 rota   +633 hata   +0  rota 12400 mm
   +2802 ms T        D/C/E/F 100  29  99  89  komut  150/1000  yon   +631 rota   +632 hata   -1  rota 12397 mm
   +2812 ms T        D/C/E/F 100   5 100  91  komut  150/1000  yon   +629 rota   +632 hata   -2  rota 12394 mm
   +2822 ms T        D/C/E/F 100   5 100  89  komut  220/1000  yon   +628 rota   +632 hata   -4  rota 12390 mm
   +2833 ms T        D/C/E/F 100   8 100  92  komut  394/1000  yon   +627 rota   +632 hata   -5  rota 12384 mm
   +2845 ms T        D/C/E/F  99  17 100  90  komut  576/1000  yon   +626 rota   +631 hata   -5  rota 12381 mm
   +2857 ms T        D/C/E/F 100  30 100  93  komut  703/1000  yon   +626 rota   +632 hata   -5  rota 12375 mm
   +2869 ms T        D/C/E/F 100  37 100  87  komut  715/1000  yon   +627 rota   +632 hata   -5  rota 12370 mm
   +2879 ms T        D/C/E/F 100  37 100  88  komut  726/1000  yon   +627 rota   +632 hata   -5  rota 12366 mm
   +2891 ms T        D/C/E/F 100  28 100  92  komut  724/1000  yon   +628 rota   +632 hata   -4  rota 12358 mm
   +2903 ms T        D/C/E/F 100  18 100  89  komut  719/1000  yon   +629 rota   +632 hata   -3  rota 12351 mm
   +2917 ms T        D/C/E/F 100   9 100  93  komut  644/1000  yon   +630 rota   +632 hata   -3  rota 12345 mm
   +2929 ms T        D/C/E/F 100   3 100  94  komut  647/1000  yon   +631 rota   +633 hata   -1  rota 12338 mm
   +2941 ms T        D/C/E/F 100   7 100  92  komut  662/1000  yon   +632 rota   +632 hata   -0  rota 12312 mm
   +2951 ms T        D/C/E/F 100  27 100  96  komut  759/1000  yon   +633 rota   +633 hata   +0  rota 12300 mm
   +2963 ms T        D/C/E/F 100  58 100  92  komut 1000/ 874  yon   +634 rota   +633 hata   +1  rota 12272 mm
   +2976 ms T        D/C/E/F 100 100  31  91  komut 1000/ 385  yon   +636 rota   +633 hata   +3  rota 12263 mm
   +2989 ms T        D/C/E/F 100 100   4  91  komut 1000/ 340  yon   +637 rota   +633 hata   +4  rota 12256 mm
   +2999 ms T        D/C/E/F 100 100   4  92  komut 1000/ 438  yon   +637 rota   +633 hata   +4  rota 12250 mm
   +3012 ms SAG_BAS  D/C/E/F 100 100  31  22  komut  880/-1000  yon   +638 rota   +633 hata   +5  rota 12242 mm
   +3022 ms SAG      D/C/E/F 100 100 100   2  komut  880/-1000  yon   +638 rota   +633 hata   +5  rota 12236 mm
   +3032 ms SAG      D/C/E/F 100  98 100  10  komut  880/-1000  yon   +638 rota   +633 hata   +5  rota 12230 mm
   +3042 ms SAG      D/C/E/F 100  97 100  54  komut  880/-1000  yon   +638 rota   +633 hata   +5  rota 12226 mm
   +3054 ms SAG      D/C/E/F 100  97  98  89  komut  880/   0  yon   +637 rota   +633 hata   +4  rota 12223 mm
   +3064 ms SAG      D/C/E/F 100  98  98  90  komut  880/   0  yon   +637 rota   +633 hata   +4  rota 12221 mm
   +3076 ms SAG      D/C/E/F 100  98 100  98  komut  880/   0  yon   +636 rota   +633 hata   +3  rota 12217 mm
   +3087 ms SAG      D/C/E/F 100  99  98  96  komut  880/   0  yon   +635 rota   +633 hata   +2  rota 12210 mm
   +3097 ms SAG      D/C/E/F 100 100 100  98  komut  880/   0  yon   +634 rota   +633 hata   +1  rota 12201 mm
   +3108 ms SAG      D/C/E/F 100  97  97  93  komut  880/   0  yon   +633 rota   +633 hata   -0  rota 12189 mm
   +3119 ms SAG      D/C/E/F 100 100  98  97  komut  880/   0  yon   +631 rota   +633 hata   -1  rota 12180 mm
   +3130 ms SAG      D/C/E/F 100 100  97  95  komut  880/   0  yon   +630 rota   +633 hata   -3  rota 12168 mm
   +3141 ms SAG      D/C/E/F 100  99  97  93  komut  880/   0  yon   +629 rota   +632 hata   -4  rota 12164 mm
   +3151 ms SAG      D/C/E/F 100  99  99  98  komut  880/   0  yon   +627 rota   +632 hata   -4  rota 12162 mm
   +3161 ms SAG      D/C/E/F 100  98  96  92  komut  880/   0  yon   +625 rota   +630 hata   -5  rota 12158 mm
   +3172 ms SAG      D/C/E/F 100  99  98  93  komut  880/   0  yon   +623 rota   +629 hata   -6  rota 12154 mm
   +3184 ms SAG      D/C/E/F 100 100  96  95  komut  880/   0  yon   +621 rota   +627 hata   -5  rota 12151 mm
   +3194 ms SAG      D/C/E/F 100 100  97  97  komut  880/   0  yon   +619 rota   +623 hata   -4  rota 12148 mm
   +3204 ms SAG      D/C/E/F 100 100  99  95  komut  880/   0  yon   +617 rota   +620 hata   -3  rota 12144 mm
   +3214 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +615 rota   +615 hata   -0  rota 12141 mm
   +3225 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +612 rota   +609 hata   +4  rota 12136 mm
   +3235 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +610 rota   +609 hata   +2  rota 12136 mm
   +3246 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +608 rota   +609 hata   -1  rota 12136 mm
   +3257 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +605 rota   +606 hata   -0  rota 12134 mm
   +3267 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +603 rota   +602 hata   +1  rota 12132 mm
   +3278 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +600 rota   +597 hata   +3  rota 12129 mm
   +3289 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +598 rota   +595 hata   +3  rota 12128 mm
   +3299 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +595 rota   +595 hata   -1  rota 12128 mm
   +3310 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +592 rota   +592 hata   +1  rota 12126 mm
   +3321 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +590 rota   +586 hata   +3  rota 12123 mm
   +3331 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +587 rota   +581 hata   +6  rota 12120 mm
   +3341 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +584 rota   +581 hata   +3  rota 12120 mm
   +3353 ms SAG      D/C/E/F  99 100 100  98  komut  880/   0  yon   +582 rota   +581 hata   +1  rota 12120 mm
   +3364 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +579 rota   +581 hata   -2  rota 12120 mm
   +3374 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +576 rota   +581 hata   -4  rota 12120 mm
   +3386 ms SAG      D/C/E/F 100 100 100  56  komut  880/   0  yon   +573 rota   +578 hata   -4  rota 12118 mm
   +3396 ms SAG      D/C/E/F  99 100 100  19  komut  880/   0  yon   +571 rota   +572 hata   -2  rota 12115 mm
   +3406 ms SAG      D/C/E/F  99 100 100   0  komut  880/   0  yon   +568 rota   +567 hata   +1  rota 12112 mm
   +3416 ms SAG      D/C/E/F 100 100 100   0  komut  880/   0  yon   +566 rota   +567 hata   -2  rota 12112 mm
   +3426 ms SAG      D/C/E/F 100 100 100  24  komut  880/   0  yon   +563 rota   +567 hata   -4  rota 12112 mm
   +3436 ms SAG      D/C/E/F 100 100 100  66  komut  880/   0  yon   +561 rota   +563 hata   -3  rota 12109 mm
   +3448 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +558 rota   +558 hata   -1  rota 12106 mm
   +3459 ms SAG      D/C/E/F 100 100  91  97  komut  880/   0  yon   +555 rota   +554 hata   +1  rota 12101 mm
   +3470 ms SAG      D/C/E/F 100 100  48  98  komut  880/   0  yon   +552 rota   +551 hata   +1  rota 12098 mm
   +3475 ms SAG      D/C/E/F 100 100  10  98  komut  880/   0  yon   +551 rota   +550 hata   +1  rota 12097 mm
   +3486 ms SAG_BIT  D/C/E/F  99  98   1  97  komut    0/1000  yon   +548 rota   +548 hata   +1  rota 12094 mm
   +3507 ms T        D/C/E/F  99  98   6  95  komut    0/1000  yon   +547 rota   +547 hata   +0  rota 12092 mm
   +3519 ms T        D/C/E/F  99  80  85  93  komut    0/1000  yon   +541 rota   +544 hata   -3  rota 12083 mm
   +3531 ms T        D/C/E/F  99  42 100  92  komut  388/1000  yon   +539 rota   +543 hata   -4  rota 12081 mm
   +3543 ms T        D/C/E/F 100  16 100  93  komut  362/1000  yon   +538 rota   +542 hata   -4  rota 12076 mm
   +3556 ms T        D/C/E/F 100   2  98  93  komut  483/1000  yon   +537 rota   +542 hata   -5  rota 12072 mm
   +3568 ms T        D/C/E/F 100   2 100  95  komut  537/1000  yon   +537 rota   +542 hata   -4  rota 12065 mm
   +3578 ms T        D/C/E/F  99   2 100  90  komut  557/1000  yon   +538 rota   +542 hata   -4  rota 12062 mm
   +3591 ms T        D/C/E/F 100   2 100  94  komut  587/1000  yon   +538 rota   +542 hata   -4  rota 12056 mm
   +3601 ms T        D/C/E/F 100   2 100  96  komut  617/1000  yon   +539 rota   +542 hata   -3  rota 12050 mm
   +3614 ms T        D/C/E/F 100   5  99  92  komut  672/1000  yon   +540 rota   +542 hata   -2  rota 12044 mm
   +3626 ms T        D/C/E/F 100  15 100  94  komut  745/1000  yon   +541 rota   +542 hata   -1  rota 12037 mm
   +3638 ms T        D/C/E/F 100  34 100  93  komut  900/ 979  yon   +543 rota   +543 hata   -0  rota 12016 mm
   +3651 ms T        D/C/E/F 100  59  98  94  komut 1000/ 874  yon   +544 rota   +543 hata   +1  rota 11998 mm
   +3664 ms T        D/C/E/F 100 100  85  94  komut 1000/ 639  yon   +546 rota   +543 hata   +3  rota 11987 mm
   +3675 ms T        D/C/E/F 100 100  34  94  komut 1000/ 452  yon   +547 rota   +543 hata   +4  rota 11980 mm
   +3687 ms T        D/C/E/F 100 100  15  95  komut 1000/ 433  yon   +548 rota   +543 hata   +5  rota 11973 mm
   +3698 ms T        D/C/E/F 100 100   3  96  komut 1000/ 404  yon   +548 rota   +543 hata   +5  rota 11967 mm
   +3711 ms T        D/C/E/F 100 100   2  95  komut 1000/ 492  yon   +549 rota   +543 hata   +6  rota 11958 mm
   +3723 ms T        D/C/E/F 100 100   2  97  komut 1000/ 547  yon   +549 rota   +543 hata   +6  rota 11951 mm
   +3735 ms T        D/C/E/F 100 100   1  95  komut 1000/ 578  yon   +548 rota   +543 hata   +5  rota 11943 mm
   +3746 ms T        D/C/E/F 100 100   2  97  komut 1000/ 608  yon   +548 rota   +543 hata   +4  rota 11937 mm
   +3756 ms T        D/C/E/F 100 100   3  96  komut 1000/ 635  yon   +547 rota   +543 hata   +4  rota 11931 mm
   +3769 ms T        D/C/E/F 100 100   4  98  komut 1000/ 658  yon   +546 rota   +543 hata   +3  rota 11924 mm
   +3780 ms T        D/C/E/F 100 100   6  97  komut 1000/ 677  yon   +545 rota   +543 hata   +1  rota 11916 mm
   +3792 ms T        D/C/E/F 100 100   7  96  komut 1000/ 688  yon   +544 rota   +543 hata   +0  rota 11910 mm
   +3803 ms T        D/C/E/F 100 100   9  97  komut 1000/ 707  yon   +542 rota   +543 hata   -1  rota 11902 mm
   +3816 ms T        D/C/E/F 100 100  13  94  komut 1000/ 724  yon   +541 rota   +543 hata   -2  rota 11897 mm
   +3827 ms T        D/C/E/F 100 100  19  91  komut 1000/ 746  yon   +540 rota   +543 hata   -3  rota 11891 mm
   +3838 ms T        D/C/E/F 100 100  40  88  komut 1000/ 826  yon   +539 rota   +543 hata   -5  rota 11883 mm
   +3850 ms T        D/C/E/F  99 100  54  68  komut 1000/ 787  yon   +538 rota   +543 hata   -5  rota 11877 mm
   +3860 ms T        D/C/E/F  99 100  76  37  komut 1000/ 825  yon   +537 rota   +543 hata   -6  rota 11871 mm
   +3868 ms SAG_BAS  D/C/E/F  97 100 100   6  komut  880/-1000  yon   +537 rota   +543 hata   -6  rota 11867 mm
   +3878 ms SAG      D/C/E/F  94 100 100   0  komut  880/-1000  yon   +537 rota   +543 hata   -6  rota 11859 mm
   +3888 ms SAG      D/C/E/F  89  94 100   4  komut  880/-1000  yon   +537 rota   +543 hata   -6  rota 11854 mm
   +3899 ms SAG      D/C/E/F  82  89 100  46  komut  880/-1000  yon   +537 rota   +543 hata   -6  rota 11848 mm
   +3909 ms SAG      D/C/E/F  77  82  95  75  komut  880/   0  yon   +536 rota   +543 hata   -7  rota 11845 mm
   +3919 ms SAG      D/C/E/F  68  75  88  72  komut  880/   0  yon   +536 rota   +542 hata   -7  rota 11841 mm
   +3929 ms SAG      D/C/E/F  66  71  88  77  komut  880/   0  yon   +535 rota   +541 hata   -7  rota 11838 mm
   +3939 ms SAG      D/C/E/F  64  69  86  77  komut  880/   0  yon   +534 rota   +541 hata   -6  rota 11835 mm
   +3951 ms SAG      D/C/E/F  66  69  86  76  komut  880/   0  yon   +533 rota   +540 hata   -6  rota 11832 mm
   +3963 ms SAG      D/C/E/F  66  66  89  84  komut  880/   0  yon   +532 rota   +535 hata   -3  rota 11826 mm
   +3973 ms SAG      D/C/E/F  79  74  89  81  komut  880/   0  yon   +531 rota   +531 hata   -1  rota 11822 mm
   +3985 ms SAG      D/C/E/F  74  74  86  81  komut  880/   0  yon   +529 rota   +528 hata   +1  rota 11820 mm
   +3996 ms SAG      D/C/E/F  76  77  91  90  komut  880/   0  yon   +527 rota   +523 hata   +4  rota 11816 mm
   +4008 ms SAG      D/C/E/F  75  78  89  82  komut  880/   0  yon   +525 rota   +524 hata   +1  rota 11816 mm
   +4021 ms SAG      D/C/E/F  62  67  75  75  komut  880/   0  yon   +523 rota   +523 hata   -1  rota 11816 mm
   +4032 ms SAG      D/C/E/F  64  63  66  68  komut  880/   0  yon   +521 rota   +524 hata   -3  rota 11816 mm
   +4043 ms SAG      D/C/E/F  35  23  49  64  komut  880/   0  yon   +519 rota   +526 hata   -7  rota 11816 mm
   +4055 ms SAG      D/C/E/F   0   5  25  50  komut  880/   0  yon   +516 rota   +524 hata   -8  rota 11816 mm
   +4057 ms SAG      D/C/E/F   0   5  25  50  komut  880/   0  yon   +516 rota   +524 hata   -8  rota 11816 mm
   +4067 ms SAG_BIT  D/C/E/F   0   0   0  39  komut    0/1000  yon   +513 rota   +523 hata  -10  rota 11816 mm
   +4080 ms T        D/C/E/F   0   0   0  66  komut  546/1000  yon   +512 rota   +523 hata  -12  rota 11816 mm
   +4092 ms T        D/C/E/F   0   0   3 100  komut  506/1000  yon   +510 rota   +523 hata  -12  rota 11816 mm
   +4105 ms T        D/C/E/F   0   3  12 100  komut  571/1000  yon   +510 rota   +523 hata  -14  rota 11816 mm
   +4117 ms T        D/C/E/F   0   6  21 100  komut  641/1000  yon   +509 rota   +523 hata  -14  rota 11816 mm
   +4126 ms SOL_BAS  D/C/E/F   0  10  30 100  komut -1000/ 880  yon   +509 rota   +523 hata  -14  rota 11816 mm
   +4136 ms SOL      D/C/E/F   0  16  38 100  komut    0/ 880  yon   +510 rota   +523 hata  -14  rota 11816 mm
   +4147 ms SOL      D/C/E/F   1  24  53 100  komut    0/ 880  yon   +510 rota   +523 hata  -13  rota 11816 mm
   +4158 ms SOL      D/C/E/F   8  35  72 100  komut    0/ 880  yon   +512 rota   +523 hata  -12  rota 11816 mm
   +4170 ms SOL      D/C/E/F  16  49  88 100  komut    0/ 880  yon   +513 rota   +523 hata  -11  rota 11816 mm
   +4182 ms SOL      D/C/E/F  44  82 100 100  komut    0/ 880  yon   +514 rota   +522 hata   -8  rota 11816 mm
   +4193 ms SOL      D/C/E/F  71 100 100 100  komut    0/ 880  yon   +516 rota   +523 hata   -7  rota 11816 mm
   +4204 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 880  yon   +519 rota   +524 hata   -5  rota 11816 mm
   +4215 ms SOL      D/C/E/F 100 100 100  92  komut    0/ 880  yon   +522 rota   +524 hata   -2  rota 11816 mm
   +4226 ms SOL      D/C/E/F 100 100 100  64  komut    0/ 880  yon   +524 rota   +524 hata   +1  rota 11816 mm
   +4237 ms SOL      D/C/E/F 100 100  85  45  komut    0/ 880  yon   +526 rota   +523 hata   +3  rota 11816 mm
   +4260 ms SOL      D/C/E/F 100  55  14   0  komut    0/ 880  yon   +527 rota   +523 hata   +4  rota 11816 mm
   +4269 ms SOL      D/C/E/F  69  25   0   0  komut    0/ 880  yon   +530 rota   +524 hata   +6  rota 11816 mm
   +4281 ms SOL_BIT  D/C/E/F  35   0   0   1  komut  979/ 660  yon   +530 rota   +524 hata   +7  rota 11816 mm
   +4286 ms K        D/C/E/F  14   0   0   1  komut  940/ 940  yon   +530 rota   +524 hata   +7  rota 11816 mm
   +4297 ms K        D/C/E/F   0   0   3   0  komut  940/ 940  yon   +530 rota   +524 hata   +7  rota 11816 mm
```

## Kavsaklar
- eleman 27 X, 15.3 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 23 X, 17.9 sn: K algisi yok, donus -, yon degisimi +3 -> duz gecti
- eleman 17 X, 22.9 sn: K algisi yok, donus [('SAG', 3)], yon degisimi -4 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 26.9 sn: K algisi yok, donus -, yon degisimi +7 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  639 | 10.8 /  3.6 |  9.9 | 4 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  650 | 19.3 /  4.6 | 10.0 | 3 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  627 | 10.9 /  3.8 |  9.5 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  564 | 13.2 /  3.9 | 12.3 | 2 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  614 | 20.1 /  6.0 |  8.5 | 4 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  630 |  9.6 /  2.9 | 13.1 | 2 |  86% | 1
32 R90S  -> 31 L90S  |  316 |  604 | 21.1 /  7.4 |  6.2 | 2 |  96% | 1
31 L90S  -> 30 R90S  |  316 |  525 | 12.7 /  3.1 |  7.8 | 1 |  86% | 1
30 R90S  -> 29 L45S  |  324 |  644 | 15.4 /  5.1 | 10.2 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  628 | 13.8 /  5.2 |  4.7 | 2 |  90% | 1
24 L90C  -> 23 X     |  280 |  600 | 17.1 /  5.8 |  6.5 | 1 |  88% | 1
23 X     -> 22 R90C  |  452 |  622 | 12.3 /  4.0 |  9.3 | 2 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  626 | 16.6 /  5.1 |  7.8 | 4 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  406 | 32.8 / 10.2 |  7.9 | 0 |  28% | 1
17 X     -> 16 L90S  |  292 |  691 |  7.0 /  2.1 |  6.1 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.64 | SOL |  +75 |  379 | 10 L90C (+0) | kose | 18/25/100/93
  2.76 | SAG |  -81 |  430 | 9 R90C (-28) | kose | 100/100/95/15
  3.42 | SAG |  -81 |  422 | 8 R90C (-34) | kose | 100/100/95/16
  4.61 | SOL |  +71 |  336 | 7 L90C (-26) | kose | 29/93/100/94
  5.96 | SOL |  +75 |  382 | 5 L90C (-93) | kose | 24/43/100/97
  6.71 | SOL |  +48 |  252 | 4 L60S (-14) | kose | 12/26/100/94
  7.55 | SAG |  -42 |  258 | 3 R60S (-12) | kose | 100/100/50/33
  8.09 | SAG |  -85 |  420 | 2 R90S (-39) | kose | 100/100/3/6
  8.92 | SOL |  +94 |  459 | 1 L90S (-37) | kose | 14/10/100/94
 10.26 | SOL | +100 |  525 | 34 L90S (-39) | kose | 7/43/1/97
 11.38 | SAG |  -98 |  584 | 32 R90S (-121) | kose | 100/60/100/30
 12.33 | SOL |  +91 |  481 | 31 L90S (-68) | kose | 28/97/9/97
 13.05 | SAG |  -77 |  444 | 30 R90S (-70) | kose | 100/100/100/20
 14.10 | SOL |  +28 |  182 | 29 L45S (+4) | kose | 29/100/100/93
 14.43 | SOL |  +74 |  402 | 28 L90S (-90) | kose | 22/89/12/96
 15.21 | SOL |   +0 |    4 | 28 L90S (+263) | kose | 20/77/30/49
 15.72 | SOL |  +84 |  418 | 26 L90C (-30) | kose | 18/17/99/95
 16.45 | SOL |  +78 |  369 | 25 L90C (-33) | kose | 28/62/100/100
 17.07 | SOL |  +79 |  369 | 24 L90C (-30) | kose | 21/42/100/91
 17.84 | SAG |   -0 |    7 | 23 X (-113) | kavsakta | 64/100/4/19
 18.73 | SAG |  -73 |  400 | 22 R90C (-3) | kose | 100/100/44/12
 19.51 | SOL |  +74 |  360 | 21 L90C (-6) | kose | 4/66/100/97
 20.06 | SOL |  +77 |  392 | 20 L90C (-21) | kose | 11/30/100/91
 21.27 | SOL | +103 |  545 | 19 L90S (-60) | kose | 5/91/44/90
 22.00 | SAG |  -26 |  229 | 19 L90S (+176) | ters_kipirti | 100/100/100/24
 22.35 | SAG |  -66 |  404 | 18 R90S (-19) | kose | 100/3/7/22
 22.91 | SAG |   +3 |   30 | 17 X (-87) | kavsakta | 99/39/98/28
 23.44 | SOL |  +92 |  424 | 16 L90S (-40) | kose | 4/18/100/92
 24.13 | SOL |  +97 |  517 | 15 L90S (-72) | kose | 15/77/1/93
 24.86 | SAG |   -0 |   52 | 14 L90S (+24) | ters_kipirti | 100/100/100/22
 25.70 | SAG | -129 |  673 | 14 L90S (+24) | TERS | 100/96/98/9
 26.61 | SOL |   +3 |   24 | 12 L90S (-139) | kose | 5/2/100/94
 27.26 | SAG |  -72 |  384 | 14 L90S (+87) | TERS | 100/100/57/29
 27.88 | SAG |  -90 |  474 | 15 L90S (+162) | TERS | 100/100/31/22
 28.74 | SAG |  -24 |  199 | 16 L90S (+107) | ters_kipirti | 97/100/100/6
 29.00 | SOL |  +21 |  155 | 16 L90S (+56) | kose | 0/10/30/100

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 36 tetik, 16 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.64 | Sol | 18 | 25 | Keskin | S viraj sonu |
| 2 | 2.76 | Sağ | 15 | 95 | Yay | S viraj 2 |
| 3 | 3.42 | Sağ | 16 | 95 | Yay | S viraj 1 |
| 4 | 4.61 | Sol | 29 | 93 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.96 | Sol | 24 | 43 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.71 | Sol | 12 | 26 | Keskin | çapraz sonu |
| 7 | 7.55 | Sağ | 33 | 50 | Yay | çapraz başlangıcı |
| 8 | 8.09 | Sağ | 6 | 3 | Keskin | iç basamak |
| 9 | 8.92 | Sol | 14 | 10 | Keskin | üst kenar sonu köşesi |
| 10 | 10.26 | Sol | 7 | 43 | Keskin | sol üst köşe (bitişten önce) |
| 11 | 11.38 | Sağ | 30 | 100 | Yay | zikzak 3. köşe |
| 12 | 12.33 | Sol | 28 | 97 | Yay | zikzak 2. köşe |
| 13 | 13.05 | Sağ | 20 | 100 | Yay | zikzak 1. köşe |
| 14 | 14.10 | Sol | 29 | 100 | Yay | zikzak girişi |
| 15 | 14.43 | Sol | 22 | 89 | Yay | sol kenar köşesi |
| 16 | 15.21 | Sol | 20 | 77 | Yay | sol kenar köşesi |
| 17 | 15.72 | Sol | 18 | 17 | Keskin | yuvarlak kare 3. köşe |
| 18 | 16.45 | Sol | 28 | 62 | Yay | yuvarlak kare 2. köşe |
| 19 | 17.07 | Sol | 21 | 42 | Keskin | yuvarlak kare 1. köşe |
| 20 | 17.84 | Sağ | 19 | 4 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 18.73 | Sağ | 12 | 44 | Keskin | yuvarlak kare girişi |
| 22 | 19.51 | Sol | 4 | 66 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 20.06 | Sol | 11 | 30 | Keskin | sol alt yuvarlak köşe |
| 24 | 21.27 | Sol | 5 | 91 | Yay | alt basamak |
| 25 | 22.00 | Sağ | 24 | 100 | Yay | alt basamak |
| 26 | 22.35 | Sağ | 22 | 7 | Keskin | kare çıkışı |
| 27 | 22.91 | Sağ | 28 | 98 | Yay | sağ kare kavşağı (2. geçiş) |
| 28 | 23.44 | Sol | 4 | 18 | Keskin | sağ kare 3. köşe |
| 29 | 24.13 | Sol | 15 | 77 | Yay | sağ kare 2. köşe |
| 30 | 24.86 | Sağ | 22 | 100 | Yay | sağ kare 1. köşe |
| 31 | 25.70 | Sağ | 9 | 98 | Yay | sağ kare 1. köşe |
| 32 | 26.61 | Sol | 5 | 2 | Keskin | sağ kare girişi |
| 33 | 27.26 | Sağ | 29 | 57 | Yay | sağ kare 1. köşe |
| 34 | 27.88 | Sağ | 22 | 31 | Keskin | sağ kare 2. köşe |
| 35 | 28.74 | Sağ | 6 | 100 | Yay | sağ kare 3. köşe |
| 36 | 29.00 | Sol | 0 | 10 | Keskin | sağ kare 3. köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.63 | 1.64 | Sol | 18 | altı | S viraj sonu | 1.64 sn dönüş başladı (okuma 18), 75° / 379 ms |
| 1.66 | 1.67 | Sol | 14 | altı | S viraj sonu | Yeni dönüş yok |
| 1.94 | 1.95 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.97 | 1.98 | Sol | 25 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.76 | 2.76 | Sağ | 15 | altı | S viraj 2 | 2.76 sn dönüş başladı (okuma 15), 81° / 430 ms |
| 2.79 | 2.80 | Sağ | 31 | altı | S viraj 2 | Yeni dönüş yok |
| 3.08 | 3.09 | Sağ | 37 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.13 | 3.14 | Sağ | 33 | altı | S viraj 1 | Yeni dönüş yok |
| 3.41 | 3.42 | Sağ | 16 | altı | S viraj 1 | 3.42 sn dönüş başladı (okuma 16), 81° / 422 ms |
| 3.45 | 3.46 | Sağ | 32 | altı | S viraj 1 | Yeni dönüş yok |
| 3.74 | 3.75 | Sağ | 11 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.78 | 3.79 | Sağ | 14 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.61 | 4.61 | Sol | 29 | altı | kesikli bölümün alt köşesi | 4.61 sn dönüş başladı (okuma 29), 71° / 336 ms |
| 4.67 | 4.67 | Sol | 30 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.85 | 4.87 | Sol | 20 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.90 | 4.91 | Sol | 10 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.96 | 5.96 | Sol | 24 | altı | sağ üst yuvarlak köşe | 5.96 sn dönüş başladı (okuma 24), 75° / 382 ms |
| 5.99 | 6.00 | Sol | 12 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.27 | 6.28 | Sol | 15 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.30 | 6.30 | Sol | 35 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.70 | 6.71 | Sol | 12 | altı | çapraz sonu | 6.71 sn dönüş başladı (okuma 12), 48° / 252 ms, keskin köşe |
| 6.77 | 6.86 | Sol | 8 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.90 | 6.91 | Sol | 11 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.54 | 7.56 | Sağ | 14 | altı | çapraz başlangıcı | 7.55 sn dönüş başladı (okuma 33), 42° / 258 ms, keskin köşe |
| 7.62 | 7.69 | Sağ | 13 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.74 | 7.76 | Sağ | 24 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.09 | 8.09 | Sağ | 43 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.11 | 8.12 | Sağ | 21 | altı | iç basamak | Yeni dönüş yok |
| 8.42 | 8.43 | Sağ | 19 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.46 | 8.47 | Sağ | 22 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.91 | 8.92 | Sol | 14 | altı | üst kenar sonu köşesi | 8.92 sn dönüş başladı (okuma 14), 94° / 459 ms, keskin köşe |
| 8.94 | 8.95 | Sol | 22 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.31 | 9.32 | Sol | 12 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.34 | 9.34 | Sol | 15 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.25 | 10.25 | Sol | 53 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.28 | 10.28 | Sol | 29 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.69 | 10.71 | Sol | 13 | altı | zikzak çıkışı | Yeni dönüş yok |
| 10.74 | 10.75 | Sol | 38 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 11.38 | 11.38 | Sağ | 30 | altı | zikzak 3. köşe | 11.38 sn dönüş başladı (okuma 30), 98° / 584 ms, keskin köşe |
| 11.40 | 11.41 | Sağ | 10 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.87 | 11.88 | Sağ | 28 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 11.91 | 11.91 | Sağ | 35 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 12.33 | 12.33 | Sol | 28 | altı | zikzak 2. köşe | 12.33 sn dönüş başladı (okuma 28), 91° / 481 ms, keskin köşe |
| 12.35 | 12.36 | Sol | 17 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.73 | 12.76 | Sol | 8 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.02 | 13.05 | Sağ | 20 | altı | zikzak 1. köşe | 13.05 sn dönüş başladı (okuma 20), 77° / 444 ms, keskin köşe |
| 13.17 | 13.18 | Sağ | 25 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 13.40 | 13.41 | Sağ | 9 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.44 | 13.46 | Sağ | 15 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.09 | 14.12 | Sol | 14 | altı | zikzak girişi | 14.10 sn dönüş başladı (okuma 29), 28° / 182 ms, keskin köşe |
| 14.21 | 14.23 | Sol | 12 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.42 | 14.43 | Sol | 22 | altı | sol kenar köşesi | 14.43 sn dönüş başladı (okuma 22), 74° / 402 ms, keskin köşe |
| 14.46 | 14.47 | Sol | 25 | altı | sol kenar köşesi | Yeni dönüş yok |
| 14.76 | 14.76 | Sol | 35 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.78 | 14.79 | Sol | 17 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.20 | 15.21 | Sağ | 49 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.20 | 15.21 | Sol | 20 | altı | sol kenar köşesi | 15.21 sn dönüş başladı (okuma 20), 0° / 4 ms, keskin köşe |
| 15.23 | 15.23 | Sağ | 47 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.23 | 15.23 | Sol | 53 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.71 | 15.72 | Sol | 18 | altı | yuvarlak kare 3. köşe | 15.72 sn dönüş başladı (okuma 18), 84° / 418 ms |
| 15.74 | 15.76 | Sol | 11 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.06 | 16.06 | Sol | 8 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.08 | 16.09 | Sol | 8 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.45 | 16.45 | Sol | 28 | altı | yuvarlak kare 2. köşe | 16.45 sn dönüş başladı (okuma 28), 78° / 369 ms |
| 16.50 | 16.51 | Sol | 33 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.74 | 16.75 | Sol | 34 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.78 | 16.78 | Sol | 38 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.06 | 17.07 | Sol | 21 | altı | yuvarlak kare 1. köşe | 17.07 sn dönüş başladı (okuma 21), 79° / 369 ms |
| 17.09 | 17.12 | Sol | 14 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.34 | 17.35 | Sol | 24 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.38 | 17.39 | Sol | 14 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.83 | 17.84 | Sağ | 19 | altı | yuvarlak kare kavşağı (1. geçiş) | 17.84 sn dönüş başladı (okuma 19), 0° / 7 ms |
| 17.84 | 17.84 | Sol | 11 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.86 | 17.86 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 17.86 | 17.86 | Sol | 24 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.73 | 18.73 | Sağ | 12 | altı | yuvarlak kare girişi | 18.73 sn dönüş başladı (okuma 12), 73° / 400 ms |
| 18.75 | 18.75 | Sağ | 14 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.03 | 19.04 | Sağ | 32 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.07 | 19.08 | Sağ | 15 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.51 | 19.51 | Sol | 42 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.53 | 19.54 | Sol | 25 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 19.79 | 19.80 | Sol | 21 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.82 | 19.83 | Sol | 31 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.05 | 20.06 | Sol | 11 | altı | sol alt yuvarlak köşe | 20.06 sn dönüş başladı (okuma 11), 77° / 392 ms |
| 20.09 | 20.10 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.36 | 20.37 | Sol | 17 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.39 | 20.39 | Sol | 35 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.26 | 21.26 | Sol | 52 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 21.29 | 21.29 | Sol | 33 | altı | alt basamak | Yeni dönüş yok |
| 21.75 | 21.75 | Sol | 29 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.77 | 21.77 | Sol | 49 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 21.94 | 22.01 | Sağ | 12 | altı | alt basamak | 22.00 sn dönüş başladı (okuma 24), 26° / 229 ms, keskin köşe |
| 22.16 | 22.17 | Sağ | 37 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 22.35 | 22.35 | Sağ | 22 | altı | kare çıkışı | 22.35 sn dönüş başladı (okuma 22), 66° / 404 ms, keskin köşe |
| 22.38 | 22.39 | Sağ | 17 | altı | kare çıkışı | Yeni dönüş yok |
| 22.65 | 22.66 | Sağ | 9 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.70 | 22.70 | Sağ | 26 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.91 | 22.91 | Sağ | 28 | altı | sağ kare kavşağı (2. geçiş) | 22.91 sn dönüş başladı (okuma 28), 3° / 30 ms |
| 22.95 | 22.95 | Sağ | 19 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.95 | 22.95 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.98 | 22.99 | Sol | 30 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.43 | 23.43 | Sol | 39 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 23.47 | 23.47 | Sol | 52 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 23.79 | 23.79 | Sol | 51 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.82 | 23.82 | Sol | 15 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.12 | 24.13 | Sol | 15 | altı | sağ kare 2. köşe | 24.13 sn dönüş başladı (okuma 15), 97° / 517 ms, keskin köşe |
| 24.15 | 24.15 | Sol | 25 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 24.57 | 24.58 | Sol | 9 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.84 | 24.88 | Sağ | 22 | altı | sağ kare 1. köşe | 24.86 sn dönüş başladı (okuma 22), 0° / 52 ms, keskin köşe |
| 24.90 | 24.90 | Sol | 55 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 24.93 | 24.93 | Sol | 28 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 25.69 | 25.70 | Sağ | 9 | altı | sağ kare 1. köşe | 25.70 sn dönüş başladı (okuma 9), 129° / 673 ms, keskin köşe |
| 25.72 | 25.73 | Sağ | 26 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 25.77 | 25.78 | Sol | 8 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.27 | 26.28 | Sağ | 31 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.32 | 26.32 | Sağ | 34 | altı | sağ kare girişi | Yeni dönüş yok |
| 26.61 | 26.61 | Sol | 41 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 26.63 | 26.63 | Sağ | 53 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 26.63 | 26.65 | Sol | 24 | altı | sağ kare girişi | Yeni dönüş yok |
| 26.66 | 26.66 | Sağ | 49 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare girişi arası | Yeni dönüş yok |
| 27.26 | 27.26 | Sağ | 29 | altı | sağ kare 1. köşe | 27.26 sn dönüş başladı (okuma 29), 72° / 384 ms, keskin köşe |
| 27.30 | 27.31 | Sağ | 14 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 27.53 | 27.55 | Sağ | 9 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 27.58 | 27.58 | Sağ | 72 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 27.88 | 27.88 | Sağ | 22 | altı | sağ kare 2. köşe | 27.88 sn dönüş başladı (okuma 22), 90° / 474 ms, keskin köşe |
| 27.90 | 27.91 | Sağ | 10 | altı | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 28.25 | 28.27 | Sağ | 19 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 28.30 | 28.30 | Sağ | 24 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 28.72 | 28.73 | Sağ | 37 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 28.77 | 28.77 | Sağ | 46 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 28.79 | 28.79 | Sağ | 72 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 28.79 | 28.83 | Sol | 64 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 28.85 | 28.85 | Sol | 74 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 28.89 | 28.91 | Sol | 35 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 28.90 | 28.95 | Sağ | 39 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 29.03 | 29.06 | Sol | 8 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 29.09 | 29.11 | Sağ | 45 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 29.14 | 29.16 | Sol | 14 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.5, 9 R90C 2.8, 8 R90C 3.5, 7 L90C 4.7, 6 GAP 5.6, 5 L90C 6.0, 4 L60S 6.7, 3 R60S 7.6, 2 R90S 8.2, 1 L90S 9.0, 34 L90S 10.4, 33 L45S 10.8, 32 R90S 11.5, 31 L90S 12.4, 30 R90S 13.2, 29 L45S 14.1, 28 L90S 14.5, 27 X 15.5, 26 L90C 15.8, 25 L90C 16.5, 24 L90C 17.1, 23 X 18.0, 22 R90C 18.7, 21 L90C 19.5, 20 L90C 20.1, 19 L90S 21.4, 18 R90S 22.4, 17 X 23.1, 16 L90S 23.5, 15 L90S 24.3, 14 L90S 24.6, 13 X 26.1, 12 L90S 26.1

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test19/2026-12-01-kuzeyking-yarisma-saha-gap-test19_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test19/2026-12-01-kuzeyking-yarisma-saha-gap-test19_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test19/2026-12-01-kuzeyking-yarisma-saha-gap-test19_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test19/2026-12-01-kuzeyking-yarisma-saha-gap-test19_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test19/2026-12-01-kuzeyking-yarisma-saha-gap-test19_olay1.png
