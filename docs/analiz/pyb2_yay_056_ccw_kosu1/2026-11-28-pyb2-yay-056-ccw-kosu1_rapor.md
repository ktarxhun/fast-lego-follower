# Kosu analizi: 2026-11-28-pyb2-yay-056-ccw-kosu1

Kaynak: YOGUN bellek kaydi (757 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-48. Beyaz 98, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 2.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 1944 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 5 (kose 4, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 3.8 sn. Ani teker komut degisimi 8 (1.0/sn).

## Kritik olaylar

### 1. ROTADAN_KOPMA  (5.75 - 8.39 sn)
Yer: rota 2072 mm: onceki eleman 8 R90C (68 mm geride), sonraki 7 L90C (360 mm ileride)
- KOK SEBEP ADAYI: 5.35 sn'de eleman 8 R90C'de robot 88 yerine 263 derece dondu (fazla donme)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -77 derece farkli
- olaydan once cizgi: -126 ms robotun SOLUNDA 16 mm, -116 ms robotun SOLUNDA 16 mm, -84 ms robotun SOLUNDA 48 mm, -74 ms robotun SOLUNDA 48 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -105 ms SAG      D/C/E/F  99  99  99  99  komut  720/ 280  yon   -108 rota    -89 hata  -19  rota  2044 mm
     -95 ms SAG      D/C/E/F  99  99  99  99  komut  720/ 280  yon   -110 rota    -89 hata  -21  rota  2048 mm
     -84 ms SAG      D/C/E/F   2  99  99  98  komut  720/ 280  yon   -112 rota    -89 hata  -23  rota  2051 mm
     -74 ms SAG      D/C/E/F   1  99  99  98  komut  720/ 280  yon   -114 rota    -89 hata  -25  rota  2055 mm
     -64 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -116 rota    -89 hata  -27  rota  2058 mm
     -54 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -118 rota    -89 hata  -29  rota  2062 mm
     -44 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -120 rota    -89 hata  -31  rota  2066 mm
     -32 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -122 rota    -89 hata  -33  rota  2072 mm
     -21 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -124 rota    -91 hata  -33  rota  2072 mm
     -10 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -126 rota    -93 hata  -33  rota  2072 mm
      +0 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -128  (ROTADAN KOPUK)
     +11 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -130  (ROTADAN KOPUK)
     +22 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -132  (ROTADAN KOPUK)
     +32 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -134  (ROTADAN KOPUK)
     +42 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -136  (ROTADAN KOPUK)
     +53 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -138  (ROTADAN KOPUK)
     +64 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -140  (ROTADAN KOPUK)
     +74 ms SAG      D/C/E/F  98  99  98  98  komut  720/ 280  yon   -142  (ROTADAN KOPUK)
     +84 ms SAG      D/C/E/F  98  99  98  98  komut  720/ 280  yon   -145  (ROTADAN KOPUK)
     +95 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -147  (ROTADAN KOPUK)
    +105 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -149  (ROTADAN KOPUK)
    +115 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -151  (ROTADAN KOPUK)
    +127 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -153  (ROTADAN KOPUK)
    +137 ms SAG      D/C/E/F  99  99  98  97  komut  720/ 280  yon   -155  (ROTADAN KOPUK)
    +147 ms SAG      D/C/E/F  99  99  98  97  komut  720/ 280  yon   -157  (ROTADAN KOPUK)
    +157 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -159  (ROTADAN KOPUK)
    +168 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -161  (ROTADAN KOPUK)
    +178 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -163  (ROTADAN KOPUK)
    +189 ms SAG      D/C/E/F  99  99  98  98  komut  720/ 280  yon   -165  (ROTADAN KOPUK)
    +200 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -168  (ROTADAN KOPUK)
    +211 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -170  (ROTADAN KOPUK)
    +221 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -172  (ROTADAN KOPUK)
    +231 ms SAG      D/C/E/F  99  98  99  98  komut  720/ 280  yon   -174  (ROTADAN KOPUK)
    +241 ms SAG      D/C/E/F  98  98  99  98  komut  720/ 280  yon   -176  (ROTADAN KOPUK)
    +251 ms SAG      D/C/E/F  98  99  99  98  komut  720/ 280  yon   -178  (ROTADAN KOPUK)
    +262 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -180  (ROTADAN KOPUK)
    +273 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -182  (ROTADAN KOPUK)
    +283 ms SAG      D/C/E/F  98  99  99  98  komut  720/ 280  yon   -184  (ROTADAN KOPUK)
    +294 ms SAG      D/C/E/F  98  99  98  98  komut  720/ 280  yon   -186  (ROTADAN KOPUK)
    +304 ms SAG      D/C/E/F  98  99  98  98  komut  720/ 280  yon   -188  (ROTADAN KOPUK)
    +314 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -190  (ROTADAN KOPUK)
    +324 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -192  (ROTADAN KOPUK)
    +334 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -194  (ROTADAN KOPUK)
    +345 ms SAG      D/C/E/F  99  99  98  97  komut  720/ 280  yon   -196  (ROTADAN KOPUK)
    +355 ms SAG      D/C/E/F  99  99  98  97  komut  720/ 280  yon   -198  (ROTADAN KOPUK)
    +365 ms SAG      D/C/E/F  99  99  99  97  komut  720/ 280  yon   -200  (ROTADAN KOPUK)
    +375 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -202  (ROTADAN KOPUK)
    +385 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -204  (ROTADAN KOPUK)
    +397 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -206  (ROTADAN KOPUK)
    +419 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -208  (ROTADAN KOPUK)
    +429 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -212  (ROTADAN KOPUK)
    +439 ms SAG      D/C/E/F  99  99  99  98  komut  720/ 280  yon   -214  (ROTADAN KOPUK)
    +450 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -216  (ROTADAN KOPUK)
    +461 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -219  (ROTADAN KOPUK)
    +471 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -221  (ROTADAN KOPUK)
    +481 ms SAG      D/C/E/F  98  98  99  98  komut  720/ 280  yon   -222  (ROTADAN KOPUK)
    +492 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -225  (ROTADAN KOPUK)
    +503 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -227  (ROTADAN KOPUK)
    +514 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -229  (ROTADAN KOPUK)
    +524 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -231  (ROTADAN KOPUK)
    +534 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -233  (ROTADAN KOPUK)
    +544 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -235  (ROTADAN KOPUK)
    +554 ms SAG      D/C/E/F  98  98  97  97  komut  720/ 280  yon   -237  (ROTADAN KOPUK)
    +565 ms SAG      D/C/E/F  98  98  97  97  komut  720/ 280  yon   -239  (ROTADAN KOPUK)
    +576 ms SAG      D/C/E/F  98  98  97  97  komut  720/ 280  yon   -241  (ROTADAN KOPUK)
    +586 ms SAG      D/C/E/F  98  98  97  98  komut  720/ 280  yon   -243  (ROTADAN KOPUK)
    +597 ms SAG      D/C/E/F  98  98  97  97  komut  720/ 280  yon   -245  (ROTADAN KOPUK)
    +607 ms SAG      D/C/E/F  98  98  97  97  komut  720/ 280  yon   -247  (ROTADAN KOPUK)
    +617 ms SAG      D/C/E/F  98  98  97  97  komut  720/ 280  yon   -249  (ROTADAN KOPUK)
    +627 ms SAG      D/C/E/F  98  98  97  97  komut  720/ 280  yon   -251  (ROTADAN KOPUK)
    +637 ms SAG      D/C/E/F  98  98  98  97  komut  720/ 280  yon   -253  (ROTADAN KOPUK)
    +648 ms SAG      D/C/E/F  98  97  98  97  komut  720/ 280  yon   -255  (ROTADAN KOPUK)
    +658 ms SAG      D/C/E/F  97  97  97  97  komut  720/ 280  yon   -257  (ROTADAN KOPUK)
    +668 ms SAG      D/C/E/F  97  97  97  97  komut  720/ 280  yon   -259  (ROTADAN KOPUK)
    +678 ms SAG      D/C/E/F  97  97  97  98  komut  720/ 280  yon   -261  (ROTADAN KOPUK)
    +689 ms SAG      D/C/E/F  97  97  98  98  komut  720/ 280  yon   -263  (ROTADAN KOPUK)
    +699 ms SAG      D/C/E/F  97  97  98  98  komut  720/ 280  yon   -265  (ROTADAN KOPUK)
    +709 ms SAG      D/C/E/F  97  97  98  98  komut  720/ 280  yon   -267  (ROTADAN KOPUK)
    +719 ms SAG      D/C/E/F  97  97  97  98  komut  720/ 280  yon   -269  (ROTADAN KOPUK)
    +729 ms SAG      D/C/E/F  97  97  98  98  komut  720/ 280  yon   -271  (ROTADAN KOPUK)
    +739 ms SAG      D/C/E/F  97  97  98  98  komut  720/ 280  yon   -273  (ROTADAN KOPUK)
    +749 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -275  (ROTADAN KOPUK)
    +759 ms SAG      D/C/E/F  97  97  97  98  komut  720/ 280  yon   -277  (ROTADAN KOPUK)
    +770 ms SAG      D/C/E/F  97  97  97  98  komut  720/ 280  yon   -279  (ROTADAN KOPUK)
    +780 ms SAG      D/C/E/F  98  97  97  98  komut  720/ 280  yon   -281  (ROTADAN KOPUK)
    +792 ms SAG      D/C/E/F  98  98  97  98  komut  720/ 280  yon   -283  (ROTADAN KOPUK)
    +802 ms SAG      D/C/E/F  98  98  97  98  komut  720/ 280  yon   -285  (ROTADAN KOPUK)
    +812 ms SAG      D/C/E/F  98  98  97  98  komut  720/ 280  yon   -287  (ROTADAN KOPUK)
    +822 ms SAG      D/C/E/F  98  98  97  98  komut  720/ 280  yon   -289  (ROTADAN KOPUK)
    +832 ms SAG      D/C/E/F  98  98  97  98  komut  720/ 280  yon   -291  (ROTADAN KOPUK)
    +842 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -292  (ROTADAN KOPUK)
    +852 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -294  (ROTADAN KOPUK)
    +864 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -297  (ROTADAN KOPUK)
    +874 ms SAG      D/C/E/F  97  97  97  98  komut  720/ 280  yon   -299  (ROTADAN KOPUK)
    +885 ms SAG      D/C/E/F  98  97  98  98  komut  720/ 280  yon   -301  (ROTADAN KOPUK)
    +896 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -303  (ROTADAN KOPUK)
    +906 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -305  (ROTADAN KOPUK)
    +916 ms SAG      D/C/E/F  98  97  98  98  komut  720/ 280  yon   -307  (ROTADAN KOPUK)
    +926 ms SAG      D/C/E/F  98  97  98  98  komut  720/ 280  yon   -309  (ROTADAN KOPUK)
    +938 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -311  (ROTADAN KOPUK)
    +948 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -313  (ROTADAN KOPUK)
    +960 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -316  (ROTADAN KOPUK)
    +971 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -318  (ROTADAN KOPUK)
    +981 ms SAG      D/C/E/F  97  98  97  98  komut  720/ 280  yon   -320  (ROTADAN KOPUK)
    +992 ms SAG      D/C/E/F  98  98  97  98  komut  720/ 280  yon   -322  (ROTADAN KOPUK)
   +1002 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -324  (ROTADAN KOPUK)
   +1012 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -325  (ROTADAN KOPUK)
   +1022 ms SAG      D/C/E/F  98  98  97  98  komut  720/ 280  yon   -327  (ROTADAN KOPUK)
   +1032 ms SAG      D/C/E/F  98  98  98  32  komut  720/ 280  yon   -329  (ROTADAN KOPUK)
   +1042 ms SAG      D/C/E/F  98  98  98   1  komut  720/ 280  yon   -331  (ROTADAN KOPUK)
   +1052 ms SAG      D/C/E/F  98  98  98  26  komut  720/ 280  yon   -333  (ROTADAN KOPUK)
   +1057 ms SAG      D/C/E/F  98  98  23  26  komut  720/ 280  yon   -334  (ROTADAN KOPUK)
   +1067 ms SAG_BIT  D/C/E/F  98  98   1  99  komut    0/ 640  yon   -336  (ROTADAN KOPUK)
   +1077 ms T        D/C/E/F  98  98   2  98  komut    0/ 640  yon   -338  (ROTADAN KOPUK)
   +1088 ms T        D/C/E/F  98  22  81  98  komut    0/ 640  yon   -340  (ROTADAN KOPUK)
   +1098 ms T        D/C/E/F  22   1  98  98  komut    0/ 640  yon   -342  (ROTADAN KOPUK)
   +1110 ms T        D/C/E/F   0  99  98  98  komut   92/ 892  yon   -344  (ROTADAN KOPUK)
   +1123 ms T        D/C/E/F   8  98  98  98  komut  122/ 922  yon   -346  (ROTADAN KOPUK)
   +1135 ms T        D/C/E/F  98  98  98  98  komut  436/ 669  yon   -347  (ROTADAN KOPUK)
   +1146 ms T        D/C/E/F  98  98  98  99  komut  512/ 607  yon   -348  (ROTADAN KOPUK)
   +1156 ms T        D/C/E/F  98  98  98  99  komut  599/ 520  yon   -348  (ROTADAN KOPUK)
   +1168 ms T        D/C/E/F  98  98  98  99  komut  666/ 453  yon   -347  (ROTADAN KOPUK)
   +1181 ms T        D/C/E/F  98  98  98  99  komut  726/ 393  yon   -346  (ROTADAN KOPUK)
   +1193 ms T        D/C/E/F  98  98  98  99  komut  749/ 370  yon   -345  (ROTADAN KOPUK)
   +1203 ms T        D/C/E/F  98  98  98  99  komut  748/ 371  yon   -344  (ROTADAN KOPUK)
   +1215 ms T        D/C/E/F  98  98  98  99  komut  749/ 370  yon   -342  (ROTADAN KOPUK)
   +1227 ms T        D/C/E/F  98  98  98  99  komut  733/ 386  yon   -341  (ROTADAN KOPUK)
   +1239 ms T        D/C/E/F  98  98  98  98  komut  713/ 406  yon   -340  (ROTADAN KOPUK)
   +1250 ms T        D/C/E/F  98  98  98  98  komut  675/ 444  yon   -339  (ROTADAN KOPUK)
   +1263 ms T        D/C/E/F  98  98  97  98  komut  630/ 489  yon   -338  (ROTADAN KOPUK)
   +1275 ms T        D/C/E/F  98  98  97  98  komut  577/ 542  yon   -338  (ROTADAN KOPUK)
   +1288 ms T        D/C/E/F  97  98  97  98  komut  538/ 581  yon   -338  (ROTADAN KOPUK)
   +1300 ms T        D/C/E/F  97  98  97  98  komut  503/ 616  yon   -338  (ROTADAN KOPUK)
   +1311 ms T        D/C/E/F  97  98  97  98  komut  490/ 629  yon   -338  (ROTADAN KOPUK)
   +1335 ms T        D/C/E/F  97  98  97  98  komut  473/ 646  yon   -339  (ROTADAN KOPUK)
   +1345 ms T        D/C/E/F  97  98  98  98  komut  468/ 651  yon   -340  (ROTADAN KOPUK)
   +1356 ms T        D/C/E/F  98  98  98  98  komut  461/ 658  yon   -341  (ROTADAN KOPUK)
   +1368 ms T        D/C/E/F  98  98  98  98  komut  472/ 647  yon   -341  (ROTADAN KOPUK)
   +1380 ms T        D/C/E/F  97  98  98  98  komut  473/ 646  yon   -342  (ROTADAN KOPUK)
   +1393 ms T        D/C/E/F  97  98  98  98  komut  497/ 622  yon   -343  (ROTADAN KOPUK)
   +1404 ms T        D/C/E/F  97  98  98  98  komut  519/ 600  yon   -343  (ROTADAN KOPUK)
   +1414 ms T        D/C/E/F  97  98  98  98  komut  549/ 570  yon   -343  (ROTADAN KOPUK)
   +1427 ms T        D/C/E/F  98  98  98  98  komut  575/ 544  yon   -343  (ROTADAN KOPUK)
   +1438 ms T        D/C/E/F  98  98  98  98  komut  596/ 523  yon   -343  (ROTADAN KOPUK)
   +1450 ms T        D/C/E/F  98  98  98  98  komut  617/ 502  yon   -343  (ROTADAN KOPUK)
   +1462 ms T        D/C/E/F  98  98  98  98  komut  622/ 497  yon   -342  (ROTADAN KOPUK)
   +1475 ms T        D/C/E/F  98  98  98  98  komut  633/ 486  yon   -342  (ROTADAN KOPUK)
   +1487 ms T        D/C/E/F  98  98  98  98  komut  629/ 490  yon   -341  (ROTADAN KOPUK)
   +1499 ms T        D/C/E/F  98  98  98  98  komut  626/ 493  yon   -341  (ROTADAN KOPUK)
   +1512 ms T        D/C/E/F  97  98  97  98  komut  610/ 509  yon   -340  (ROTADAN KOPUK)
   +1523 ms T        D/C/E/F  97  98  97  98  komut  605/ 514  yon   -340  (ROTADAN KOPUK)
   +1534 ms T        D/C/E/F  97  98  98  98  komut  582/ 537  yon   -340  (ROTADAN KOPUK)
   +1546 ms T        D/C/E/F  97  98  98  98  komut  562/ 557  yon   -340  (ROTADAN KOPUK)
   +1557 ms T        D/C/E/F  97  98  98  98  komut  547/ 572  yon   -340  (ROTADAN KOPUK)
   +1570 ms T        D/C/E/F  97  98  98  98  komut  533/ 586  yon   -340  (ROTADAN KOPUK)
   +1581 ms T        D/C/E/F  97  98  98  98  komut  516/ 603  yon   -340  (ROTADAN KOPUK)
   +1594 ms T        D/C/E/F  97  98  98  98  komut  512/ 607  yon   -340  (ROTADAN KOPUK)
   +1606 ms T        D/C/E/F  97  98  98  98  komut  503/ 616  yon   -341  (ROTADAN KOPUK)
   +1617 ms T        D/C/E/F  98  98  98  98  komut  504/ 615  yon   -341  (ROTADAN KOPUK)
   +1631 ms T        D/C/E/F  98  99  98  99  komut  509/ 610  yon   -341  (ROTADAN KOPUK)
   +1642 ms T        D/C/E/F  98  99  99  99  komut  514/ 605  yon   -342  (ROTADAN KOPUK)
   +1653 ms T        D/C/E/F  98  99  99  99  komut  526/ 593  yon   -342  (ROTADAN KOPUK)
   +1666 ms T        D/C/E/F  98  99  98  99  komut  545/ 574  yon   -342  (ROTADAN KOPUK)
   +1678 ms T        D/C/E/F  98  98  98  98  komut  549/ 570  yon   -342  (ROTADAN KOPUK)
   +1690 ms T        D/C/E/F  98  99  98  99  komut  559/ 560  yon   -342  (ROTADAN KOPUK)
   +1701 ms T        D/C/E/F  98  99  98  99  komut  578/ 541  yon   -342  (ROTADAN KOPUK)
   +1712 ms T        D/C/E/F  98  99  98  99  komut  580/ 539  yon   -342  (ROTADAN KOPUK)
   +1724 ms T        D/C/E/F  98  98  98  99  komut  586/ 533  yon   -342  (ROTADAN KOPUK)
   +1736 ms T        D/C/E/F  98  98  98  98  komut  596/ 523  yon   -342  (ROTADAN KOPUK)
   +1748 ms T        D/C/E/F  98  98  98  98  komut  585/ 534  yon   -342  (ROTADAN KOPUK)
   +1760 ms T        D/C/E/F  98  98  98  98  komut  579/ 540  yon   -342  (ROTADAN KOPUK)
   +1773 ms T        D/C/E/F  98  99  98  98  komut  577/ 542  yon   -341  (ROTADAN KOPUK)
   +1786 ms T        D/C/E/F  98  98  98  98  komut  565/ 554  yon   -341  (ROTADAN KOPUK)
   +1797 ms T        D/C/E/F  98  98  98  98  komut  548/ 571  yon   -341  (ROTADAN KOPUK)
   +1809 ms T        D/C/E/F  98  98  98  98  komut  532/ 587  yon   -341  (ROTADAN KOPUK)
   +1821 ms T        D/C/E/F  97  98  98  98  komut  523/ 596  yon   -342  (ROTADAN KOPUK)
   +1833 ms T        D/C/E/F  98  99  98  98  komut  565/ 554  yon   -342  (ROTADAN KOPUK)
   +1845 ms T        D/C/E/F  98  99  98  98  komut  539/ 580  yon   -342  (ROTADAN KOPUK)
   +1857 ms T        D/C/E/F  98  99  99  98  komut  599/ 520  yon   -342  (ROTADAN KOPUK)
   +1868 ms T        D/C/E/F  98  99  99  49  komut  775/ 344  yon   -342  (ROTADAN KOPUK)
   +1880 ms SAG_BAS  D/C/E/F  98  99  99   1  komut  720/ 280  yon   -341  (ROTADAN KOPUK)
   +1891 ms SAG      D/C/E/F  98  99  99   0  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +1901 ms SAG      D/C/E/F  98  99  19  11  komut  720/ 280  yon   -339  (ROTADAN KOPUK)
   +1911 ms SAG      D/C/E/F  98  99   0  97  komut  720/ 280  yon   -338  (ROTADAN KOPUK)
   +1921 ms SAG      D/C/E/F  98  99   0  99  komut  720/ 280  yon   -338  (ROTADAN KOPUK)
   +1931 ms SAG      D/C/E/F  98  55   5  99  komut  720/ 280  yon   -336  (ROTADAN KOPUK)
   +1941 ms SAG      D/C/E/F  98   2  74  98  komut  720/ 280  yon   -336  (ROTADAN KOPUK)
   +1951 ms SAG      D/C/E/F  98   1  99  98  komut  720/ 280  yon   -335  (ROTADAN KOPUK)
   +1961 ms SAG      D/C/E/F  44   1  98  98  komut  720/ 280  yon   -334  (ROTADAN KOPUK)
   +1972 ms SAG      D/C/E/F   1  14  98  98  komut  720/ 280  yon   -334  (ROTADAN KOPUK)
   +1982 ms SAG      D/C/E/F   0  84  98  98  komut  720/ 280  yon   -334  (ROTADAN KOPUK)
   +1992 ms SAG      D/C/E/F   0  98  98  98  komut  720/ 280  yon   -334  (ROTADAN KOPUK)
   +2002 ms SAG      D/C/E/F  15  98  98  98  komut  720/ 280  yon   -334  (ROTADAN KOPUK)
   +2013 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -335  (ROTADAN KOPUK)
   +2023 ms SAG      D/C/E/F  98  98  98  98  komut  720/ 280  yon   -336  (ROTADAN KOPUK)
   +2033 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -337  (ROTADAN KOPUK)
   +2043 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -338  (ROTADAN KOPUK)
   +2054 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -338  (ROTADAN KOPUK)
   +2064 ms SAG      D/C/E/F  98  99  98  98  komut  720/ 280  yon   -339  (ROTADAN KOPUK)
   +2076 ms SAG      D/C/E/F  98  99  98  98  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +2086 ms SAG      D/C/E/F  98  99  98  98  komut  720/ 280  yon   -341  (ROTADAN KOPUK)
   +2096 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2106 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -343  (ROTADAN KOPUK)
   +2116 ms SAG      D/C/E/F  97  99  98  98  komut  720/ 280  yon   -343  (ROTADAN KOPUK)
   +2126 ms SAG      D/C/E/F  97  99  99  99  komut  720/ 280  yon   -344  (ROTADAN KOPUK)
   +2137 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -344  (ROTADAN KOPUK)
   +2148 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -344  (ROTADAN KOPUK)
   +2158 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -343  (ROTADAN KOPUK)
   +2169 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -343  (ROTADAN KOPUK)
   +2179 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2189 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2199 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -341  (ROTADAN KOPUK)
   +2218 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -341  (ROTADAN KOPUK)
   +2230 ms SAG      D/C/E/F  97  98  98  98  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +2240 ms SAG      D/C/E/F  98  99  99  99  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +2250 ms SAG      D/C/E/F  97  35  34  94  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +2260 ms SAG      D/C/E/F  62  32  27  52  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +2271 ms SAG      D/C/E/F  67  40  28  34  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +2281 ms SAG      D/C/E/F  60  35  30  36  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +2292 ms SAG      D/C/E/F  53  37  31  37  komut  720/ 280  yon   -339  (ROTADAN KOPUK)
   +2303 ms SAG      D/C/E/F  52  43  35  47  komut  720/ 280  yon   -339  (ROTADAN KOPUK)
   +2314 ms SAG      D/C/E/F  53  48  45  74  komut  720/ 280  yon   -339  (ROTADAN KOPUK)
   +2324 ms SAG      D/C/E/F  47  66  82 100  komut  720/ 280  yon   -338  (ROTADAN KOPUK)
   +2335 ms SAG      D/C/E/F  51  95 100 100  komut  720/ 280  yon   -338  (ROTADAN KOPUK)
   +2345 ms SAG      D/C/E/F  70 100  99  99  komut  720/ 280  yon   -338  (ROTADAN KOPUK)
   +2355 ms SAG      D/C/E/F 100 100  99  98  komut  720/ 280  yon   -337  (ROTADAN KOPUK)
   +2366 ms SAG      D/C/E/F 100  99  98  89  komut  720/ 280  yon   -337  (ROTADAN KOPUK)
   +2376 ms SAG      D/C/E/F 100  99  98  73  komut  720/ 280  yon   -337  (ROTADAN KOPUK)
   +2388 ms SAG      D/C/E/F 100  98  98  65  komut  720/ 280  yon   -336  (ROTADAN KOPUK)
   +2399 ms SAG      D/C/E/F 100  98  97  59  komut  720/ 280  yon   -336  (ROTADAN KOPUK)
   +2410 ms SAG      D/C/E/F  99  98  90  54  komut  720/ 280  yon   -336  (ROTADAN KOPUK)
   +2421 ms SAG      D/C/E/F  99  98  79  42  komut  720/ 280  yon   -336  (ROTADAN KOPUK)
   +2432 ms SAG      D/C/E/F  99  97  70  39  komut  720/ 280  yon   -337  (ROTADAN KOPUK)
   +2442 ms SAG      D/C/E/F  98  97  64  35  komut  720/ 280  yon   -337  (ROTADAN KOPUK)
   +2452 ms SAG      D/C/E/F  98  94  56  31  komut  720/ 280  yon   -338  (ROTADAN KOPUK)
   +2463 ms SAG      D/C/E/F  97  76  39  27  komut  720/ 280  yon   -338  (ROTADAN KOPUK)
   +2474 ms SAG      D/C/E/F  81  59  30  23  komut  720/ 280  yon   -339  (ROTADAN KOPUK)
   +2484 ms SAG      D/C/E/F  59  32  23  17  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +2495 ms SAG      D/C/E/F  41  22  16  14  komut  720/ 280  yon   -340  (ROTADAN KOPUK)
   +2505 ms SAG      D/C/E/F  21  16  11  11  komut  720/ 280  yon   -341  (ROTADAN KOPUK)
   +2517 ms SAG      D/C/E/F  16  10   6   5  komut  720/ 280  yon   -341  (ROTADAN KOPUK)
   +2527 ms SAG      D/C/E/F  11   6   3   3  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2537 ms SAG      D/C/E/F   7   3   2   0  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2548 ms SAG      D/C/E/F   4   0   0   0  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2559 ms SAG      D/C/E/F   2   0   0   0  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2569 ms SAG      D/C/E/F   1   0   0   0  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2579 ms SAG      D/C/E/F   0   0   0   0  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2589 ms SAG      D/C/E/F   0   0   0   0  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2599 ms SAG      D/C/E/F   0   0   0   0  komut  720/ 280  yon   -342  (ROTADAN KOPUK)
   +2609 ms SAG      D/C/E/F   0   0   0   0  komut  720/ 280  yon   -341  (ROTADAN KOPUK)
   +2619 ms SAG      D/C/E/F   0   0   0   0  komut  720/ 280  yon   -341  (ROTADAN KOPUK)
   +2630 ms SAG      D/C/E/F   0   0   0   0  komut  720/ 280  yon   -341  (ROTADAN KOPUK)
   +2640 ms SAG_BIT  D/C/E/F   0   0   0   0  komut    0/   0  yon   -341  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  457 | 15.7 /  5.1 | 13.1 | 4 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  382 |  6.4 /  2.4 | 20.0 | 0 |   0% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  2.04 | SOL |  +78 |  560 | 10 L90C (+24) | kose | 7/99/98/98
  3.72 | SAG |  -85 |  508 | 9 R90C (-43) | kose | 97/97/97/33
  4.46 | SAG |  -78 |  477 | 8 R90C (-59) | kose | 97/98/98/23
  5.35 | SAG | -263 | 1468 | 8 R90C (+140) | kose | 98/98/99/17
  7.63 | SAG |   +0 |  760 | - | kopukken | 98/99/99/1

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 5 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 2.04 | Sol | 7 | 99 | Yay | S viraj sonu |
| 2 | 3.72 | Sağ | 33 | 97 | Yay | S viraj 2 |
| 3 | 4.46 | Sağ | 23 | 98 | Yay | S viraj 1 |
| 4 | 5.35 | Sağ | 17 | 99 | Yay | S viraj 1 |
| 5 | 7.63 | Sağ | 1 | 99 | Yay | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 2.04 | 2.04 | Sol | 55 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.08 | 2.08 | Sol | 41 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.50 | 2.50 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.54 | 2.54 | Sol | 37 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.72 | 3.72 | Sağ | 33 | altı | S viraj 2 | 3.72 sn dönüş başladı (okuma 33), 85° / 508 ms |
| 3.77 | 3.77 | Sağ | 21 | altı | S viraj 2 | Yeni dönüş yok |
| 4.16 | 4.16 | Sağ | 36 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 4.46 | 4.46 | Sağ | 23 | altı | S viraj 1 | 4.46 sn dönüş başladı (okuma 23), 78° / 477 ms |
| 4.61 | 4.70 | Sağ | 12 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.76 | 4.80 | Sağ | 11 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.88 | 4.88 | Sağ | 32 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.35 | 5.35 | Sağ | 17 | altı | S viraj 1 | 5.35 sn dönüş başladı (okuma 17), 263° / 1468 ms |
| 5.41 | 5.42 | Sağ | 22 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.49 | 5.49 | Sağ | 37 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.53 | 5.53 | Sağ | 39 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.79 | 6.79 | Sağ | 32 | altı | Konum belirsiz | Yeni dönüş yok |
| 6.81 | 6.81 | Sağ | 26 | altı | Konum belirsiz | Yeni dönüş yok |
| 6.85 | 6.85 | Sol | 22 | altı | Konum belirsiz | Yeni dönüş yok |
| 6.88 | 6.88 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 7.62 | 7.62 | Sağ | 49 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 7.66 | 7.66 | Sağ | 11 | altı | Konum belirsiz | Yeni dönüş yok |
| 7.71 | 7.71 | Sol | 44 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 7.76 | 7.76 | Sol | 15 | altı | Konum belirsiz | Yeni dönüş yok |
| 8.01 | 8.07 | Sağ | 34 | altı | Konum belirsiz | Yeni dönüş yok |
| 8.01 | 8.10 | Sol | 47 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 8.13 | 8.26 | Sağ | 11 | altı | Konum belirsiz | Yeni dönüş yok |
| 8.24 | 8.28 | Sol | 11 | altı | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.9, 9 R90C 3.8, 8 R90C 4.6

Gorseller:
- docs/analiz/pyb2_yay_056_ccw_kosu1/2026-11-28-pyb2-yay-056-ccw-kosu1_kart.png
- docs/analiz/pyb2_yay_056_ccw_kosu1/2026-11-28-pyb2-yay-056-ccw-kosu1_donusler.png
- docs/analiz/pyb2_yay_056_ccw_kosu1/2026-11-28-pyb2-yay-056-ccw-kosu1_genel.png
- docs/analiz/pyb2_yay_056_ccw_kosu1/2026-11-28-pyb2-yay-056-ccw-kosu1_yon.png
- docs/analiz/pyb2_yay_056_ccw_kosu1/2026-11-28-pyb2-yay-056-ccw-kosu1_olay1.png
