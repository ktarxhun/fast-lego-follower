# Kosu analizi: 2026-11-26-pyb3-v31-kosu1

Kaynak: YOGUN bellek kaydi (3220 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 35.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 5.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 11304 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 66 (kose 56, duzlukte duzeltme 2, kavsakta 4, ters taraf kipirtisi 4, TERS 0), donuslerde toplam 12.7 sn. Ani teker komut degisimi 310 (8.7/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (33.57 - 35.37 sn)
Yer: rota 11288 mm: onceki eleman 19 L90S (360 mm geride), sonraki 17 X (252 mm ileride)
- 300 mm robot yolunda rota 40 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -121 ms robotun SAGINDA 11 mm, -116 ms robotun SAGINDA 13 mm, -105 ms robotun SAGINDA 21 mm, -95 ms robotun SAGINDA 36 mm
- olaydan onceki 9 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -105 ms SAG      D/C/E/F 100  70  34   3  komut  620/-1000  yon   +719 rota   +724 hata   -5  rota 11251 mm
     -95 ms SAG      D/C/E/F  99  99  99  64  komut  620/-1000  yon   +718 rota   +724 hata   -6  rota 11256 mm
     -85 ms SAG      D/C/E/F 100  99  98 100  komut  620/   0  yon   +718 rota   +724 hata   -6  rota 11260 mm
     -75 ms SAG      D/C/E/F 100  99  98  99  komut  620/   0  yon   +717 rota   +723 hata   -6  rota 11263 mm
     -65 ms SAG      D/C/E/F 100  99  98  99  komut  620/   0  yon   +717 rota   +723 hata   -5  rota 11268 mm
     -54 ms SAG      D/C/E/F 100  98  98  99  komut  620/   0  yon   +717 rota   +722 hata   -5  rota 11272 mm
     -42 ms SAG      D/C/E/F 100  98  98  99  komut  620/   0  yon   +716 rota   +720 hata   -4  rota 11276 mm
     -32 ms SAG      D/C/E/F  99  97  98  99  komut  620/   0  yon   +716 rota   +719 hata   -3  rota 11279 mm
     -22 ms SAG      D/C/E/F  99  96  98  99  komut  620/   0  yon   +714 rota   +717 hata   -3  rota 11282 mm
     -11 ms SAG      D/C/E/F  99  96  98  99  komut  620/   0  yon   +713 rota   +715 hata   -2  rota 11284 mm
      +0 ms SAG      D/C/E/F  98  96  97  99  komut  620/   0  yon   +710 rota   +712 hata   -2  rota 11288 mm
     +10 ms SAG      D/C/E/F  98  95  97  99  komut  620/   0  yon   +708 rota   +708 hata   -1  rota 11291 mm
     +21 ms SAG      D/C/E/F  98  95  97  99  komut  620/   0  yon   +705 rota   +704 hata   +1  rota 11294 mm
     +32 ms SAG      D/C/E/F  98  95  97  99  komut  620/   0  yon   +701 rota   +703 hata   -1  rota 11296 mm
     +42 ms SAG      D/C/E/F  97  94  96  99  komut  620/   0  yon   +698 rota   +702 hata   -4  rota 11296 mm
     +52 ms SAG      D/C/E/F  97  95  95  99  komut  620/   0  yon   +695 rota   +697 hata   -2  rota 11299 mm
     +63 ms SAG      D/C/E/F  97  96  96  99  komut  620/   0  yon   +691 rota   +690 hata   +1  rota 11303 mm
     +74 ms SAG      D/C/E/F  97  96  96  99  komut  620/   0  yon   +687 rota   +685 hata   +3  rota 11306 mm
     +85 ms SAG      D/C/E/F  96  96  96  98  komut  620/   0  yon   +684 rota   +680 hata   +3  rota 11308 mm
     +95 ms SAG      D/C/E/F  97  97  96  98  komut  620/   0  yon   +680 rota   +676 hata   +5  rota 11311 mm
    +105 ms SAG      D/C/E/F  97  97  97  98  komut  620/   0  yon   +678 rota   +674 hata   +4  rota 11312 mm
    +117 ms SAG      D/C/E/F  96  97  97  98  komut  620/   0  yon   +674 rota   +672 hata   +1  rota 11312 mm
    +128 ms SAG      D/C/E/F  96  97  97  98  komut  620/   0  yon   +670 rota   +674 hata   -4  rota 11312 mm
    +139 ms SAG      D/C/E/F  97  98  97  45  komut  620/   0  yon   +667 rota   +672 hata   -4  rota 11313 mm
    +149 ms SAG      D/C/E/F  97  98  98   3  komut  620/   0  yon   +664 rota   +667 hata   -3  rota 11316 mm
    +160 ms SAG      D/C/E/F  97  98  98   2  komut  620/   0  yon   +661 rota   +663 hata   -2  rota 11318 mm
    +170 ms SAG      D/C/E/F  98  98  98  21  komut  620/   0  yon   +658 rota   +658 hata   +0  rota 11321 mm
    +182 ms SAG      D/C/E/F  98  98  98  77  komut  620/   0  yon   +656 rota   +654 hata   +2  rota 11324 mm
    +192 ms SAG      D/C/E/F  98  98  69  99  komut  620/   0  yon   +653 rota   +650 hata   +3  rota 11327 mm
    +201 ms SAG      D/C/E/F  98  98  21  99  komut  620/   0  yon   +652 rota   +648 hata   +4  rota 11328 mm
    +211 ms SAG_BIT  D/C/E/F  99  98   2  98  komut -700/ 950  yon   +649 rota   +649 hata   +1  rota 11328 mm
    +221 ms T        D/C/E/F  99  98   0  98  komut -700/ 950  yon   +648 rota   +648 hata   -0  rota 11328 mm
    +242 ms T        D/C/E/F  99  98   0  98  komut -700/ 950  yon   +646 rota   +648 hata   -1  rota 11328 mm
    +253 ms T        D/C/E/F  99  99  56  97  komut -700/ 950  yon   +643 rota   +646 hata   -4  rota 11328 mm
    +266 ms T        D/C/E/F 100  99  80  97  komut  547/ 612  yon   +642 rota   +645 hata   -4  rota 11328 mm
    +279 ms T        D/C/E/F 100  99  91  97  komut  763/ 466  yon   +642 rota   +647 hata   -5  rota 11328 mm
    +289 ms T        D/C/E/F 100  99  71  97  komut 1000/ 277  yon   +643 rota   +648 hata   -5  rota 11328 mm
    +301 ms T        D/C/E/F 100  99  24  97  komut 1000/ 352  yon   +644 rota   +648 hata   -3  rota 11328 mm
    +314 ms T        D/C/E/F 100  99   1  98  komut 1000/ 335  yon   +647 rota   +647 hata   -0  rota 11328 mm
    +327 ms T        D/C/E/F 100  99  40  99  komut  927/ 472  yon   +650 rota   +648 hata   +2  rota 11328 mm
    +339 ms T        D/C/E/F  99  98  99  92  komut  992/ 407  yon   +652 rota   +648 hata   +4  rota 11328 mm
    +343 ms SAG_BAS  D/C/E/F  99  98  99  29  komut  620/-1000  yon   +653 rota   +648 hata   +5  rota 11328 mm
    +355 ms SAG      D/C/E/F  99  98  99   2  komut  620/-1000  yon   +655 rota   +648 hata   +7  rota 11328 mm
    +365 ms SAG      D/C/E/F  98  97  98   1  komut  620/-1000  yon   +656 rota   +647 hata   +9  rota 11328 mm
    +376 ms SAG      D/C/E/F  97  95  97   4  komut  620/  60  yon   +657 rota   +648 hata  +10  rota 11328 mm
    +386 ms SAG      D/C/E/F  97  94  97  31  komut  620/  60  yon   +658 rota   +649 hata  +10  rota 11328 mm
    +398 ms SAG      D/C/E/F  98  96  97  64  komut  620/  60  yon   +659 rota   +648 hata  +10  rota 11328 mm
    +410 ms SAG      D/C/E/F  97  95  97  98  komut  620/  60  yon   +658 rota   +648 hata  +10  rota 11328 mm
    +420 ms SAG      D/C/E/F  97  94  96  98  komut  620/  60  yon   +658 rota   +648 hata  +10  rota 11328 mm
    +432 ms SAG      D/C/E/F  96  94  96  89  komut  620/  60  yon   +657 rota   +648 hata   +9  rota 11328 mm
    +444 ms SAG      D/C/E/F  96  94  96  45  komut  620/  60  yon   +654 rota   +649 hata   +6  rota 11328 mm
    +455 ms SAG      D/C/E/F  96  93  96   8  komut  620/  60  yon   +652 rota   +649 hata   +4  rota 11328 mm
    +465 ms SAG      D/C/E/F  96  93  96   4  komut  620/  60  yon   +650 rota   +648 hata   +2  rota 11328 mm
    +476 ms SAG      D/C/E/F  96  94  97  55  komut  620/  60  yon   +647 rota   +648 hata   -1  rota 11328 mm
    +487 ms SAG      D/C/E/F  96  96  97  99  komut  620/  60  yon   +644 rota   +649 hata   -5  rota 11328 mm
    +499 ms SAG      D/C/E/F  96  97   7  99  komut  620/  60  yon   +641 rota   +648 hata   -7  rota 11328 mm
    +501 ms SAG      D/C/E/F  96  97   7  99  komut  620/  60  yon   +641 rota   +648 hata   -7  rota 11328 mm
    +511 ms SAG_BIT  D/C/E/F  96  97   1  99  komut -700/ 950  yon   +638 rota   +647 hata  -10  rota 11328 mm
    +521 ms T        D/C/E/F  97  98   9  98  komut -700/ 950  yon   +635 rota   +647 hata  -12  rota 11328 mm
    +531 ms T        D/C/E/F  98  98  74  98  komut -700/ 950  yon   +633 rota   +646 hata  -13  rota 11328 mm
    +541 ms T        D/C/E/F  98  99  99  98  komut -700/ 950  yon   +631 rota   +648 hata  -17  rota 11328 mm
    +551 ms T        D/C/E/F  98  62  98  98  komut -700/ 950  yon   +628 rota   +647 hata  -19  rota 11328 mm
    +561 ms T        D/C/E/F  99   5  98  97  komut  245/ 914  yon   +627 rota   +646 hata  -20  rota 11328 mm
    +572 ms T        D/C/E/F  99   3  98  97  komut  274/ 955  yon   +625 rota   +645 hata  -20  rota 11328 mm
    +584 ms T        D/C/E/F  99   4  98  97  komut  400/ 899  yon   +624 rota   +645 hata  -21  rota 11328 mm
    +595 ms T        D/C/E/F 100   5  98  97  komut  587/ 782  yon   +624 rota   +648 hata  -23  rota 11328 mm
    +606 ms T        D/C/E/F 100   2  98  98  komut  616/ 783  yon   +625 rota   +648 hata  -22  rota 11328 mm
    +618 ms T        D/C/E/F  99   1  98  97  komut  615/ 784  yon   +626 rota   +648 hata  -22  rota 11328 mm
    +631 ms T        D/C/E/F  99   3  98  98  komut  622/ 777  yon   +627 rota   +648 hata  -20  rota 11328 mm
    +642 ms T        D/C/E/F  99  13  98  98  komut  651/ 749  yon   +628 rota   +648 hata  -19  rota 11328 mm
    +656 ms T        D/C/E/F  99  37  97  98  komut  718/ 682  yon   +630 rota   +648 hata  -18  rota 11328 mm
    +669 ms T        D/C/E/F  99  99  98  98  komut 1000/ 337  yon   +632 rota   +648 hata  -16  rota 11328 mm
    +681 ms T        D/C/E/F  99  98  79  98  komut 1000/ 293  yon   +634 rota   +648 hata  -14  rota 11328 mm
    +692 ms T        D/C/E/F  99  98  42  98  komut  998/ 402  yon   +636 rota   +648 hata  -12  rota 11328 mm
    +704 ms T        D/C/E/F  99  98  11  98  komut 1000/ 353  yon   +638 rota   +648 hata  -10  rota 11328 mm
    +716 ms T        D/C/E/F  99  97   0  99  komut 1000/ 347  yon   +640 rota   +648 hata   -8  rota 11328 mm
    +729 ms T        D/C/E/F  99  97   9  99  komut 1000/ 378  yon   +642 rota   +648 hata   -6  rota 11328 mm
    +741 ms T        D/C/E/F  98  97  53  99  komut  885/ 514  yon   +644 rota   +648 hata   -4  rota 11328 mm
    +754 ms T        D/C/E/F  98  97 100  99  komut 1000/ 395  yon   +646 rota   +648 hata   -1  rota 11328 mm
    +764 ms T        D/C/E/F  97  96  99  56  komut 1000/ 294  yon   +648 rota   +648 hata   +0  rota 11328 mm
    +769 ms SAG_BAS  D/C/E/F  97  96  99   8  komut  620/-1000  yon   +649 rota   +648 hata   +1  rota 11328 mm
    +779 ms SAG      D/C/E/F  97  96  99   1  komut  620/-1000  yon   +651 rota   +648 hata   +3  rota 11328 mm
    +789 ms SAG      D/C/E/F  97  96  99   3  komut  620/-1000  yon   +652 rota   +647 hata   +5  rota 11328 mm
    +799 ms SAG      D/C/E/F  96  95  99  29  komut  620/-1000  yon   +654 rota   +648 hata   +6  rota 11328 mm
    +809 ms SAG      D/C/E/F  96  95  99  89  komut  620/  60  yon   +655 rota   +648 hata   +7  rota 11328 mm
    +821 ms SAG      D/C/E/F  96  95  99 100  komut  620/  60  yon   +656 rota   +648 hata   +8  rota 11328 mm
    +832 ms SAG      D/C/E/F  96  94  98 100  komut  620/  60  yon   +657 rota   +648 hata   +9  rota 11328 mm
    +843 ms SAG      D/C/E/F  97  94  98 100  komut  620/  60  yon   +658 rota   +648 hata  +10  rota 11328 mm
    +855 ms SAG      D/C/E/F  97  95  98 100  komut  620/  60  yon   +658 rota   +648 hata  +10  rota 11328 mm
    +866 ms SAG      D/C/E/F  97  95  98 100  komut  620/  60  yon   +657 rota   +648 hata   +9  rota 11328 mm
    +876 ms SAG      D/C/E/F  97  95  98 100  komut  620/  60  yon   +657 rota   +648 hata   +9  rota 11328 mm
    +886 ms SAG      D/C/E/F  97  95  97 100  komut  620/  60  yon   +656 rota   +648 hata   +8  rota 11328 mm
    +896 ms SAG      D/C/E/F  97  96  97 100  komut  620/  60  yon   +656 rota   +648 hata   +8  rota 11328 mm
    +906 ms SAG      D/C/E/F  97  97  97 100  komut  620/  60  yon   +655 rota   +648 hata   +7  rota 11328 mm
    +917 ms SAG      D/C/E/F  98  98  98  87  komut  620/  60  yon   +654 rota   +648 hata   +6  rota 11328 mm
    +928 ms SAG      D/C/E/F  98  98  98  56  komut  620/  60  yon   +654 rota   +648 hata   +6  rota 11328 mm
    +939 ms SAG      D/C/E/F  98  99  99  33  komut  620/  60  yon   +653 rota   +648 hata   +5  rota 11328 mm
    +949 ms SAG      D/C/E/F  99  99  99  15  komut  620/  60  yon   +653 rota   +648 hata   +5  rota 11328 mm
    +959 ms SAG      D/C/E/F  99  99 100   6  komut  620/  60  yon   +652 rota   +648 hata   +5  rota 11328 mm
    +969 ms SAG      D/C/E/F  99  99 100   5  komut  620/  60  yon   +652 rota   +648 hata   +4  rota 11328 mm
    +980 ms SAG      D/C/E/F 100  99 100   4  komut  620/  60  yon   +652 rota   +648 hata   +4  rota 11328 mm
    +990 ms SAG      D/C/E/F 100  99 100   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1000 ms SAG      D/C/E/F 100  99 100   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1011 ms SAG      D/C/E/F 100  99 100   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1021 ms SAG      D/C/E/F 100  98  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1033 ms SAG      D/C/E/F 100  98  99   3  komut  620/  60  yon   +651 rota   +648 hata   +3  rota 11328 mm
   +1044 ms SAG      D/C/E/F 100  97  98   3  komut  620/  60  yon   +651 rota   +648 hata   +3  rota 11328 mm
   +1055 ms SAG      D/C/E/F 100  97  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1076 ms SAG      D/C/E/F 100  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1087 ms SAG      D/C/E/F  99  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1097 ms SAG      D/C/E/F  99  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1108 ms SAG      D/C/E/F  99  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1118 ms SAG      D/C/E/F  98  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1130 ms SAG      D/C/E/F  98  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1141 ms SAG      D/C/E/F  98  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1151 ms SAG      D/C/E/F  97  96  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1163 ms SAG      D/C/E/F  97  96  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1174 ms SAG      D/C/E/F  97  96  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1186 ms SAG      D/C/E/F  96  96  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1196 ms SAG      D/C/E/F  96  96  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1208 ms SAG      D/C/E/F  96  96  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1220 ms SAG      D/C/E/F  96  96  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1232 ms SAG      D/C/E/F  96  95  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1243 ms SAG      D/C/E/F  96  95  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1253 ms SAG      D/C/E/F  96  95  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1264 ms SAG      D/C/E/F  96  95  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1274 ms SAG      D/C/E/F  97  95  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1284 ms SAG      D/C/E/F  97  96  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1296 ms SAG      D/C/E/F  97  96  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1307 ms SAG      D/C/E/F  98  96  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1319 ms SAG      D/C/E/F  98  98  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1330 ms SAG      D/C/E/F  99  98  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1341 ms SAG      D/C/E/F  99  99  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1353 ms SAG      D/C/E/F  99  99  97   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1365 ms SAG      D/C/E/F 100  99  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1375 ms SAG      D/C/E/F 100  99  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1385 ms SAG      D/C/E/F 100  99  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1397 ms SAG      D/C/E/F 100  99  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1408 ms SAG      D/C/E/F 100  99  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1418 ms SAG      D/C/E/F 100  99  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1429 ms SAG      D/C/E/F 100  99  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1440 ms SAG      D/C/E/F 100  98  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1450 ms SAG      D/C/E/F 100  97  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1461 ms SAG      D/C/E/F 100  97  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1472 ms SAG      D/C/E/F 100  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1483 ms SAG      D/C/E/F  99  95  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1496 ms SAG      D/C/E/F  99  95  96   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1506 ms SAG      D/C/E/F  98  94  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1517 ms SAG      D/C/E/F  98  94  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1527 ms SAG      D/C/E/F  98  94  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1538 ms SAG      D/C/E/F  97  95  96   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1549 ms SAG      D/C/E/F  97  95  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1560 ms SAG      D/C/E/F  97  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1570 ms SAG      D/C/E/F  96  96  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1581 ms SAG      D/C/E/F  96  96  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1591 ms SAG      D/C/E/F  96  96  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1604 ms SAG      D/C/E/F  96  96  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1614 ms SAG      D/C/E/F  96  96  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1624 ms SAG      D/C/E/F  96  97  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1635 ms SAG      D/C/E/F  96  97  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1645 ms SAG      D/C/E/F  96  97  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1657 ms SAG      D/C/E/F  97  97  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1668 ms SAG      D/C/E/F  97  97  98   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1679 ms SAG      D/C/E/F  98  97  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1690 ms SAG      D/C/E/F  98  96  96   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1701 ms SAG      D/C/E/F  98  97  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1713 ms SAG      D/C/E/F  99  97  96   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1725 ms SAG      D/C/E/F  99  97  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1737 ms SAG      D/C/E/F 100  97  96   2  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1747 ms SAG      D/C/E/F 100  98  96   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1758 ms SAG      D/C/E/F 100  98  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1769 ms SAG      D/C/E/F 100  99  97   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1779 ms SAG      D/C/E/F 100  99  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1790 ms SAG      D/C/E/F 100  99  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1801 ms SAG      D/C/E/F 100  99  98   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1812 ms SAG      D/C/E/F 100  99  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1823 ms SAG      D/C/E/F 100  99  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1834 ms SAG      D/C/E/F 100  98  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
   +1845 ms SAG      D/C/E/F 100  98  99   3  komut  620/  60  yon   +651 rota   +648 hata   +4  rota 11328 mm
```

## Kavsaklar
- eleman 27 X, 22.6 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 23 X, 27.0 sn: K algisi yok, donus [('SAG', -1)], yon degisimi -4 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  447 | 33.7 / 10.4 | 12.6 | 4 |  77% | 1
 8 R90C  ->  7 L90C  |  428 |  632 | 21.4 /  6.6 |  6.4 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  442 | 29.4 /  9.1 | 11.1 | 3 |  78% | 1
 2 R90S  ->  1 L90S  |  316 |  407 | 21.1 /  5.3 | 18.3 | 3 |  89% | 0
 1 L90S  -> 34 L90S  |  616 |  433 | 49.9 / 13.9 |  2.0 | 4 |  80% | 2
33 L45S  -> 32 R90S  |  324 |  642 |  6.8 /  1.4 | 15.5 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  570 | 14.0 /  5.2 |  5.2 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  391 | 36.0 /  9.9 | 15.8 | 3 |  75% | 0
30 R90S  -> 29 L45S  |  324 |  382 | 36.0 / 11.8 |  5.2 | 1 |  70% | 1
28 L90S  -> 27 X     |  344 |  571 | 11.8 /  3.6 |  4.6 | 2 |  94% | 1
24 L90C  -> 23 X     |  280 |  382 | 32.4 /  8.9 | 19.4 | 2 |  74% | 0
23 X     -> 22 R90C  |  452 |  409 | 36.9 / 10.2 | 12.3 | 3 |  62% | 3
20 L90C  -> 19 L90S  |  540 |  588 | 22.5 /  6.7 |  7.2 | 3 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  556 | 13.3 /  4.7 |  4.8 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.53 | SOL |  +59 |  230 | 10 L90C (-12) | kose | 15/99/97/98
  1.92 | SOL |  +20 |  168 | 10 L90C (+104) | kose | 9/96/97/99
  2.51 | SOL |  +17 |  127 | 10 L90C (+144) | kose | 25/97/96/96
  2.72 | SAG |  -11 |   86 | 10 L90C (+192) | ters_kipirti | 99/99/99/0
  2.99 | SAG |  -18 |  142 | 10 L90C (+243) | ters_kipirti | 96/94/97/29
  3.73 | SAG |  -24 |  112 | 9 R90C (-19) | kose | 96/96/98/23
  4.07 | SAG |  -41 |  180 | 9 R90C (+48) | kose | 96/93/37/8
  4.60 | SAG |  -23 |  155 | 9 R90C (+128) | kose | 98/99/99/21
  4.85 | SOL |   +9 |   56 | 8 R90C (-67) | ters_kipirti | 1/98/97/98
  5.23 | SAG |  -54 |  209 | 8 R90C (+20) | kose | 96/96/26/33
  5.64 | SAG |  -20 |  151 | 8 R90C (+116) | kose | 96/97/100/19
  6.07 | SAG |  -15 |  117 | 8 R90C (+148) | kose | 96/98/98/33
  7.07 | SOL |  +42 |  232 | 7 L90C (-25) | kose | 16/98/98/100
  7.47 | SOL |  +22 |  172 | 7 L90C (+72) | kose | 10/90/93/95
  7.85 | SOL |  +22 |  143 | 7 L90C (+120) | kose | 21/96/96/97
  9.04 | SOL |  +59 |  225 | 5 L90C (+26) | kose | 3/97/98/97
  9.43 | SOL |  +19 |  155 | 5 L90C (+128) | kose | 27/98/99/100
 10.05 | SOL |  +42 |  208 | 4 L60S (-18) | kose | 30/73/97/88
 10.52 | SOL |  +15 |  113 | 4 L60S (+149) | kose | 28/97/99/98
 11.29 | SAG |  -38 |  195 | 3 R60S (+20) | kose | 97/96/93/0
 11.71 | SAG |  -16 |  131 | 3 R60S (+52) | kose | 95/96/98/15
 12.38 | SAG |  -79 |  386 | 2 R90S (-38) | kose | 98/97/9/0
 12.90 | SAG |  -15 |  164 | 2 R90S (+96) | kose | 97/96/97/7
 13.52 | SOL |  +68 |  204 | 1 L90S (-19) | kose | 8/0/96/99
 13.90 | SOL |  +20 |  151 | 1 L90S (+48) | kose | 24/96/96/96
 14.40 | SOL |  +16 |  134 | 1 L90S (+82) | kose | 28/96/97/100
 15.00 | SAG |  -16 |  128 | - | duzeltme | 99/95/97/33
 15.21 | SOL |   +9 |   61 | - | duzeltme | 0/97/95/97
 15.73 | SOL |  +99 |  439 | 34 L90S (-34) | kose | 0/48/99/100
 16.82 | SAG |  -74 |  257 | 32 R90S (-25) | kose | 100/100/0/3
 17.24 | SAG |  -19 |  162 | 32 R90S (+52) | kose | 99/98/99/26
 18.00 | SOL |  +79 |  358 | 31 L90S (-23) | kose | 0/0/99/99
 18.50 | SOL |  +16 |  164 | 31 L90S (+119) | kose | 19/99/98/99
 19.12 | SAG |  -78 |  258 | 30 R90S (-20) | kose | 100/99/0/0
 19.52 | SAG |  -20 |  186 | 30 R90S (+56) | kose | 100/98/98/0
 19.94 | SAG |  -18 |  130 | 30 R90S (+157) | kose | 97/95/96/14
 20.59 | SOL |  +42 |  220 | 29 L45S (-28) | kose | 2/100/100/100
 21.45 | SOL |  +64 |  212 | 28 L90S (+0) | kose | 15/25/97/97
 21.86 | SOL |  +19 |  143 | 28 L90S (+56) | kose | 32/98/99/100
 22.46 | SOL |   +0 |    5 | 27 X (-140) | kavsakta | 1/1/9/77
 23.07 | SOL |  +56 |  295 | 26 L90C (-4) | kose | 12/97/97/99
 23.50 | SOL |  +21 |  209 | 26 L90C (+104) | kose | 0/98/96/99
 23.95 | SOL |  +20 |  139 | 26 L90C (+136) | kose | 33/99/94/96
 24.49 | SOL |  +57 |  213 | 25 L90C (-3) | kose | 5/60/97/99
 24.88 | SOL |  +22 |  176 | 25 L90C (+112) | kose | 9/97/71/97
 25.40 | SOL |  +23 |  168 | 24 L90C (-139) | kose | 32/98/96/97
 25.82 | SOL |  +35 |  170 | 24 L90C (+20) | kose | 10/98/97/99
 26.18 | SOL |  +24 |  174 | 24 L90C (+92) | kose | 14/98/95/98
 26.58 | SOL |  +17 |  128 | 24 L90C (+217) | kose | 25/98/97/97
 27.16 | SAG |   -1 |    8 | 23 X (+20) | kavsakta | 97/40/0/3
 27.32 | SOL |  +16 |   89 | 23 X (+133) | kavsakta | 33/99/96/99
 27.49 | SAG |  -11 |   76 | 23 X (+193) | kavsakta | 98/95/96/0
 27.91 | SAG |  -22 |  144 | 22 R90C (-93) | kose | 96/93/96/23
 28.14 | SOL |   +9 |   67 | 22 R90C (-19) | ters_kipirti | 0/98/98/100
 28.50 | SAG |  -45 |  197 | 22 R90C (+48) | kose | 100/98/30/32
 28.93 | SAG |  -21 |  140 | 22 R90C (+128) | kose | 100/96/92/31
 29.46 | SOL |  +46 |  174 | 21 L90C (-9) | kose | 24/83/100/99
 29.87 | SOL |  +26 |  152 | 21 L90C (+104) | kose | 26/99/96/98
 30.37 | SOL |  +41 |  221 | 20 L90C (-29) | kose | 10/98/98/97
 30.78 | SOL |  +27 |  171 | 20 L90C (+72) | kose | 2/97/99/99
 31.16 | SOL |  +19 |  137 | 20 L90C (+120) | kose | 14/100/96/98
 32.23 | SOL |  +63 |  324 | 19 L90S (-31) | kose | 23/1/1/100
 32.70 | SOL |  +16 |  149 | 19 L90S (+56) | kose | 5/98/96/96
 33.45 | SAG |  -70 |  327 | 18 R90S (-25) | kose | 100/10/10/2
 33.91 | SAG |  -15 |  168 | 18 R90S (+60) | kose | 99/98/99/29
 34.34 | SAG |   +2 | 1402 | 18 R90S (+60) | kose | 97/96/99/8

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 66 tetik, 14 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.53 | Sol | 15 | 99 | Yay | S viraj sonu |
| 2 | 1.92 | Sol | 9 | 96 | Yay | S viraj sonu |
| 3 | 2.51 | Sol | 25 | 97 | Yay | S viraj sonu |
| 4 | 2.72 | Sağ | 0 | 99 | Yay | S viraj sonu |
| 5 | 2.99 | Sağ | 29 | 97 | Yay | S viraj sonu |
| 6 | 3.73 | Sağ | 23 | 98 | Yay | S viraj 2 |
| 7 | 4.07 | Sağ | 8 | 37 | Keskin | S viraj 2 |
| 8 | 4.60 | Sağ | 21 | 99 | Yay | S viraj 2 |
| 9 | 4.85 | Sol | 1 | 98 | Yay | S viraj 1 |
| 10 | 5.23 | Sağ | 33 | 26 | Keskin | S viraj 1 |
| 11 | 5.64 | Sağ | 19 | 100 | Yay | S viraj 1 |
| 12 | 6.07 | Sağ | 33 | 98 | Yay | S viraj 1 |
| 13 | 7.07 | Sol | 16 | 98 | Yay | kesikli bölümün alt köşesi |
| 14 | 7.47 | Sol | 10 | 90 | Yay | kesikli bölümün alt köşesi |
| 15 | 7.85 | Sol | 21 | 96 | Yay | kesikli bölümün alt köşesi |
| 16 | 9.04 | Sol | 3 | 97 | Yay | sağ üst yuvarlak köşe |
| 17 | 9.43 | Sol | 27 | 98 | Yay | sağ üst yuvarlak köşe |
| 18 | 10.05 | Sol | 30 | 73 | Yay | çapraz sonu |
| 19 | 10.52 | Sol | 28 | 97 | Yay | çapraz sonu |
| 20 | 11.29 | Sağ | 0 | 93 | Yay | çapraz başlangıcı |
| 21 | 11.71 | Sağ | 15 | 98 | Yay | çapraz başlangıcı |
| 22 | 12.38 | Sağ | 0 | 9 | Keskin | iç basamak |
| 23 | 12.90 | Sağ | 7 | 97 | Yay | iç basamak |
| 24 | 13.52 | Sol | 8 | 0 | Keskin | üst kenar sonu köşesi |
| 25 | 13.90 | Sol | 24 | 96 | Yay | üst kenar sonu köşesi |
| 26 | 14.40 | Sol | 28 | 96 | Yay | üst kenar sonu köşesi |
| 27 | 15.00 | Sağ | 33 | 97 | Yay | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası |
| 28 | 15.21 | Sol | 0 | 97 | Yay | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası |
| 29 | 15.73 | Sol | 0 | 48 | Keskin | sol üst köşe (bitişten önce) |
| 30 | 16.82 | Sağ | 3 | 0 | Keskin | zikzak 3. köşe |
| 31 | 17.24 | Sağ | 26 | 99 | Yay | zikzak 3. köşe |
| 32 | 18.00 | Sol | 0 | 0 | Keskin | zikzak 2. köşe |
| 33 | 18.50 | Sol | 19 | 99 | Yay | zikzak 2. köşe |
| 34 | 19.12 | Sağ | 0 | 0 | Keskin | zikzak 1. köşe |
| 35 | 19.52 | Sağ | 0 | 98 | Yay | zikzak 1. köşe |
| 36 | 19.94 | Sağ | 14 | 96 | Yay | zikzak 1. köşe |
| 37 | 20.59 | Sol | 2 | 100 | Yay | zikzak girişi |
| 38 | 21.45 | Sol | 15 | 25 | Keskin | sol kenar köşesi |
| 39 | 21.86 | Sol | 32 | 98 | Yay | sol kenar köşesi |
| 40 | 22.46 | Sol | 1 | 1 | Keskin | yuvarlak kare kavşağı (2. geçiş) |
| 41 | 23.07 | Sol | 12 | 97 | Yay | yuvarlak kare 3. köşe |
| 42 | 23.50 | Sol | 0 | 98 | Yay | yuvarlak kare 3. köşe |
| 43 | 23.95 | Sol | 33 | 99 | Yay | yuvarlak kare 3. köşe |
| 44 | 24.49 | Sol | 5 | 60 | Yay | yuvarlak kare 2. köşe |
| 45 | 24.88 | Sol | 9 | 97 | Yay | yuvarlak kare 2. köşe |
| 46 | 25.40 | Sol | 32 | 98 | Yay | yuvarlak kare 1. köşe |
| 47 | 25.82 | Sol | 10 | 98 | Yay | yuvarlak kare 1. köşe |
| 48 | 26.18 | Sol | 14 | 98 | Yay | yuvarlak kare 1. köşe |
| 49 | 26.58 | Sol | 25 | 98 | Yay | yuvarlak kare 1. köşe |
| 50 | 27.16 | Sağ | 3 | 0 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 51 | 27.32 | Sol | 33 | 99 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 52 | 27.49 | Sağ | 0 | 96 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 53 | 27.91 | Sağ | 23 | 96 | Yay | yuvarlak kare girişi |
| 54 | 28.14 | Sol | 0 | 98 | Yay | yuvarlak kare girişi |
| 55 | 28.50 | Sağ | 32 | 30 | Keskin | yuvarlak kare girişi |
| 56 | 28.93 | Sağ | 31 | 92 | Yay | yuvarlak kare girişi |
| 57 | 29.46 | Sol | 24 | 83 | Yay | sol alt yuvarlak köşe 2 |
| 58 | 29.87 | Sol | 26 | 99 | Yay | sol alt yuvarlak köşe 2 |
| 59 | 30.37 | Sol | 10 | 98 | Yay | sol alt yuvarlak köşe |
| 60 | 30.78 | Sol | 2 | 97 | Yay | sol alt yuvarlak köşe |
| 61 | 31.16 | Sol | 14 | 100 | Yay | sol alt yuvarlak köşe |
| 62 | 32.23 | Sol | 23 | 1 | Keskin | alt basamak |
| 63 | 32.70 | Sol | 5 | 98 | Yay | alt basamak |
| 64 | 33.45 | Sağ | 2 | 10 | Keskin | kare çıkışı |
| 65 | 33.91 | Sağ | 29 | 99 | Yay | kare çıkışı |
| 66 | 34.34 | Sağ | 8 | 99 | Yay | kare çıkışı |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.50 | 1.50 | Sağ | 68 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.50 | 1.50 | Sol | 53 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.53 | 1.53 | Sol | 15 | altı | S viraj sonu | 1.53 sn dönüş başladı (okuma 15), 59° / 230 ms |
| 1.55 | 1.55 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.71 | 1.71 | Sol | 28 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.91 | 1.92 | Sol | 9 | altı | S viraj sonu | 1.92 sn dönüş başladı (okuma 9), 20° / 168 ms |
| 1.97 | 2.02 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.05 | 2.05 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.49 | 2.52 | Sol | 11 | altı | S viraj sonu | 2.51 sn dönüş başladı (okuma 25), 17° / 127 ms |
| 2.59 | 2.60 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.69 | 2.69 | Sağ | 38 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.75 | 2.76 | Sağ | 24 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 2.98 | 3.00 | Sağ | 9 | altı | S viraj sonu | 2.99 sn dönüş başladı (okuma 29), 18° / 142 ms |
| 3.09 | 3.09 | Sağ | 48 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.73 | 3.73 | Sağ | 23 | altı | S viraj 2 | 3.73 sn dönüş başladı (okuma 23), 24° / 112 ms |
| 4.06 | 4.07 | Sağ | 8 | altı | S viraj 2 | 4.07 sn dönüş başladı (okuma 8), 41° / 180 ms |
| 4.10 | 4.10 | Sağ | 29 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.20 | 4.20 | Sağ | 71 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.23 | 4.23 | Sağ | 33 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.56 | 4.60 | Sağ | 21 | altı | S viraj 2 | 4.60 sn dönüş başladı (okuma 21), 23° / 155 ms |
| 4.82 | 4.82 | Sol | 30 | altı | S viraj 1 | Yeni dönüş yok |
| 4.86 | 4.87 | Sol | 26 | altı | S viraj 1 | Yeni dönüş yok |
| 5.16 | 5.16 | Sağ | 73 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.23 | 5.23 | Sağ | 33 | altı | S viraj 1 | 5.23 sn dönüş başladı (okuma 33), 54° / 209 ms |
| 5.64 | 5.64 | Sağ | 19 | altı | S viraj 1 | 5.64 sn dönüş başladı (okuma 19), 20° / 151 ms |
| 5.70 | 5.73 | Sağ | 9 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.76 | 5.76 | Sağ | 38 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.04 | 6.13 | Sağ | 18 | altı | S viraj 1 | 6.07 sn dönüş başladı (okuma 33), 15° / 117 ms |
| 6.91 | 6.94 | Sol | 60 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 7.06 | 7.07 | Sol | 16 | altı | kesikli bölümün alt köşesi | 7.07 sn dönüş başladı (okuma 16), 42° / 232 ms |
| 7.10 | 7.10 | Sol | 37 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 7.24 | 7.24 | Sol | 35 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.46 | 7.47 | Sol | 10 | altı | kesikli bölümün alt köşesi | 7.47 sn dönüş başladı (okuma 10), 22° / 172 ms |
| 7.51 | 7.52 | Sol | 24 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.57 | 7.58 | Sol | 12 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.62 | 7.62 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 7.84 | 7.85 | Sol | 21 | altı | kesikli bölümün alt köşesi | 7.85 sn dönüş başladı (okuma 21), 22° / 143 ms |
| 9.04 | 9.04 | Sol | 56 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 9.06 | 9.07 | Sol | 9 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 9.22 | 9.22 | Sol | 15 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 9.24 | 9.24 | Sol | 34 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 9.43 | 9.43 | Sol | 27 | altı | sağ üst yuvarlak köşe | 9.43 sn dönüş başladı (okuma 27), 19° / 155 ms |
| 9.50 | 9.52 | Sol | 10 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 9.55 | 9.55 | Sol | 59 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 10.05 | 10.05 | Sol | 30 | altı | çapraz sonu | 10.05 sn dönüş başladı (okuma 30), 42° / 208 ms, keskin köşe |
| 10.09 | 10.09 | Sol | 72 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 10.21 | 10.21 | Sol | 52 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 10.24 | 10.24 | Sol | 69 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 10.50 | 10.59 | Sol | 16 | altı | çapraz sonu | 10.52 sn dönüş başladı (okuma 28), 15° / 113 ms, keskin köşe |
| 11.28 | 11.28 | Sağ | 40 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 11.46 | 11.46 | Sağ | 48 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 11.70 | 11.71 | Sağ | 15 | altı | çapraz başlangıcı | 11.71 sn dönüş başladı (okuma 15), 16° / 131 ms, keskin köşe |
| 12.37 | 12.37 | Sağ | 59 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 12.64 | 12.65 | Sağ | 8 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 12.70 | 12.71 | Sağ | 17 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 12.90 | 12.90 | Sağ | 74 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 12.94 | 12.94 | Sağ | 38 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 12.99 | 12.99 | Sağ | 57 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 13.03 | 13.03 | Sağ | 9 | altı | iç basamak sonrası | Yeni dönüş yok |
| 13.52 | 13.52 | Sol | 8 | altı | üst kenar sonu köşesi | 13.52 sn dönüş başladı (okuma 8), 68° / 204 ms, keskin köşe |
| 13.54 | 13.54 | Sol | 30 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 13.67 | 13.67 | Sol | 28 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 13.69 | 13.69 | Sol | 15 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 13.90 | 13.90 | Sol | 24 | altı | üst kenar sonu köşesi | 13.90 sn dönüş başladı (okuma 24), 20° / 151 ms, keskin köşe |
| 13.96 | 13.98 | Sol | 13 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 14.02 | 14.02 | Sol | 25 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 14.35 | 14.35 | Sol | 72 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 14.40 | 14.40 | Sol | 28 | altı | üst kenar sonu köşesi | 14.40 sn dönüş başladı (okuma 28), 16° / 134 ms, keskin köşe |
| 14.51 | 14.51 | Sol | 73 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 14.62 | 14.65 | Sağ | 42 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 14.97 | 15.01 | Sağ | 18 | altı | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | 15.00 sn dönüş başladı (okuma 33), 16° / 128 ms |
| 15.08 | 15.08 | Sağ | 31 | altı | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 15.19 | 15.19 | Sol | 31 | altı | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 15.22 | 15.22 | Sol | 29 | altı | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 15.72 | 15.72 | Sol | 51 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 15.99 | 16.00 | Sol | 10 | altı | zikzak çıkışı | Yeni dönüş yok |
| 16.07 | 16.12 | Sol | 8 | altı | zikzak çıkışı | Yeni dönüş yok |
| 16.20 | 16.20 | Sol | 62 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 16.82 | 16.82 | Sağ | 73 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 17.02 | 17.02 | Sağ | 49 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 17.24 | 17.24 | Sağ | 26 | altı | zikzak 3. köşe | 17.24 sn dönüş başladı (okuma 26), 19° / 162 ms, keskin köşe |
| 17.29 | 17.30 | Sağ | 33 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 17.32 | 17.33 | Sağ | 18 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 17.37 | 17.37 | Sağ | 40 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 18.01 | 18.01 | Sol | 16 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 18.28 | 18.28 | Sol | 34 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 18.31 | 18.32 | Sol | 15 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 18.50 | 18.50 | Sol | 19 | altı | zikzak 2. köşe | 18.50 sn dönüş başladı (okuma 19), 16° / 164 ms, keskin köşe |
| 18.54 | 18.54 | Sol | 36 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 18.60 | 18.60 | Sol | 20 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 19.15 | 19.15 | Sağ | 26 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 19.32 | 19.32 | Sağ | 22 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 19.35 | 19.35 | Sağ | 64 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 19.51 | 19.51 | Sağ | 57 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 19.55 | 19.56 | Sağ | 13 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 19.64 | 19.64 | Sağ | 16 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 19.93 | 19.94 | Sağ | 14 | altı | zikzak 1. köşe | 19.94 sn dönüş başladı (okuma 14), 18° / 130 ms, keskin köşe |
| 20.59 | 20.59 | Sol | 47 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 20.62 | 20.62 | Sol | 11 | altı | zikzak girişi | Yeni dönüş yok |
| 20.77 | 20.77 | Sol | 58 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 21.45 | 21.45 | Sol | 15 | altı | sol kenar köşesi | 21.45 sn dönüş başladı (okuma 15), 64° / 212 ms, keskin köşe |
| 21.46 | 21.46 | Sol | 12 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 21.60 | 21.60 | Sol | 56 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.85 | 21.86 | Sol | 32 | altı | sol kenar köşesi | 21.86 sn dönüş başladı (okuma 32), 19° / 143 ms, keskin köşe |
| 21.92 | 21.93 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.96 | 21.96 | Sol | 36 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.45 | 22.45 | Sol | 50 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.49 | 22.49 | Sağ | 67 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.07 | 23.07 | Sol | 12 | altı | yuvarlak kare 3. köşe | 23.07 sn dönüş başladı (okuma 12), 56° / 295 ms |
| 23.11 | 23.11 | Sol | 55 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 23.30 | 23.30 | Sol | 40 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 23.33 | 23.33 | Sol | 21 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 23.50 | 23.50 | Sol | 58 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 23.52 | 23.52 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 23.63 | 23.63 | Sol | 55 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 23.67 | 23.67 | Sol | 51 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 23.93 | 23.97 | Sol | 10 | altı | yuvarlak kare 3. köşe | 23.95 sn dönüş başladı (okuma 33), 20° / 139 ms |
| 24.04 | 24.04 | Sol | 40 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 24.51 | 24.51 | Sol | 25 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 24.65 | 24.65 | Sol | 71 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 24.68 | 24.68 | Sol | 45 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 24.87 | 24.88 | Sol | 9 | altı | yuvarlak kare 2. köşe | 24.88 sn dönüş başladı (okuma 9), 22° / 176 ms |
| 24.92 | 24.93 | Sol | 16 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 24.97 | 24.97 | Sol | 66 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 25.00 | 25.00 | Sol | 8 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 25.39 | 25.40 | Sol | 32 | altı | yuvarlak kare 1. köşe | 25.40 sn dönüş başladı (okuma 32), 23° / 168 ms |
| 25.46 | 25.48 | Sol | 20 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 25.53 | 25.53 | Sol | 26 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 25.81 | 25.82 | Sol | 10 | altı | yuvarlak kare 1. köşe | 25.82 sn dönüş başladı (okuma 10), 35° / 170 ms |
| 25.88 | 25.92 | Sol | 11 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 25.97 | 25.97 | Sol | 44 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 26.18 | 26.18 | Sol | 14 | altı | yuvarlak kare 1. köşe | 26.18 sn dönüş başladı (okuma 14), 24° / 174 ms |
| 26.23 | 26.27 | Sol | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.32 | 26.32 | Sol | 29 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.58 | 26.59 | Sol | 8 | altı | yuvarlak kare 1. köşe | 26.58 sn dönüş başladı (okuma 25), 17° / 128 ms |
| 26.67 | 26.67 | Sol | 24 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 27.15 | 27.15 | Sağ | 68 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 27.16 | 27.16 | Sol | 13 | altı | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 27.30 | 27.35 | Sol | 33 | altı | yuvarlak kare kavşağı (1. geçiş) | 27.32 sn dönüş başladı (okuma 33), 16° / 89 ms |
| 27.51 | 27.52 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare girişi arası | Yeni dönüş yok |
| 27.88 | 27.93 | Sağ | 8 | altı | yuvarlak kare girişi | 27.91 sn dönüş başladı (okuma 23), 22° / 144 ms |
| 28.12 | 28.12 | Sol | 17 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 28.16 | 28.16 | Sol | 16 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 28.50 | 28.50 | Sağ | 32 | altı | yuvarlak kare girişi | 28.50 sn dönüş başladı (okuma 32), 45° / 197 ms |
| 28.53 | 28.53 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 28.65 | 28.65 | Sağ | 69 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 28.68 | 28.68 | Sağ | 48 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 28.92 | 28.93 | Sağ | 31 | altı | yuvarlak kare girişi | 28.93 sn dönüş başladı (okuma 31), 21° / 140 ms |
| 29.04 | 29.04 | Sağ | 60 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 29.46 | 29.46 | Sol | 24 | altı | sol alt yuvarlak köşe 2 | 29.46 sn dönüş başladı (okuma 24), 46° / 174 ms |
| 29.49 | 29.49 | Sol | 64 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 29.62 | 29.62 | Sol | 27 | altı | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 29.86 | 29.87 | Sol | 26 | altı | sol alt yuvarlak köşe 2 | 29.87 sn dönüş başladı (okuma 26), 26° / 152 ms |
| 29.98 | 29.98 | Sol | 23 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 30.33 | 30.37 | Sol | 10 | altı | sol alt yuvarlak köşe | 30.37 sn dönüş başladı (okuma 10), 41° / 221 ms |
| 30.41 | 30.41 | Sol | 19 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 30.53 | 30.53 | Sol | 25 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 30.56 | 30.56 | Sol | 62 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 30.78 | 30.78 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 30.82 | 30.83 | Sol | 23 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 30.89 | 30.89 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 30.93 | 30.93 | Sol | 27 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 31.15 | 31.16 | Sol | 14 | altı | sol alt yuvarlak köşe | 31.16 sn dönüş başladı (okuma 14), 19° / 137 ms |
| 31.26 | 31.26 | Sol | 17 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 32.23 | 32.23 | Sol | 23 | altı | alt basamak | 32.23 sn dönüş başladı (okuma 23), 63° / 324 ms, keskin köşe |
| 32.25 | 32.25 | Sol | 19 | altı | alt basamak | Yeni dönüş yok |
| 32.48 | 32.48 | Sol | 24 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 32.52 | 32.52 | Sol | 53 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 32.70 | 32.70 | Sol | 53 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 32.75 | 32.78 | Sol | 18 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 32.82 | 32.82 | Sol | 59 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 33.45 | 33.45 | Sağ | 42 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 33.47 | 33.47 | Sağ | 64 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 33.71 | 33.71 | Sağ | 45 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 33.74 | 33.74 | Sağ | 21 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 33.91 | 33.91 | Sağ | 29 | altı | kare çıkışı | 33.91 sn dönüş başladı (okuma 29), 15° / 168 ms, keskin köşe |
| 33.95 | 33.97 | Sağ | 31 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 34.01 | 34.02 | Sağ | 8 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 34.04 | 34.04 | Sağ | 55 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 34.33 | 34.34 | Sağ | 8 | altı | kare çıkışı | 34.34 sn dönüş başladı (okuma 8), 2° / 1402 ms, keskin köşe |
| 34.37 | 34.37 | Sağ | 29 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 34.50 | 34.52 | Sağ | 15 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 35.74 | 35.74 | Sağ | 8 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.5, 9 R90C 3.8, 8 R90C 5.1, 7 L90C 7.1, 6 GAP 8.2, 5 L90C 9.0, 4 L60S 10.1, 3 R60S 11.2, 2 R90S 12.5, 1 L90S 13.6, 34 L90S 15.8, 33 L45S 16.2, 32 R90S 16.9, 31 L90S 18.0, 30 R90S 19.2, 29 L45S 20.7, 28 L90S 21.4, 27 X 22.7, 26 L90C 23.1, 25 L90C 24.5, 24 L90C 25.8, 23 X 27.1, 22 R90C 28.2, 21 L90C 29.5, 20 L90C 30.5, 19 L90S 32.3, 18 R90S 33.5

Gorseller:
- docs/analiz/pyb3_v31_kosu1/2026-11-26-pyb3-v31-kosu1_kart.png
- docs/analiz/pyb3_v31_kosu1/2026-11-26-pyb3-v31-kosu1_donusler.png
- docs/analiz/pyb3_v31_kosu1/2026-11-26-pyb3-v31-kosu1_genel.png
- docs/analiz/pyb3_v31_kosu1/2026-11-26-pyb3-v31-kosu1_yon.png
- docs/analiz/pyb3_v31_kosu1/2026-11-26-pyb3-v31-kosu1_olay1.png
