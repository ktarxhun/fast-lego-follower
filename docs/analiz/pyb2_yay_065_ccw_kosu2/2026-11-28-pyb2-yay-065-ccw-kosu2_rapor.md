# Kosu analizi: 2026-11-28-pyb2-yay-065-ccw-kosu2

Kaynak: YOGUN bellek kaydi (2989 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 32.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-48. Beyaz 98, siyah 20.
Hizalama: robot ve rota yonu arasinda ortalama 5.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 13243 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 46 (kose 34, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 2, TERS 7), donuslerde toplam 17.7 sn. Ani teker komut degisimi 104 (3.2/sn).

## Kritik olaylar

### 1. TERS_DONUS  (16.30 - 16.93 sn)
Yer: rota 6547 mm: onceki eleman 31 L90S (119 mm geride), sonraki 30 R90S (197 mm ileride)
- KOK SEBEP ADAYI: 13.33 sn'de eleman 34 L90S'de robot 90 yerine 162 derece dondu (fazla donme)
- robot SAG dondu (-110 derece, 622 ms); burada beklenen eleman 31 L90S (+91 derece)
- donusu tetikleyen okuma D/C/E/F = 99/1/99/8
- olaydan once cizgi: -139 ms robotun SAGINDA 16 mm, -91 ms robotun SAGINDA 16 mm, -80 ms robotun SAGINDA 16 mm, -69 ms robotun SAGINDA 16 mm, -21 ms robotun SOLUNDA 16 mm
- olaydan onceki 7 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
- TESHIS: cizgi az once robotun SOL tarafindaydi ama robot SAG dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -129 ms T        D/C/E/F  99  99  99  99  komut  599/ 544  yon   +249 rota   +227 hata  +22  rota  6490 mm
    -116 ms T        D/C/E/F  99  99  99  99  komut  501/ 702  yon   +249 rota   +227 hata  +22  rota  6494 mm
    -103 ms T        D/C/E/F  99  99  99  99  komut  400/ 863  yon   +248 rota   +227 hata  +21  rota  6498 mm
     -91 ms T        D/C/E/F  99  99  17  99  komut  526/ 773  yon   +246 rota   +227 hata  +19  rota  6503 mm
     -80 ms T        D/C/E/F  99  99   0  99  komut  475/ 824  yon   +243 rota   +227 hata  +16  rota  6509 mm
     -69 ms T        D/C/E/F  99  99   0  99  komut  458/ 841  yon   +241 rota   +227 hata  +14  rota  6513 mm
     -56 ms T        D/C/E/F  99  99  88  98  komut  350/ 950  yon   +238 rota   +226 hata  +12  rota  6517 mm
     -45 ms T        D/C/E/F  99  99  99  98  komut  350/ 950  yon   +236 rota   +226 hata  +10  rota  6522 mm
     -34 ms T        D/C/E/F  99  87  99  98  komut  350/ 950  yon   +234 rota   +227 hata   +7  rota  6530 mm
     -21 ms T        D/C/E/F  99   3  99  98  komut  350/ 950  yon   +231 rota   +226 hata   +5  rota  6536 mm
      +0 ms SAG_BAS  D/C/E/F  99   1  99   8  komut  835/ 302  yon   +228 rota   +226 hata   +2  rota  6547 mm
     +10 ms SAG      D/C/E/F  99   8  92   1  komut  835/ 302  yon   +227 rota   +227 hata   +1  rota  6561 mm
     +21 ms SAG      D/C/E/F  99  29  12   0  komut  835/ 302  yon   +226 rota   +227 hata   -0  rota  6606 mm
     +31 ms SAG      D/C/E/F  99   7   0   1  komut  835/ 302  yon   +226 rota   +226 hata   -0  rota  6633 mm
     +42 ms SAG      D/C/E/F  99   0   0  28  komut  835/ 302  yon   +226 rota   +227 hata   -1  rota  6660 mm
     +53 ms SAG      D/C/E/F  99   3   2  98  komut  835/ 302  yon   +226 rota   +227 hata   -2  rota  6696 mm
     +63 ms SAG      D/C/E/F  99  73  66  99  komut  835/ 302  yon   +226 rota   +227 hata   -2  rota  6701 mm
     +73 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +225 rota   +227 hata   -2  rota  6705 mm
     +84 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +225 rota   +227 hata   -2  rota  6710 mm
     +94 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +225 rota   +228 hata   -3  rota  6715 mm
    +104 ms SAG      D/C/E/F  99  99  99  99  komut  835/ 302  yon   +224 rota   +228 hata   -3  rota  6719 mm
    +115 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +224 rota   +227 hata   -4  rota  6723 mm
    +125 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +222 rota   +228 hata   -5  rota  6729 mm
    +137 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +221 rota   +227 hata   -6  rota  6732 mm
    +147 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +220 rota   +227 hata   -7  rota  6738 mm
    +157 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +219 rota   +226 hata   -7  rota  6740 mm
    +167 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +218 rota   +226 hata   -8  rota  6745 mm
    +177 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +216 rota   +224 hata   -8  rota  6750 mm
    +188 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +214 rota   +221 hata   -7  rota  6755 mm
    +198 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +213 rota   +218 hata   -5  rota  6760 mm
    +208 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +211 rota   +212 hata   -1  rota  6766 mm
    +219 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +209 rota   +209 hata   +0  rota  6768 mm
    +229 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +208 rota   +209 hata   -2  rota  6768 mm
    +239 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +206 rota   +210 hata   -4  rota  6768 mm
    +249 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +204 rota   +209 hata   -6  rota  6768 mm
    +259 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +202 rota   +200 hata   +2  rota  6774 mm
    +269 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +200 rota   +197 hata   +3  rota  6776 mm
    +279 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +198 rota   +197 hata   +1  rota  6776 mm
    +291 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +196 rota   +197 hata   -1  rota  6776 mm
    +301 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +193 rota   +197 hata   -3  rota  6776 mm
    +311 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +191 rota   +190 hata   +2  rota  6780 mm
    +322 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +189 rota   +182 hata   +6  rota  6784 mm
    +333 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +186 rota   +183 hata   +4  rota  6784 mm
    +343 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +184 rota   +183 hata   +1  rota  6784 mm
    +353 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +182 rota   +182 hata   -1  rota  6784 mm
    +364 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +179 rota   +183 hata   -3  rota  6784 mm
    +374 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +177 rota   +175 hata   +1  rota  6788 mm
    +385 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +174 rota   +168 hata   +6  rota  6792 mm
    +395 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +171 rota   +168 hata   +3  rota  6792 mm
    +405 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +169 rota   +168 hata   +1  rota  6792 mm
    +416 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +166 rota   +168 hata   -2  rota  6792 mm
    +426 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +164 rota   +168 hata   -4  rota  6792 mm
    +436 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +161 rota   +166 hata   -5  rota  6793 mm
    +447 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +159 rota   +158 hata   +0  rota  6798 mm
    +458 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +156 rota   +155 hata   +1  rota  6800 mm
    +468 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +154 rota   +156 hata   -2  rota  6800 mm
    +478 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +152 rota   +155 hata   -4  rota  6800 mm
    +489 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +149 rota   +152 hata   -2  rota  6803 mm
    +500 ms SAG      D/C/E/F  99  99  99  99  komut  835/ 302  yon   +147 rota   +146 hata   +1  rota  6808 mm
    +510 ms SAG      D/C/E/F  99  99  99  99  komut  835/ 302  yon   +144 rota   +146 hata   -1  rota  6808 mm
    +522 ms SAG      D/C/E/F  99  99  99  99  komut  835/ 302  yon   +142 rota   +144 hata   -2  rota  6810 mm
    +532 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +139 rota   +140 hata   -1  rota  6815 mm
    +542 ms SAG      D/C/E/F  99  99  99  99  komut  835/ 302  yon   +137 rota   +138 hata   -1  rota  6820 mm
    +553 ms SAG      D/C/E/F  99  99  99  82  komut  835/ 302  yon   +135 rota   +137 hata   -2  rota  6827 mm
    +563 ms SAG      D/C/E/F  99  99  99   5  komut  835/ 302  yon   +132 rota   +136 hata   -4  rota  6832 mm
    +573 ms SAG      D/C/E/F  99  99  99   3  komut  835/ 302  yon   +130 rota   +136 hata   -6  rota  6836 mm
    +583 ms SAG      D/C/E/F  99  99  99  47  komut  835/ 302  yon   +128 rota   +136 hata   -9  rota  6841 mm
    +593 ms SAG      D/C/E/F  99  99  99  99  komut  835/ 302  yon   +125 rota   +136 hata  -11  rota  6845 mm
    +603 ms SAG      D/C/E/F  99  99  99  99  komut  835/ 302  yon   +123 rota   +137 hata  -14  rota  6851 mm
    +610 ms SAG      D/C/E/F  99  99  15  99  komut  835/ 302  yon   +121 rota   +137 hata  -15  rota  6854 mm
    +622 ms SAG_BIT  D/C/E/F  99  99   3  99  komut -474/ 742  yon   +118 rota   +136 hata  -18  rota  6858 mm
    +632 ms T        D/C/E/F  99  99  58  99  komut -474/ 742  yon   +116 rota   +137 hata  -21  rota  6863 mm
    +642 ms T        D/C/E/F  99  99  99  99  komut -474/ 742  yon   +114 rota   +136 hata  -23  rota  6866 mm
    +652 ms T        D/C/E/F  99  57  99  99  komut -474/ 742  yon   +112 rota   +137 hata  -25  rota  6870 mm
    +662 ms T        D/C/E/F  99   3  98  98  komut -474/ 742  yon   +110 rota   +136 hata  -27  rota  6872 mm
```

### 2. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (27.24 - 32.47 sn)
Yer: rota 11156 mm: onceki eleman 19 L90S (228 mm geride), sonraki 18 R90S (112 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan +78 derece farkli
- geri girdigi yer: rota 13416 mm, eleman 12 L90S'den 124 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 2272 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SOL dondu (+120 derece, 637 ms); burada beklenen eleman 18 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 14/99/99/99
- olaydan once cizgi: -112 ms robotun SAGINDA 16 mm, -99 ms robotun SAGINDA 16 mm, -73 ms robotun SOLUNDA 17 mm, -60 ms robotun SOLUNDA 16 mm, -50 ms robotun SOLUNDA 16 mm
- olaydan onceki 4 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -136 ms T        D/C/E/F  98  98  40  98  komut  493/ 710  yon   +737 rota   +722 hata  +15  rota 11103 mm
    -123 ms T        D/C/E/F  98  98   4  98  komut  521/ 742  yon   +736 rota   +722 hata  +14  rota 11107 mm
    -112 ms T        D/C/E/F  98  98   0  99  komut  480/ 819  yon   +733 rota   +722 hata  +11  rota 11113 mm
     -99 ms T        D/C/E/F  98  99  17  99  komut  400/ 899  yon   +730 rota   +721 hata   +9  rota 11117 mm
     -86 ms T        D/C/E/F  97  98  98  98  komut  350/ 950  yon   +727 rota   +721 hata   +6  rota 11122 mm
     -73 ms T        D/C/E/F  97  60  98  98  komut  350/ 950  yon   +724 rota   +722 hata   +2  rota 11128 mm
     -60 ms T        D/C/E/F  97   4  98  98  komut  350/ 950  yon   +721 rota   +721 hata   -0  rota 11134 mm
     -50 ms T        D/C/E/F  98   5  99  98  komut  350/ 950  yon   +720 rota   +721 hata   -2  rota 11139 mm
     -37 ms T        D/C/E/F  98  99  99  99  komut  497/ 802  yon   +718 rota   +721 hata   -4  rota 11146 mm
     -25 ms T        D/C/E/F  97  98  99  98  komut  498/ 801  yon   +716 rota   +721 hata   -5  rota 11151 mm
      +0 ms T        D/C/E/F  97  98  99  98  komut  533/ 766  yon   +715 rota   +721 hata   -6  rota 11156 mm
     +11 ms T        D/C/E/F  98  99  99  99  komut  572/ 727  yon   +714 rota   +722 hata   -8  rota 11168 mm
     +23 ms SOL_BAS  D/C/E/F  14  99  99  99  komut  302/ 835  yon   +713 rota   +722 hata   -8  rota 11175 mm
     +34 ms SOL      D/C/E/F   5  99  99  99  komut  302/ 835  yon   +713 rota   +722 hata   -9  rota 11181 mm
     +44 ms SOL      D/C/E/F   4  99  99  99  komut  302/ 835  yon   +713 rota   +722 hata   -9  rota 11185 mm
     +55 ms SOL      D/C/E/F   3  27  99  99  komut  302/ 835  yon   +713 rota   +722 hata   -8  rota 11189 mm
     +66 ms SOL      D/C/E/F  22   4  99  99  komut  302/ 835  yon   +714 rota   +722 hata   -8  rota 11195 mm
     +77 ms SOL      D/C/E/F  99   3   3  67  komut  302/ 835  yon   +714 rota   +722 hata   -8  rota 11198 mm
     +87 ms SOL      D/C/E/F  98  35   5   3  komut  302/ 835  yon   +715 rota   +722 hata   -7  rota 11203 mm
     +97 ms SOL      D/C/E/F  97  99  78   2  komut  302/ 835  yon   +716 rota   +722 hata   -6  rota 11207 mm
    +107 ms SOL      D/C/E/F  98  99  99  29  komut  302/ 835  yon   +716 rota   +722 hata   -5  rota 11211 mm
    +119 ms SOL      D/C/E/F  98  99  99  99  komut  302/ 835  yon   +718 rota   +722 hata   -4  rota 11215 mm
    +129 ms SOL      D/C/E/F  98  99  99  99  komut  302/ 835  yon   +719 rota   +722 hata   -3  rota 11220 mm
    +139 ms SOL      D/C/E/F  98  98  98  99  komut  302/ 835  yon   +720 rota   +722 hata   -2  rota 11223 mm
    +149 ms SOL      D/C/E/F  97  98  98  98  komut  302/ 835  yon   +721 rota   +722 hata   -1  rota 11228 mm
    +159 ms SOL      D/C/E/F  97  98  98  98  komut  302/ 835  yon   +723 rota   +722 hata   +0  rota 11232 mm
    +170 ms SOL      D/C/E/F  97  98  98  98  komut  302/ 835  yon   +724 rota   +723 hata   +1  rota 11237 mm
    +181 ms SOL      D/C/E/F  97  98  98  98  komut  302/ 835  yon   +726 rota   +723 hata   +3  rota 11244 mm
    +191 ms SOL      D/C/E/F  97  98  98  98  komut  302/ 835  yon   +728 rota   +723 hata   +5  rota 11248 mm
    +201 ms SOL      D/C/E/F  97  98  98  98  komut  302/ 835  yon   +729 rota   +723 hata   +6  rota 11248 mm
    +211 ms SOL      D/C/E/F  97  98  98  98  komut  302/ 835  yon   +731 rota   +723 hata   +8  rota 11248 mm
    +223 ms SOL      D/C/E/F  97  98  98  98  komut  302/ 835  yon   +733 rota   +723 hata  +10  rota 11248 mm
    +233 ms SOL      D/C/E/F  98  98  98  98  komut  302/ 835  yon   +735 rota   +723 hata  +12  rota 11251 mm
    +244 ms SOL      D/C/E/F  98  98  98  98  komut  302/ 835  yon   +737 rota   +723 hata  +14  rota 11256 mm
    +256 ms SOL      D/C/E/F  98  98  98  98  komut  302/ 835  yon   +739 rota   +723 hata  +16  rota 11256 mm
    +266 ms SOL      D/C/E/F  97  98  97  98  komut  302/ 835  yon   +741 rota   +722 hata  +19  rota 11259 mm
    +278 ms SOL      D/C/E/F  98  98  97  98  komut  302/ 835  yon   +744 rota   +722 hata  +22  rota 11264 mm
    +288 ms SOL      D/C/E/F  98  98  97  98  komut  302/ 835  yon   +746 rota   +721 hata  +25  rota 11269 mm
    +298 ms SOL      D/C/E/F  98  98  97  98  komut  302/ 835  yon   +748 rota   +720 hata  +29  rota 11274 mm
    +308 ms SOL      D/C/E/F  98  98  97  97  komut  302/ 835  yon   +750 rota   +717 hata  +33  rota 11279 mm
    +320 ms SOL      D/C/E/F  98  97  97  97  komut  302/ 835  yon   +754 rota   +720 hata  +33  rota 11340 mm
    +330 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +756  (ROTADAN KOPUK)
    +341 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +758  (ROTADAN KOPUK)
    +351 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +761  (ROTADAN KOPUK)
    +362 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +764  (ROTADAN KOPUK)
    +372 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +766  (ROTADAN KOPUK)
    +383 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +769  (ROTADAN KOPUK)
    +395 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +772  (ROTADAN KOPUK)
    +405 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +774  (ROTADAN KOPUK)
    +415 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +777  (ROTADAN KOPUK)
    +425 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +779  (ROTADAN KOPUK)
    +436 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +781  (ROTADAN KOPUK)
    +447 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +784  (ROTADAN KOPUK)
    +458 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +786  (ROTADAN KOPUK)
    +468 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +789  (ROTADAN KOPUK)
    +479 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +791  (ROTADAN KOPUK)
    +490 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +794  (ROTADAN KOPUK)
    +500 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +796  (ROTADAN KOPUK)
    +511 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +798  (ROTADAN KOPUK)
    +521 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +801  (ROTADAN KOPUK)
    +531 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +803  (ROTADAN KOPUK)
    +542 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +806  (ROTADAN KOPUK)
    +553 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +808  (ROTADAN KOPUK)
    +564 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +811  (ROTADAN KOPUK)
    +574 ms SOL      D/C/E/F  97  97  96  97  komut  302/ 835  yon   +813  (ROTADAN KOPUK)
    +585 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +816  (ROTADAN KOPUK)
    +595 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +818  (ROTADAN KOPUK)
    +607 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +821  (ROTADAN KOPUK)
    +619 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +824 rota   +811 hata  +12  rota 13419 mm
    +629 ms SOL      D/C/E/F  97  97  97  97  komut  302/ 835  yon   +826 rota   +811 hata  +14  rota 13414 mm
    +640 ms SOL      D/C/E/F  97  97  97  65  komut  302/ 835  yon   +828 rota   +811 hata  +17  rota 13409 mm
    +649 ms SOL      D/C/E/F  97  97  97   1  komut  302/ 835  yon   +830 rota   +811 hata  +19  rota 13404 mm
    +660 ms SOL_BIT  D/C/E/F  98  98  98   0  komut  742/-600  yon   +833 rota   +811 hata  +21  rota 13399 mm
    +666 ms SAG_BAS  D/C/E/F  98  98  17  24  komut  835/ 183  yon   +834 rota   +811 hata  +23  rota 13396 mm
    +677 ms SAG      D/C/E/F  98  98   1  99  komut  835/ 183  yon   +837 rota   +812 hata  +25  rota 13392 mm
    +687 ms SAG      D/C/E/F  98  98   0  98  komut  835/ 183  yon   +839 rota   +812 hata  +27  rota 13386 mm
    +698 ms SAG      D/C/E/F  98  98   0  98  komut  835/ 183  yon   +842 rota   +812 hata  +30  rota 13380 mm
    +708 ms SAG      D/C/E/F  98  98   0  98  komut  835/ 183  yon   +843 rota   +812 hata  +32  rota 13376 mm
    +720 ms SAG      D/C/E/F  98  98   0  98  komut  835/ 183  yon   +845 rota   +812 hata  +33  rota 13372 mm
    +730 ms SAG      D/C/E/F  98  98   1  98  komut  835/ 183  yon   +846 rota   +812 hata  +35  rota 13368 mm
    +740 ms SAG      D/C/E/F  98  98  37  98  komut  835/ 183  yon   +847 rota   +812 hata  +35  rota 13364 mm
    +752 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 183  yon   +847 rota   +812 hata  +35  rota 13360 mm
    +762 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 183  yon   +846 rota   +812 hata  +34  rota 13355 mm
    +772 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 183  yon   +845 rota   +812 hata  +34  rota 13351 mm
    +783 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 183  yon   +844 rota   +812 hata  +32  rota 13346 mm
    +793 ms SAG      D/C/E/F  98   4  98  98  komut  835/ 183  yon   +842 rota   +812 hata  +30  rota 13342 mm
    +804 ms SAG      D/C/E/F  98   2  98  98  komut  835/ 183  yon   +839 rota   +812 hata  +27  rota 13337 mm
    +814 ms SAG      D/C/E/F  98  99  98  98  komut  835/ 183  yon   +837 rota   +812 hata  +25  rota 13333 mm
    +825 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 183  yon   +834 rota   +812 hata  +22  rota 13329 mm
    +852 ms SAG      D/C/E/F   2  98  98  97  komut  835/ 183  yon   +831 rota   +812 hata  +19  rota 13325 mm
    +862 ms SAG      D/C/E/F  97  98  97  97  komut  835/ 183  yon   +824 rota   +811 hata  +12  rota 13316 mm
    +873 ms SAG      D/C/E/F  97  98  97  97  komut  835/ 183  yon   +820 rota   +812 hata   +9  rota 13311 mm
    +884 ms SAG      D/C/E/F  97  98  97  97  komut  835/ 183  yon   +817 rota   +811 hata   +6  rota 13307 mm
    +894 ms SAG      D/C/E/F  97  98  97  97  komut  835/ 183  yon   +814 rota   +811 hata   +3  rota 13303 mm
    +905 ms SAG      D/C/E/F  97  98  97  97  komut  835/ 183  yon   +811 rota   +811 hata   +0  rota 13299 mm
    +916 ms SAG      D/C/E/F  98  98  97  97  komut  835/ 183  yon   +808 rota   +809 hata   -2  rota 13296 mm
    +927 ms SAG      D/C/E/F  97  98  97  97  komut  835/ 183  yon   +805 rota   +807 hata   -2  rota 13292 mm
    +939 ms SAG      D/C/E/F  97  98  97  97  komut  835/ 183  yon   +802 rota   +804 hata   -2  rota 13287 mm
    +950 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +798 rota   +800 hata   -1  rota 13283 mm
    +961 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +796 rota   +795 hata   +1  rota 13279 mm
    +971 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +793 rota   +790 hata   +3  rota 13276 mm
    +982 ms SAG      D/C/E/F  97  98  97  97  komut  835/ 183  yon   +790 rota   +785 hata   +6  rota 13272 mm
    +993 ms SAG      D/C/E/F  97  98  97  97  komut  835/ 183  yon   +788 rota   +784 hata   +3  rota 13272 mm
   +1004 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +785 rota   +785 hata   -0  rota 13272 mm
   +1016 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +781 rota   +784 hata   -3  rota 13272 mm
   +1026 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +779 rota   +781 hata   -2  rota 13270 mm
   +1036 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +776 rota   +774 hata   +2  rota 13266 mm
   +1046 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +773 rota   +770 hata   +3  rota 13264 mm
   +1056 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +770 rota   +770 hata   +0  rota 13264 mm
   +1066 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +768 rota   +769 hata   -1  rota 13263 mm
   +1077 ms SAG      D/C/E/F  97  97  97  97  komut  835/ 183  yon   +765 rota   +762 hata   +3  rota 13259 mm
   +1088 ms SAG      D/C/E/F  97  97  97  98  komut  835/ 183  yon   +761 rota   +756 hata   +5  rota 13256 mm
   +1098 ms SAG      D/C/E/F  97  98  97  98  komut  835/ 183  yon   +758 rota   +756 hata   +2  rota 13256 mm
   +1108 ms SAG      D/C/E/F  97  98  98  98  komut  835/ 183  yon   +755 rota   +756 hata   -1  rota 13256 mm
   +1118 ms SAG      D/C/E/F  97  98  98  98  komut  835/ 183  yon   +752 rota   +756 hata   -4  rota 13256 mm
   +1128 ms SAG      D/C/E/F  97  98  98  98  komut  835/ 183  yon   +749 rota   +754 hata   -5  rota 13255 mm
   +1138 ms SAG      D/C/E/F  97  98  98  98  komut  835/ 183  yon   +746 rota   +747 hata   -1  rota 13251 mm
   +1149 ms SAG      D/C/E/F  97  98  98  98  komut  835/ 183  yon   +742 rota   +739 hata   +3  rota 13245 mm
   +1159 ms SAG      D/C/E/F  98  98  98   0  komut  835/ 183  yon   +739 rota   +734 hata   +5  rota 13241 mm
   +1169 ms SAG      D/C/E/F  98  98  98  20  komut  835/ 183  yon   +736 rota   +730 hata   +6  rota 13238 mm
   +1179 ms SAG      D/C/E/F  98  98  98  99  komut  835/ 183  yon   +733 rota   +728 hata   +5  rota 13236 mm
   +1189 ms SAG      D/C/E/F  98  99  98  99  komut  835/ 183  yon   +730 rota   +726 hata   +4  rota 13230 mm
   +1193 ms SAG      D/C/E/F  98  99   6  99  komut  835/ 183  yon   +728 rota   +724 hata   +4  rota 13230 mm
   +1204 ms SAG_BIT  D/C/E/F  98  99   0  99  komut -474/ 742  yon   +725 rota   +723 hata   +1  rota 13225 mm
   +1215 ms T        D/C/E/F  98  99 100  99  komut -474/ 742  yon   +722 rota   +722 hata   -0  rota 13223 mm
   +1225 ms T        D/C/E/F  97  99  99  99  komut -474/ 742  yon   +718 rota   +721 hata   -3  rota 13219 mm
   +1238 ms T        D/C/E/F  97   3  99  99  komut -474/ 742  yon   +715 rota   +721 hata   -6  rota 13215 mm
   +1248 ms T        D/C/E/F  97 100  99  99  komut -474/ 742  yon   +712 rota   +719 hata   -7  rota 13214 mm
   +1258 ms T        D/C/E/F  98  99  99  99  komut -474/ 742  yon   +710 rota   +719 hata   -9  rota 13212 mm
   +1271 ms T        D/C/E/F  98  99  99  99  komut -474/ 742  yon   +708 rota   +719 hata  -11  rota 13210 mm
   +1282 ms T        D/C/E/F   7  99  99  99  komut  193/ 950  yon   +708 rota   +719 hata  -12  rota 13209 mm
   +1294 ms T        D/C/E/F   5  99  99  99  komut  304/ 899  yon   +708 rota   +720 hata  -12  rota 13207 mm
   +1304 ms T        D/C/E/F  27  99  99  99  komut  493/ 770  yon   +709 rota   +720 hata  -11  rota 13204 mm
   +1316 ms T        D/C/E/F  97  99  99  99  komut  950/ 350  yon   +711 rota   +720 hata  -10  rota 13200 mm
   +1328 ms T        D/C/E/F  98  99  99  99  komut  950/ 350  yon   +713 rota   +720 hata   -7  rota 13195 mm
   +1341 ms T        D/C/E/F  98  69  99  99  komut  950/ 350  yon   +716 rota   +720 hata   -4  rota 13189 mm
   +1354 ms T        D/C/E/F  97   2  98  98  komut  837/ 462  yon   +720 rota   +721 hata   -2  rota 13186 mm
   +1366 ms T        D/C/E/F  98  99  99  98  komut  950/ 350  yon   +723 rota   +721 hata   +2  rota 13179 mm
   +1378 ms T        D/C/E/F  98  99  99  99  komut  950/ 350  yon   +725 rota   +721 hata   +4  rota 13175 mm
   +1388 ms T        D/C/E/F  98  99  63  99  komut  950/ 350  yon   +727 rota   +721 hata   +6  rota 13170 mm
   +1401 ms SAG_BAS  D/C/E/F  91  76   5   5  komut  835/ 183  yon   +729 rota   +721 hata   +8  rota 13163 mm
   +1412 ms SAG      D/C/E/F  70  40   3   3  komut  835/ 183  yon   +730 rota   +721 hata   +9  rota 13159 mm
   +1417 ms SAG_BIT  D/C/E/F  51  12   3   3  komut  584/ 584  yon   +730 rota   +721 hata   +9  rota 13157 mm
   +1427 ms K        D/C/E/F  25   4   1  12  komut  584/ 584  yon   +731 rota   +721 hata  +10  rota 13152 mm
   +1439 ms T        D/C/E/F   5   3   1  77  komut  365/ 934  yon   +732 rota   +722 hata  +10  rota 13148 mm
   +1449 ms T        D/C/E/F   2   5   4  99  komut  289/1000  yon   +732 rota   +721 hata  +11  rota 13144 mm
   +1462 ms T        D/C/E/F   5  23   4  98  komut  320/ 979  yon   +732 rota   +722 hata  +11  rota 13138 mm
   +1474 ms T        D/C/E/F  43  83  18  98  komut  586/ 713  yon   +732 rota   +722 hata  +11  rota 13134 mm
   +1487 ms T        D/C/E/F  99  98  18  98  komut  781/ 518  yon   +732 rota   +722 hata  +11  rota 13127 mm
   +1498 ms T        D/C/E/F  97  98  24  98  komut  786/ 513  yon   +732 rota   +722 hata  +11  rota 13123 mm
   +1511 ms T        D/C/E/F  97  98  31  98  komut  768/ 531  yon   +732 rota   +722 hata  +11  rota 13117 mm
   +1523 ms T        D/C/E/F  97  98  64  98  komut  718/ 581  yon   +732 rota   +722 hata  +11  rota 13112 mm
   +1536 ms T        D/C/E/F  97  98  87  98  komut  694/ 605  yon   +733 rota   +722 hata  +11  rota 13107 mm
   +1549 ms T        D/C/E/F  97  98  99  98  komut  663/ 636  yon   +733 rota   +722 hata  +11  rota 13102 mm
   +1562 ms T        D/C/E/F  97  98  98  98  komut  659/ 640  yon   +733 rota   +722 hata  +11  rota 13095 mm
   +1574 ms T        D/C/E/F  97  98  98  98  komut  645/ 654  yon   +733 rota   +722 hata  +11  rota 13091 mm
   +1586 ms T        D/C/E/F  97  98  98  98  komut  647/ 652  yon   +733 rota   +722 hata  +11  rota 13085 mm
   +1598 ms T        D/C/E/F  97  98  98  98  komut  636/ 663  yon   +733 rota   +722 hata  +11  rota 13080 mm
   +1610 ms T        D/C/E/F  97  98  98  98  komut  633/ 666  yon   +733 rota   +722 hata  +11  rota 13074 mm
   +1622 ms T        D/C/E/F  97  98  98  98  komut  626/ 673  yon   +733 rota   +722 hata  +11  rota 13068 mm
   +1634 ms T        D/C/E/F  97  98  98  98  komut  642/ 657  yon   +733 rota   +722 hata  +11  rota 13061 mm
   +1644 ms T        D/C/E/F  97  98  98  98  komut  635/ 664  yon   +732 rota   +722 hata  +11  rota 13058 mm
   +1657 ms T        D/C/E/F  97  98  98  98  komut  639/ 660  yon   +732 rota   +722 hata  +11  rota 13051 mm
   +1678 ms T        D/C/E/F  97  98  98  98  komut  637/ 662  yon   +732 rota   +722 hata  +11  rota 13048 mm
   +1688 ms T        D/C/E/F  97  98  98  98  komut  651/ 648  yon   +732 rota   +722 hata  +11  rota 13035 mm
   +1700 ms T        D/C/E/F  97  98  98  98  komut  651/ 648  yon   +732 rota   +722 hata  +11  rota 13026 mm
   +1713 ms T        D/C/E/F  97  98  98  99  komut  657/ 642  yon   +732 rota   +722 hata  +11  rota 13021 mm
   +1726 ms T        D/C/E/F  98  98  98  99  komut  675/ 624  yon   +732 rota   +722 hata  +11  rota 13012 mm
   +1739 ms T        D/C/E/F  98  98  98  91  komut  650/ 649  yon   +733 rota   +722 hata  +11  rota 13007 mm
   +1752 ms T        D/C/E/F  97  98  98  64  komut  760/ 539  yon   +733 rota   +722 hata  +11  rota 12999 mm
   +1765 ms SAG_BAS  D/C/E/F  97  98  98  29  komut  835/ 302  yon   +733 rota   +722 hata  +11  rota 12991 mm
   +1776 ms SAG      D/C/E/F  97  98  98  17  komut  835/ 302  yon   +733 rota   +721 hata  +11  rota 12984 mm
   +1788 ms SAG      D/C/E/F  97  98  98  10  komut  835/ 302  yon   +733 rota   +721 hata  +11  rota 12978 mm
   +1798 ms SAG      D/C/E/F  97  98  98   6  komut  835/ 302  yon   +732 rota   +721 hata  +11  rota 12973 mm
   +1808 ms SAG      D/C/E/F  97  98  98   5  komut  835/ 302  yon   +732 rota   +721 hata  +11  rota 12967 mm
   +1819 ms SAG      D/C/E/F  97  98  98   4  komut  835/ 302  yon   +732 rota   +721 hata  +11  rota 12960 mm
   +1829 ms SAG      D/C/E/F  97  98  98   5  komut  835/ 302  yon   +732 rota   +721 hata  +10  rota 12954 mm
   +1840 ms SAG      D/C/E/F  97  98  98   8  komut  835/ 302  yon   +731 rota   +721 hata  +10  rota 12949 mm
   +1851 ms SAG      D/C/E/F  97  98  98  17  komut  835/ 302  yon   +730 rota   +721 hata   +9  rota 12943 mm
   +1863 ms SAG      D/C/E/F  97  98  98  38  komut  835/ 302  yon   +729 rota   +721 hata   +8  rota 12937 mm
   +1874 ms SAG      D/C/E/F  97  98  98  78  komut  835/ 302  yon   +728 rota   +721 hata   +7  rota 12930 mm
   +1884 ms SAG      D/C/E/F  98  98  99  99  komut  835/ 302  yon   +727 rota   +721 hata   +5  rota 12924 mm
   +1894 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +725 rota   +721 hata   +4  rota 12919 mm
   +1904 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +724 rota   +721 hata   +3  rota 12914 mm
   +1915 ms SAG      D/C/E/F  98  99  74  99  komut  835/ 302  yon   +722 rota   +722 hata   +0  rota 12907 mm
   +1924 ms SAG      D/C/E/F  98  99   0  99  komut  835/ 302  yon   +720 rota   +721 hata   -1  rota 12904 mm
   +1934 ms SAG_BIT  D/C/E/F  98  99   1  99  komut -474/ 742  yon   +718 rota   +722 hata   -4  rota 12897 mm
   +1944 ms T        D/C/E/F  97  99  78  99  komut -474/ 742  yon   +716 rota   +721 hata   -5  rota 12893 mm
   +1954 ms T        D/C/E/F  97  98  99  99  komut -474/ 742  yon   +714 rota   +721 hata   -8  rota 12888 mm
   +1964 ms T        D/C/E/F  97  99  99  99  komut -474/ 742  yon   +711 rota   +722 hata  -11  rota 12884 mm
   +1974 ms T        D/C/E/F  98  70  99  99  komut -474/ 742  yon   +709 rota   +722 hata  -13  rota 12882 mm
   +1984 ms T        D/C/E/F  98   3  99  99  komut -474/ 742  yon   +707 rota   +721 hata  -15  rota 12880 mm
   +1994 ms T        D/C/E/F  98  99  99  99  komut -474/ 742  yon   +705 rota   +721 hata  -16  rota 12877 mm
   +2004 ms T        D/C/E/F  97  99  99  99  komut -474/ 742  yon   +704 rota   +721 hata  -17  rota 12874 mm
   +2014 ms T        D/C/E/F  98  99  99  99  komut  573/ 570  yon   +704 rota   +721 hata  -18  rota 12872 mm
   +2027 ms T        D/C/E/F  98  99  99  99  komut  753/ 450  yon   +704 rota   +721 hata  -17  rota 12867 mm
   +2038 ms T        D/C/E/F  98  99  99  99  komut  888/ 375  yon   +706 rota   +722 hata  -16  rota 12864 mm
   +2049 ms T        D/C/E/F  98  99  99  99  komut  950/ 350  yon   +708 rota   +721 hata  -14  rota 12858 mm
   +2063 ms T        D/C/E/F  98  37  99  99  komut  860/ 439  yon   +710 rota   +721 hata  -11  rota 12853 mm
   +2078 ms T        D/C/E/F  97   8  98  98  komut  819/ 480  yon   +714 rota   +722 hata   -9  rota 12850 mm
   +2090 ms T        D/C/E/F  97  99  98  98  komut  950/ 350  yon   +716 rota   +722 hata   -5  rota 12843 mm
   +2101 ms T        D/C/E/F  97  99  99  99  komut  950/ 350  yon   +719 rota   +722 hata   -3  rota 12837 mm
   +2114 ms T        D/C/E/F  97  98  99  99  komut  839/ 460  yon   +720 rota   +722 hata   -1  rota 12832 mm
   +2127 ms T        D/C/E/F  97  98  63  98  komut  898/ 401  yon   +722 rota   +722 hata   +0  rota 12825 mm
   +2140 ms T        D/C/E/F  96  98   5  98  komut  950/ 350  yon   +723 rota   +722 hata   +2  rota 12819 mm
   +2152 ms T        D/C/E/F  96  98   2  98  komut  927/ 372  yon   +724 rota   +722 hata   +2  rota 12814 mm
   +2165 ms T        D/C/E/F  97  98   0  98  komut  883/ 416  yon   +725 rota   +722 hata   +3  rota 12808 mm
   +2178 ms T        D/C/E/F  97  98   0  98  komut  860/ 439  yon   +725 rota   +722 hata   +3  rota 12801 mm
   +2190 ms T        D/C/E/F  96  98   0  98  komut  822/ 477  yon   +725 rota   +722 hata   +3  rota 12794 mm
   +2203 ms T        D/C/E/F  96  98   0  98  komut  782/ 517  yon   +725 rota   +722 hata   +3  rota 12790 mm
   +2213 ms T        D/C/E/F  96  98   2  98  komut  744/ 555  yon   +725 rota   +722 hata   +3  rota 12785 mm
   +2226 ms T        D/C/E/F  97  98   2  99  komut  701/ 598  yon   +724 rota   +722 hata   +2  rota 12779 mm
   +2237 ms T        D/C/E/F  97  98   0  99  komut  678/ 621  yon   +723 rota   +722 hata   +1  rota 12760 mm
   +2250 ms T        D/C/E/F  97  98   1  98  komut  660/ 639  yon   +722 rota   +721 hata   +0  rota 12728 mm
   +2263 ms T        D/C/E/F  97  98   0  99  komut  645/ 654  yon   +720 rota   +721 hata   -1  rota 12672 mm
   +2274 ms T        D/C/E/F  97  98   0  99  komut  653/ 646  yon   +719 rota   +721 hata   -2  rota 12645 mm
   +2286 ms T        D/C/E/F  97  99   0  99  komut  665/ 634  yon   +718 rota   +721 hata   -4  rota 12638 mm
   +2298 ms T        D/C/E/F  97  98   0  99  komut  687/ 612  yon   +717 rota   +721 hata   -5  rota 12632 mm
   +2308 ms T        D/C/E/F  97  98   0  99  komut  701/ 598  yon   +716 rota   +721 hata   -5  rota 12628 mm
   +2320 ms T        D/C/E/F  97  98   0  99  komut  731/ 568  yon   +715 rota   +721 hata   -7  rota 12620 mm
   +2334 ms T        D/C/E/F  97  98  11  99  komut  738/ 561  yon   +714 rota   +721 hata   -7  rota 12614 mm
   +2347 ms T        D/C/E/F  97  98  62  99  komut  654/ 645  yon   +714 rota   +722 hata   -8  rota 12607 mm
   +2359 ms T        D/C/E/F  97  98  99  98  komut  559/ 740  yon   +713 rota   +722 hata   -8  rota 12602 mm
   +2368 ms SAG_BAS  D/C/E/F  96  98  98  29  komut  835/ 302  yon   +713 rota   +722 hata   -9  rota 12597 mm
   +2379 ms SAG      D/C/E/F  97  98  98   1  komut  835/ 302  yon   +713 rota   +722 hata   -9  rota 12592 mm
   +2389 ms SAG      D/C/E/F  97  99  99   1  komut  835/ 302  yon   +712 rota   +722 hata   -9  rota 12587 mm
   +2400 ms SAG      D/C/E/F  97  99  99  17  komut  835/ 302  yon   +712 rota   +722 hata  -10  rota 12578 mm
   +2410 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +712 rota   +722 hata  -10  rota 12573 mm
   +2420 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +711 rota   +722 hata  -10  rota 12569 mm
   +2431 ms SAG      D/C/E/F  98  99  99  99  komut  835/ 302  yon   +710 rota   +722 hata  -11  rota 12562 mm
   +2442 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +710 rota   +721 hata  -11  rota 12556 mm
   +2452 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +709 rota   +720 hata  -11  rota 12551 mm
   +2463 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +708 rota   +719 hata  -11  rota 12546 mm
   +2473 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +707 rota   +716 hata   -9  rota 12541 mm
   +2500 ms SAG      D/C/E/F  97  99  98  99  komut  835/ 302  yon   +706 rota   +710 hata   -4  rota 12534 mm
   +2512 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +702 rota   +702 hata   -1  rota 12528 mm
   +2522 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +700 rota   +702 hata   -2  rota 12528 mm
   +2532 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +698 rota   +702 hata   -4  rota 12528 mm
   +2543 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +696 rota   +702 hata   -6  rota 12528 mm
   +2553 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +694 rota   +694 hata   -1  rota 12523 mm
   +2563 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +692 rota   +689 hata   +2  rota 12520 mm
   +2573 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +689 rota   +690 hata   -0  rota 12520 mm
   +2585 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +686 rota   +690 hata   -3  rota 12520 mm
   +2595 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +684 rota   +690 hata   -6  rota 12520 mm
   +2605 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +682 rota   +686 hata   -5  rota 12518 mm
   +2616 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +679 rota   +679 hata   +0  rota 12514 mm
   +2628 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +676 rota   +675 hata   +0  rota 12512 mm
   +2638 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +673 rota   +675 hata   -2  rota 12512 mm
   +2650 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +670 rota   +675 hata   -5  rota 12512 mm
   +2660 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +667 rota   +668 hata   -1  rota 12508 mm
   +2670 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +665 rota   +661 hata   +4  rota 12504 mm
   +2681 ms SAG      D/C/E/F  98  98  99  99  komut  835/ 302  yon   +662 rota   +661 hata   +1  rota 12504 mm
   +2692 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +659 rota   +661 hata   -2  rota 12504 mm
   +2704 ms SAG      D/C/E/F  97  98  99  10  komut  835/ 302  yon   +656 rota   +660 hata   -4  rota 12504 mm
   +2714 ms SAG      D/C/E/F  97  98  99   0  komut  835/ 302  yon   +654 rota   +656 hata   -2  rota 12501 mm
   +2726 ms SAG      D/C/E/F  97  98  99   6  komut  835/ 302  yon   +651 rota   +648 hata   +3  rota 12496 mm
   +2736 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +648 rota   +648 hata   +0  rota 12496 mm
   +2746 ms SAG      D/C/E/F  98  99  99  99  komut  835/ 302  yon   +646 rota   +644 hata   +2  rota 12492 mm
   +2756 ms SAG      D/C/E/F  97  99  99  99  komut  835/ 302  yon   +644 rota   +640 hata   +4  rota 12488 mm
   +2764 ms SAG      D/C/E/F  98  99  27  99  komut  835/ 302  yon   +642 rota   +638 hata   +4  rota 12486 mm
   +2775 ms SAG_BIT  D/C/E/F  98  99   0  99  komut -474/ 742  yon   +639 rota   +634 hata   +5  rota 12479 mm
   +2786 ms T        D/C/E/F  98  99   4  99  komut -474/ 742  yon   +637 rota   +633 hata   +4  rota 12475 mm
   +2797 ms T        D/C/E/F  98  99 100  99  komut -474/ 742  yon   +634 rota   +632 hata   +2  rota 12471 mm
   +2810 ms T        D/C/E/F  98  99  99  99  komut -474/ 742  yon   +632 rota   +632 hata   +0  rota 12467 mm
   +2820 ms T        D/C/E/F  99  29  99  99  komut -474/ 742  yon   +630 rota   +631 hata   -1  rota 12465 mm
   +2832 ms T        D/C/E/F  99   1  99  99  komut -474/ 742  yon   +628 rota   +630 hata   -2  rota 12463 mm
   +2844 ms T        D/C/E/F  99   1  99  99  komut -474/ 742  yon   +627 rota   +629 hata   -2  rota 12461 mm
   +2854 ms T        D/C/E/F  99   0  99  99  komut  454/ 689  yon   +627 rota   +630 hata   -2  rota 12458 mm
   +2864 ms T        D/C/E/F  99   0  99  99  komut  590/ 613  yon   +628 rota   +630 hata   -2  rota 12452 mm
   +2875 ms T        D/C/E/F  99   0  99  99  komut  740/ 523  yon   +629 rota   +631 hata   -1  rota 12436 mm
   +2885 ms T        D/C/E/F  99   0 100  99  komut  843/ 456  yon   +631 rota   +630 hata   +1  rota 12412 mm
   +2899 ms T        D/C/E/F 100  63  97 100  komut  950/ 350  yon   +634 rota   +631 hata   +3  rota 12392 mm
   +2911 ms T        D/C/E/F 100  85  50 100  komut  950/ 350  yon   +638 rota   +631 hata   +7  rota 12387 mm
   +2924 ms T        D/C/E/F  99 100   0 100  komut  950/ 350  yon   +641 rota   +632 hata  +10  rota 12382 mm
   +2936 ms T        D/C/E/F  98  99   6  99  komut  950/ 350  yon   +644 rota   +631 hata  +13  rota 12374 mm
   +2949 ms T        D/C/E/F  97  98  99  99  komut  929/ 370  yon   +647 rota   +632 hata  +16  rota 12369 mm
   +2960 ms T        D/C/E/F  97  98  99  56  komut  974/ 325  yon   +650 rota   +631 hata  +19  rota 12360 mm
   +2965 ms SAG_BAS  D/C/E/F  97  98  99   1  komut  835/ 302  yon   +650 rota   +631 hata  +19  rota 12360 mm
   +2977 ms SAG      D/C/E/F  97  98  99   0  komut  835/ 302  yon   +653 rota   +632 hata  +21  rota 12352 mm
   +2988 ms SAG      D/C/E/F  97  98  99  51  komut  835/ 302  yon   +654 rota   +632 hata  +22  rota 12348 mm
   +2998 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +655 rota   +632 hata  +24  rota 12343 mm
   +3008 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +656 rota   +632 hata  +25  rota 12338 mm
   +3018 ms SAG      D/C/E/F  96  97  98  98  komut  835/ 302  yon   +657 rota   +632 hata  +25  rota 12334 mm
   +3028 ms SAG      D/C/E/F  96  98  98  99  komut  835/ 302  yon   +658 rota   +632 hata  +26  rota 12329 mm
   +3039 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +658 rota   +632 hata  +26  rota 12325 mm
   +3051 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +658 rota   +632 hata  +26  rota 12319 mm
   +3061 ms SAG      D/C/E/F  97  98  98  99  komut  835/ 302  yon   +657 rota   +632 hata  +25  rota 12314 mm
   +3071 ms SAG      D/C/E/F  97  98  98  98  komut  835/ 302  yon   +657 rota   +632 hata  +25  rota 12310 mm
   +3084 ms SAG      D/C/E/F  97  98  98  98  komut  835/ 302  yon   +656 rota   +632 hata  +24  rota 12306 mm
   +3096 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +654 rota   +632 hata  +22  rota 12300 mm
   +3107 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +652 rota   +632 hata  +21  rota 12296 mm
   +3119 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +651 rota   +632 hata  +19  rota 12292 mm
   +3130 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +649 rota   +632 hata  +17  rota 12288 mm
   +3140 ms SAG      D/C/E/F  97  98  99  99  komut  835/ 302  yon   +647 rota   +632 hata  +15  rota 12284 mm
   +3151 ms SAG      D/C/E/F  98  99  99  99  komut  835/ 302  yon   +645 rota   +632 hata  +13  rota 12280 mm
   +3161 ms SAG      D/C/E/F  98  99  99  99  komut  835/ 302  yon   +643 rota   +632 hata  +12  rota 12276 mm
   +3173 ms SAG      D/C/E/F  98  99  99  99  komut  835/ 302  yon   +641 rota   +632 hata   +9  rota 12271 mm
   +3184 ms SAG      D/C/E/F  98  98  99  99  komut  835/ 302  yon   +639 rota   +631 hata   +7  rota 12267 mm
   +3195 ms SAG      D/C/E/F  98  99  99  99  komut  835/ 302  yon   +636 rota   +631 hata   +5  rota 12262 mm
   +3206 ms SAG      D/C/E/F  98  99  99  99  komut  835/ 302  yon   +634 rota   +632 hata   +3  rota 12255 mm
   +3216 ms SAG      D/C/E/F  98  99  99  96  komut  835/ 302  yon   +632 rota   +631 hata   +1  rota 12251 mm
   +3226 ms SAG      D/C/E/F  98  99  99  56  komut  835/ 302  yon   +630 rota   +632 hata   -2  rota 12245 mm
   +3237 ms SAG      D/C/E/F  98  99  99   2  komut  835/ 302  yon   +627 rota   +631 hata   -4  rota 12241 mm
   +3248 ms SAG      D/C/E/F  99  99  99   1  komut  835/ 302  yon   +625 rota   +630 hata   -6  rota 12236 mm
   +3259 ms SAG      D/C/E/F  99  99  99   0  komut  835/ 302  yon   +622 rota   +629 hata   -7  rota 12231 mm
   +3270 ms SAG      D/C/E/F  99  99  99   0  komut  835/ 302  yon   +620 rota   +627 hata   -7  rota 12226 mm
   +3281 ms SAG      D/C/E/F  99  99  99   0  komut  835/ 302  yon   +617 rota   +622 hata   -5  rota 12219 mm
   +3292 ms SAG      D/C/E/F  98  99  99   0  komut  835/ 302  yon   +614 rota   +617 hata   -2  rota 12215 mm
   +3302 ms SAG      D/C/E/F  99  99  99   0  komut  835/ 302  yon   +612 rota   +611 hata   +1  rota 12211 mm
   +3313 ms SAG      D/C/E/F  99  99  99   0  komut  835/ 302  yon   +610 rota   +608 hata   +3  rota 12208 mm
   +3323 ms SAG      D/C/E/F  99  99  99   0  komut  835/ 302  yon   +608 rota   +607 hata   +0  rota 12208 mm
   +3348 ms SAG      D/C/E/F  99  99  99   0  komut  835/ 302  yon   +605 rota   +607 hata   -2  rota 12208 mm
   +3358 ms SAG      D/C/E/F  99  99  99   0  komut  835/ 302  yon   +600 rota   +597 hata   +3  rota 12202 mm
   +3368 ms SAG      D/C/E/F  99  99  99   0  komut  835/ 302  yon   +598 rota   +594 hata   +4  rota 12200 mm
   +3379 ms SAG      D/C/E/F  99  99  99   1  komut  835/ 302  yon   +595 rota   +594 hata   +1  rota 12200 mm
   +3389 ms SAG      D/C/E/F  99  99  99  13  komut  835/ 302  yon   +593 rota   +594 hata   -1  rota 12200 mm
   +3399 ms SAG      D/C/E/F  99  99  99  50  komut  835/ 302  yon   +590 rota   +594 hata   -3  rota 12200 mm
   +3409 ms SAG      D/C/E/F  99  99  99  94  komut  835/ 302  yon   +588 rota   +594 hata   -6  rota 12200 mm
   +3420 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +586 rota   +588 hata   -3  rota 12197 mm
   +3430 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +583 rota   +579 hata   +4  rota 12192 mm
   +3440 ms SAG      D/C/E/F  99  98  99  98  komut  835/ 302  yon   +581 rota   +579 hata   +2  rota 12192 mm
   +3451 ms SAG      D/C/E/F  99  98  68  98  komut  835/ 302  yon   +578 rota   +580 hata   -1  rota 12192 mm
   +3456 ms SAG      D/C/E/F  98  98  11  98  komut  835/ 302  yon   +577 rota   +579 hata   -2  rota 12192 mm
   +3466 ms SAG_BIT  D/C/E/F  98  98   0  98  komut -474/ 742  yon   +575 rota   +580 hata   -5  rota 12192 mm
   +3476 ms T        D/C/E/F  99  98   0  98  komut -474/ 742  yon   +572 rota   +579 hata   -7  rota 12192 mm
   +3486 ms T        D/C/E/F  99  99  26  98  komut -474/ 742  yon   +570 rota   +579 hata   -9  rota 12192 mm
   +3496 ms T        D/C/E/F  99  99  98  98  komut -474/ 742  yon   +568 rota   +579 hata  -12  rota 12192 mm
   +3507 ms T        D/C/E/F  99  99  98  98  komut -474/ 742  yon   +566 rota   +579 hata  -13  rota 12192 mm
   +3517 ms T        D/C/E/F  99  99  98  98  komut -474/ 742  yon   +564 rota   +579 hata  -15  rota 12192 mm
   +3527 ms T        D/C/E/F  99  99  98  97  komut -474/ 742  yon   +563 rota   +579 hata  -16  rota 12192 mm
   +3537 ms T        D/C/E/F  99  99  98  97  komut  543/ 600  yon   +562 rota   +579 hata  -16  rota 12192 mm
   +3549 ms T        D/C/E/F  99  99  98  97  komut  679/ 524  yon   +562 rota   +579 hata  -16  rota 12192 mm
   +3561 ms T        D/C/E/F  99  99  98  98  komut  836/ 427  yon   +563 rota   +579 hata  -16  rota 12192 mm
   +3574 ms T        D/C/E/F  99  99  71  98  komut  950/ 350  yon   +565 rota   +579 hata  -14  rota 12192 mm
   +3586 ms T        D/C/E/F 100 100   0  99  komut  950/ 350  yon   +568 rota   +578 hata  -10  rota 12192 mm
   +3598 ms T        D/C/E/F 100  99  30  99  komut  950/ 350  yon   +571 rota   +579 hata   -8  rota 12192 mm
   +3610 ms T        D/C/E/F 100 100 100  99  komut  950/ 350  yon   +574 rota   +580 hata   -6  rota 12192 mm
   +3622 ms SAG_BAS  D/C/E/F 100  99  99  13  komut  835/ 302  yon   +576 rota   +579 hata   -3  rota 12192 mm
   +3633 ms SAG      D/C/E/F  99  99  98  31  komut  835/ 302  yon   +579 rota   +579 hata   -1  rota 12192 mm
   +3644 ms SAG      D/C/E/F  98  98  98  99  komut  835/ 302  yon   +581 rota   +579 hata   +1  rota 12192 mm
   +3654 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +583 rota   +580 hata   +3  rota 12192 mm
   +3664 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +584 rota   +579 hata   +6  rota 12192 mm
   +3675 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +586 rota   +580 hata   +6  rota 12192 mm
   +3686 ms SAG      D/C/E/F  99  99  99  99  komut  835/ 302  yon   +587 rota   +579 hata   +8  rota 12192 mm
   +3696 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +588 rota   +579 hata   +9  rota 12192 mm
   +3706 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +589 rota   +579 hata  +10  rota 12192 mm
   +3717 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +590 rota   +579 hata  +10  rota 12192 mm
   +3728 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +590 rota   +579 hata  +11  rota 12192 mm
   +3739 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +590 rota   +579 hata  +10  rota 12192 mm
   +3749 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +589 rota   +579 hata  +10  rota 12192 mm
   +3759 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +588 rota   +579 hata   +9  rota 12192 mm
   +3769 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +587 rota   +579 hata   +8  rota 12192 mm
   +3781 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +586 rota   +579 hata   +7  rota 12192 mm
   +3793 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +584 rota   +579 hata   +5  rota 12192 mm
   +3803 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +583 rota   +580 hata   +3  rota 12192 mm
   +3813 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +581 rota   +579 hata   +2  rota 12192 mm
   +3824 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +580 rota   +579 hata   +0  rota 12192 mm
   +3834 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +578 rota   +579 hata   -2  rota 12192 mm
   +3846 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +576 rota   +579 hata   -4  rota 12192 mm
   +3856 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +574 rota   +576 hata   -2  rota 12190 mm
   +3866 ms SAG      D/C/E/F  99  98  98  98  komut  835/ 302  yon   +572 rota   +567 hata   +4  rota 12185 mm
   +3878 ms SAG      D/C/E/F  99  98  98  98  komut  835/ 302  yon   +570 rota   +566 hata   +4  rota 12184 mm
   +3888 ms SAG      D/C/E/F  99  98  98  98  komut  835/ 302  yon   +567 rota   +565 hata   +2  rota 12184 mm
   +3898 ms SAG      D/C/E/F  99  98  98  98  komut  835/ 302  yon   +565 rota   +566 hata   -1  rota 12184 mm
   +3908 ms SAG      D/C/E/F  99  98  98  98  komut  835/ 302  yon   +563 rota   +564 hata   -1  rota 12183 mm
   +3919 ms SAG      D/C/E/F  99  98  98  98  komut  835/ 302  yon   +560 rota   +557 hata   +3  rota 12178 mm
   +3929 ms SAG      D/C/E/F  99  98  98  98  komut  835/ 302  yon   +558 rota   +555 hata   +3  rota 12176 mm
   +3939 ms SAG      D/C/E/F  99  99  98  52  komut  835/ 302  yon   +556 rota   +555 hata   +1  rota 12176 mm
   +3950 ms SAG      D/C/E/F  99  99  98   2  komut  835/ 302  yon   +553 rota   +551 hata   +3  rota 12172 mm
   +3961 ms SAG      D/C/E/F  99  99  98  45  komut  835/ 302  yon   +551 rota   +547 hata   +4  rota 12166 mm
   +3972 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +549 rota   +544 hata   +4  rota 12162 mm
   +3983 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +546 rota   +543 hata   +4  rota 12157 mm
   +3993 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +544 rota   +541 hata   +3  rota 12153 mm
   +4003 ms SAG      D/C/E/F  99  99  65  98  komut  835/ 302  yon   +542 rota   +541 hata   +1  rota 12148 mm
   +4013 ms SAG      D/C/E/F  99  99   3  98  komut  835/ 302  yon   +540 rota   +540 hata   -0  rota 12143 mm
   +4015 ms SAG      D/C/E/F  99  99   3  98  komut  835/ 302  yon   +540 rota   +540 hata   -0  rota 12143 mm
   +4026 ms SAG_BIT  D/C/E/F  99  99   0  98  komut -474/ 742  yon   +537 rota   +540 hata   -3  rota 12136 mm
   +4036 ms T        D/C/E/F  99  99  16  97  komut -474/ 742  yon   +535 rota   +540 hata   -5  rota 12133 mm
   +4046 ms T        D/C/E/F  99  99  88  97  komut -474/ 742  yon   +533 rota   +540 hata   -7  rota 12130 mm
   +4056 ms T        D/C/E/F  99  99  99  97  komut -474/ 742  yon   +531 rota   +541 hata  -10  rota 12126 mm
   +4066 ms T        D/C/E/F  99  99  99  97  komut -474/ 742  yon   +529 rota   +540 hata  -11  rota 12124 mm
   +4077 ms T        D/C/E/F  99  99  99  97  komut -474/ 742  yon   +527 rota   +539 hata  -12  rota 12123 mm
   +4088 ms T        D/C/E/F  99  99  99  97  komut -474/ 742  yon   +526 rota   +540 hata  -14  rota 12121 mm
   +4101 ms T        D/C/E/F  99  99  99  97  komut  595/ 548  yon   +526 rota   +540 hata  -14  rota 12118 mm
   +4113 ms T        D/C/E/F  99  99  99  97  komut  754/ 449  yon   +526 rota   +540 hata  -14  rota 12115 mm
   +4125 ms T        D/C/E/F  99  99  96  97  komut  898/ 365  yon   +528 rota   +541 hata  -13  rota 12112 mm
   +4138 ms T        D/C/E/F  99  99   1  98  komut  950/ 350  yon   +530 rota   +541 hata  -10  rota 12105 mm
   +4150 ms T        D/C/E/F  99  99  97  98  komut  950/ 350  yon   +533 rota   +542 hata   -9  rota 12101 mm
   +4158 ms SAG_BAS  D/C/E/F  99  99  97   6  komut  835/ 302  yon   +535 rota   +541 hata   -6  rota 12095 mm
   +4184 ms SAG      D/C/E/F  99  99  99   1  komut  835/ 302  yon   +537 rota   +541 hata   -4  rota 12091 mm
   +4194 ms SAG      D/C/E/F  99  98  98  97  komut  835/ 302  yon   +543 rota   +542 hata   +1  rota 12019 mm
   +4205 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +545 rota   +542 hata   +3  rota 11983 mm
   +4217 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +546 rota   +542 hata   +5  rota 11977 mm
   +4227 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +548 rota   +542 hata   +6  rota 11972 mm
   +4238 ms SAG      D/C/E/F  99  99  98  98  komut  835/ 302  yon   +548 rota   +542 hata   +7  rota 11969 mm
   +4249 ms SAG      D/C/E/F  99  99  97  96  komut  835/ 302  yon   +549 rota   +542 hata   +7  rota 11965 mm
   +4259 ms SAG      D/C/E/F  99  98  97  97  komut  835/ 302  yon   +549 rota   +542 hata   +7  rota 11961 mm
   +4269 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +549 rota   +542 hata   +7  rota 11958 mm
   +4281 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +548 rota   +542 hata   +7  rota 11953 mm
   +4291 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +548 rota   +542 hata   +6  rota 11949 mm
   +4301 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +547 rota   +542 hata   +5  rota 11945 mm
   +4313 ms SAG      D/C/E/F  99  98  98  97  komut  835/ 302  yon   +545 rota   +542 hata   +3  rota 11940 mm
   +4323 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +544 rota   +541 hata   +2  rota 11937 mm
   +4333 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +543 rota   +542 hata   +1  rota 11933 mm
   +4345 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +541 rota   +541 hata   -0  rota 11929 mm
   +4357 ms SAG      D/C/E/F  98  99  98  97  komut  835/ 302  yon   +539 rota   +541 hata   -3  rota 11923 mm
   +4368 ms SAG      D/C/E/F  98  98  98  97  komut  835/ 302  yon   +537 rota   +541 hata   -4  rota 11918 mm
   +4378 ms SAG      D/C/E/F  98  99  99  97  komut  835/ 302  yon   +535 rota   +541 hata   -6  rota 11914 mm
   +4389 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +533 rota   +539 hata   -6  rota 11909 mm
   +4399 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +531 rota   +538 hata   -7  rota 11904 mm
   +4409 ms SAG      D/C/E/F  99  99  99  97  komut  835/ 302  yon   +529 rota   +535 hata   -6  rota 11900 mm
   +4420 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +527 rota   +531 hata   -4  rota 11895 mm
   +4431 ms SAG      D/C/E/F  99  99  99  97  komut  835/ 302  yon   +524 rota   +524 hata   +0  rota 11890 mm
   +4442 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +522 rota   +522 hata   +0  rota 11888 mm
   +4453 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +520 rota   +522 hata   -2  rota 11888 mm
   +4464 ms SAG      D/C/E/F  99  99  99  97  komut  835/ 302  yon   +517 rota   +522 hata   -5  rota 11888 mm
   +4474 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +515 rota   +520 hata   -5  rota 11887 mm
   +4485 ms SAG      D/C/E/F  99  99  98  97  komut  835/ 302  yon   +512 rota   +510 hata   +2  rota 11881 mm
   +4495 ms SAG      D/C/E/F  99  99  99  97  komut  835/ 302  yon   +510 rota   +509 hata   +1  rota 11880 mm
   +4506 ms SAG      D/C/E/F  99  99  99  98  komut  835/ 302  yon   +507 rota   +509 hata   -1  rota 11880 mm
   +4516 ms SAG      D/C/E/F  99  99  99  97  komut  835/ 302  yon   +505 rota   +509 hata   -4  rota 11880 mm
   +4528 ms SAG      D/C/E/F  98  99  98  97  komut  835/ 302  yon   +503 rota   +502 hata   +1  rota 11876 mm
   +4538 ms SAG      D/C/E/F  98  98  98  97  komut  835/ 302  yon   +500 rota   +494 hata   +6  rota 11872 mm
   +4548 ms SAG      D/C/E/F  98  98  98  97  komut  835/ 302  yon   +498 rota   +495 hata   +4  rota 11872 mm
   +4558 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +496 rota   +494 hata   +1  rota 11872 mm
   +4568 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +494 rota   +495 hata   -1  rota 11872 mm
   +4578 ms SAG      D/C/E/F  98  98  98  97  komut  835/ 302  yon   +491 rota   +494 hata   -3  rota 11872 mm
   +4590 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +489 rota   +493 hata   -4  rota 11871 mm
   +4600 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +486 rota   +484 hata   +2  rota 11866 mm
   +4610 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +484 rota   +480 hata   +4  rota 11864 mm
   +4621 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +482 rota   +480 hata   +1  rota 11864 mm
   +4632 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +479 rota   +481 hata   -2  rota 11864 mm
   +4643 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +477 rota   +478 hata   -2  rota 11863 mm
   +4653 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +474 rota   +469 hata   +5  rota 11857 mm
   +4663 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +472 rota   +468 hata   +4  rota 11856 mm
   +4673 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +470 rota   +468 hata   +2  rota 11856 mm
   +4684 ms SAG      D/C/E/F  98  98  97  98  komut  835/ 302  yon   +467 rota   +468 hata   -1  rota 11856 mm
   +4694 ms SAG      D/C/E/F  98  98  98  30  komut  835/ 302  yon   +464 rota   +465 hata   -0  rota 11853 mm
   +4704 ms SAG      D/C/E/F  98  98  98   2  komut  835/ 302  yon   +462 rota   +461 hata   +2  rota 11849 mm
   +4714 ms SAG      D/C/E/F  98  98  98  10  komut  835/ 302  yon   +460 rota   +456 hata   +3  rota 11843 mm
   +4724 ms SAG      D/C/E/F  98  98  98  99  komut  835/ 302  yon   +458 rota   +454 hata   +4  rota 11838 mm
   +4734 ms SAG      D/C/E/F  98  98  98  98  komut  835/ 302  yon   +455 rota   +452 hata   +3  rota 11833 mm
   +4745 ms SAG      D/C/E/F  98  98  92  98  komut  835/ 302  yon   +453 rota   +451 hata   +2  rota 11829 mm
   +4756 ms SAG      D/C/E/F  98  98   0  98  komut  835/ 302  yon   +450 rota   +451 hata   -1  rota 11824 mm
   +4758 ms SAG      D/C/E/F  98  98   0  98  komut  835/ 302  yon   +450 rota   +451 hata   -1  rota 11824 mm
   +4768 ms SAG_BIT  D/C/E/F  98  98   3  98  komut -474/ 742  yon   +447 rota   +450 hata   -3  rota 11817 mm
   +4778 ms T        D/C/E/F  97  98  99  98  komut -474/ 742  yon   +445 rota   +450 hata   -5  rota 11813 mm
   +4788 ms T        D/C/E/F  97  98  98  97  komut -474/ 742  yon   +443 rota   +450 hata   -7  rota 11809 mm
   +4798 ms T        D/C/E/F  98  96  98  98  komut -474/ 742  yon   +440 rota   +451 hata  -11  rota 11803 mm
   +4808 ms T        D/C/E/F  98   2  98  98  komut -474/ 742  yon   +438 rota   +450 hata  -12  rota 11801 mm
   +4818 ms T        D/C/E/F  98   8  98  98  komut -474/ 742  yon   +437 rota   +450 hata  -13  rota 11799 mm
   +4828 ms T        D/C/E/F  97  99  97  97  komut -474/ 742  yon   +436 rota   +449 hata  -13  rota 11797 mm
   +4838 ms T        D/C/E/F  97  98  97  97  komut  536/ 607  yon   +436 rota   +449 hata  -14  rota 11796 mm
   +4848 ms T        D/C/E/F  98  98  97  97  komut  646/ 557  yon   +436 rota   +450 hata  -14  rota 11794 mm
   +4861 ms T        D/C/E/F  98  98  97  97  komut  746/ 517  yon   +436 rota   +450 hata  -14  rota 11790 mm
   +4873 ms T        D/C/E/F  98  98  97  97  komut  802/ 497  yon   +437 rota   +451 hata  -14  rota 11786 mm
   +4883 ms T        D/C/E/F  98  85  98  98  komut  769/ 530  yon   +438 rota   +451 hata  -13  rota 11782 mm
   +4894 ms T        D/C/E/F  99  12  99  98  komut  568/ 731  yon   +439 rota   +451 hata  -12  rota 11776 mm
   +4907 ms T        D/C/E/F  99   0  99  99  komut  530/ 769  yon   +440 rota   +451 hata  -11  rota 11772 mm
   +4920 ms T        D/C/E/F  99   0  98 100  komut  479/ 820  yon   +440 rota   +451 hata  -11  rota 11767 mm
   +4932 ms T        D/C/E/F 100   4  99  99  komut  415/ 884  yon   +440 rota   +451 hata  -11  rota 11762 mm
   +4943 ms T        D/C/E/F  99  67  99  99  komut  543/ 756  yon   +440 rota   +451 hata  -12  rota 11757 mm
   +4956 ms T        D/C/E/F  98  99  97  97  komut  541/ 758  yon   +439 rota   +451 hata  -12  rota 11751 mm
   +4966 ms T        D/C/E/F  97  97  96  96  komut  516/ 783  yon   +438 rota   +451 hata  -13  rota 11746 mm
   +4979 ms T        D/C/E/F  97  96  96  96  komut  535/ 764  yon   +437 rota   +451 hata  -14  rota 11740 mm
   +4991 ms T        D/C/E/F  97  97  96  96  komut  522/ 777  yon   +436 rota   +451 hata  -15  rota 11733 mm
   +5004 ms T        D/C/E/F  81  97  97  97  komut  554/ 745  yon   +435 rota   +451 hata  -16  rota 11726 mm
   +5009 ms SOL_BAS  D/C/E/F  26  97  97  97  komut  302/ 835  yon   +435 rota   +451 hata  -17  rota 11724 mm
   +5019 ms SOL      D/C/E/F   3  96  96  96  komut  302/ 835  yon   +434 rota   +451 hata  -17  rota 11719 mm
   +5039 ms SOL      D/C/E/F   1  96  96  96  komut  302/ 835  yon   +434 rota   +451 hata  -17  rota 11718 mm
   +5049 ms SOL      D/C/E/F  10  96  96  96  komut  302/ 835  yon   +433 rota   +451 hata  -18  rota 11704 mm
   +5060 ms SOL      D/C/E/F  49  96  96  97  komut  302/ 835  yon   +433 rota   +451 hata  -18  rota 11700 mm
   +5071 ms SOL      D/C/E/F  60  96  97  97  komut  302/ 835  yon   +433 rota   +451 hata  -18  rota 11695 mm
   +5081 ms SOL      D/C/E/F  60  96  97  97  komut  302/ 835  yon   +433 rota   +451 hata  -18  rota 11691 mm
   +5092 ms SOL      D/C/E/F  44  97  97  97  komut  302/ 835  yon   +433 rota   +451 hata  -18  rota 11685 mm
   +5103 ms SOL      D/C/E/F  12  97  97  97  komut  302/ 835  yon   +434 rota   +451 hata  -17  rota 11680 mm
   +5113 ms SOL      D/C/E/F   0  98  98  98  komut  302/ 835  yon   +435 rota   +451 hata  -16  rota 11675 mm
   +5123 ms SOL      D/C/E/F   0  70  99  54  komut  302/ 835  yon   +435 rota   +451 hata  -16  rota 11672 mm
   +5133 ms SOL      D/C/E/F   0  32  26  58  komut  302/ 835  yon   +436 rota   +451 hata  -15  rota 11666 mm
   +5144 ms SOL      D/C/E/F   0  35  30  56  komut  302/ 835  yon   +437 rota   +451 hata  -14  rota 11659 mm
   +5155 ms SOL      D/C/E/F  32  37  31  32  komut  302/ 835  yon   +438 rota   +451 hata  -14  rota 11654 mm
   +5166 ms SOL      D/C/E/F  58  49  35  33  komut  302/ 835  yon   +438 rota   +451 hata  -13  rota 11647 mm
   +5178 ms SOL      D/C/E/F  93  63  40  35  komut  302/ 835  yon   +438 rota   +451 hata  -13  rota 11640 mm
   +5189 ms SOL      D/C/E/F 100  75  48  44  komut  302/ 835  yon   +439 rota   +451 hata  -13  rota 11632 mm
   +5199 ms SOL      D/C/E/F  98  87  56  50  komut  302/ 835  yon   +439 rota   +451 hata  -12  rota 11627 mm
   +5209 ms SOL      D/C/E/F  95  96  65  61  komut  302/ 835  yon   +440 rota   +451 hata  -12  rota 11622 mm
   +5219 ms SOL      D/C/E/F  80  99  78  84  komut  302/ 835  yon   +440 rota   +451 hata  -11  rota 11617 mm
   +5229 ms SOL      D/C/E/F  68 100  96  98  komut  302/ 835  yon   +441 rota   +451 hata  -11  rota 11613 mm
   +5241 ms SOL      D/C/E/F  60 100 100 100  komut  302/ 835  yon   +442 rota   +451 hata  -10  rota 11608 mm
   +5252 ms SOL      D/C/E/F  59  60  99 100  komut  302/ 835  yon   +443 rota   +451 hata   -8  rota 11602 mm
   +5263 ms SOL      D/C/E/F  57   2  99  99  komut  302/ 835  yon   +444 rota   +451 hata   -7  rota 11596 mm
   +5273 ms SOL      D/C/E/F  52   1  98  98  komut  302/ 835  yon   +446 rota   +452 hata   -6  rota 11591 mm
```

## Kavsaklar
- eleman 27 X, 19.3 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 22.6 sn: K algisi VAR, donus [('SOL', 0)], yon degisimi +2 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 32.5 sn: K algisi yok, donus -, yon degisimi +23 -> duz gecti
- eleman 13 X, 29.2 sn: K algisi yok, donus -, yon degisimi -5 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  433 | 32.2 /  8.8 |  9.8 | 2 |  68% | 1
 8 R90C  ->  7 L90C  |  428 |  401 | 30.2 /  9.5 |  9.9 | 3 |  49% | 2
 4 L60S  ->  3 R60S  |  396 |  394 | 44.9 / 13.8 | 11.4 | 2 |  51% | 0
 2 R90S  ->  1 L90S  |  316 |  436 | 13.1 /  3.8 | 14.1 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  482 | 38.6 / 10.9 |  6.1 | 3 |  78% | 1
33 L45S  -> 32 R90S  |  324 |  432 | 31.8 / 11.3 |  5.0 | 3 |  90% | 1
32 R90S  -> 31 L90S  |  316 |  429 | 31.3 / 12.5 |  7.8 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  433 | 23.4 /  8.7 | 13.5 | 2 |  67% | 1
30 R90S  -> 29 L45S  |  324 |  482 | 27.9 /  8.9 |  5.0 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  427 | 28.1 /  8.3 | 14.5 | 0 |  19% | 1
24 L90C  -> 23 X     |  280 |  441 | 24.6 /  8.5 | 15.4 | 2 |  85% | 0
23 X     -> 22 R90C  |  452 |  598 |  1.4 /  0.3 |  0.0 | 1 |  98% | 1
20 L90C  -> 19 L90S  |  540 |  531 | 26.0 /  4.9 |  5.6 | 1 |  98% | 1
19 L90S  -> 18 R90S  |  340 |  420 | 33.6 / 10.5 |  8.4 | 3 |  45% | 2

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.50 | SOL |  +80 |  450 | 10 L90C (-1) | kose | 13/99/99/99
  2.21 | SOL |  +14 |  149 | 10 L90C (+144) | kose | 22/98/98/98
  2.56 | SOL |  +17 |  209 | 10 L90C (+253) | kose | 6/98/97/98
  3.31 | SAG |  -80 |  384 | 9 R90C (-32) | kose | 97/98/6/8
  4.06 | SAG |  -97 |  526 | 8 R90C (-79) | kose | 97/98/98/18
  4.84 | SAG |  -14 |  167 | 8 R90C (+164) | kose | 98/99/99/24
  5.21 | SAG |  -15 |  205 | 8 R90C (+267) | kose | 98/98/99/24
  5.68 | SAG |  -15 |  142 | 7 L90C (-146) | ters_kipirti | 98/98/99/23
  6.13 | SOL |  +86 |  472 | 7 L90C (+0) | kose | 3/99/99/99
  6.81 | SOL |  +21 |  254 | 6 GAP (+31) | duzeltme | 6/99/99/99
  7.54 | SOL |  +20 |  188 | 5 L90C (-87) | kose | 30/99/98/99
  7.87 | SOL |  +75 |  575 | 5 L90C (+32) | kose | 0/99/99/99
  8.64 | SOL |  +51 |  377 | 4 L60S (-78) | kose | 1/83/98/98
  9.19 | SOL |  +25 |  316 | 4 L60S (+116) | kose | 0/98/97/97
  9.96 | SAG |  -50 |  311 | 3 R60S (-18) | kose | 98/98/99/5
 10.48 | SAG |  -17 |  202 | 2 R90S (-138) | kose | 98/98/98/9
 10.78 | SAG |  -66 |  480 | 2 R90S (-68) | kose | 98/72/0/7
 11.72 | SOL |  +73 |  346 | 1 L90S (-57) | kose | 22/3/99/99
 12.45 | SOL |  +22 |  205 | 1 L90S (+207) | kose | 5/97/96/97
 13.33 | SOL | +162 |  812 | 34 L90S (-50) | kose | 5/81/97/96
 14.59 | SAG | -113 |  621 | 32 R90S (-64) | kose | 99/4/99/19
 15.59 | SOL |  +97 |  516 | 31 L90S (-45) | kose | 1/55/82/98
 16.30 | SAG | -110 |  622 | 31 L90S (+195) | TERS | 99/1/99/8
 17.42 | SOL |  +48 |  339 | 29 L45S (-60) | kose | 6/99/99/98
 17.96 | SOL |  +87 |  527 | 28 L90S (-82) | kose | 13/99/98/97
 18.67 | SOL |  +20 |  264 | 28 L90S (+56) | kose | 2/99/98/98
 19.10 | SOL |  +19 |  247 | 28 L90S (+238) | kose | 15/99/99/99
 19.96 | SOL |  +77 |  420 | 26 L90C (-13) | kose | 1/99/99/99
 20.61 | SOL |  +77 |  464 | 25 L90C (-86) | kose | 5/98/98/98
 21.24 | SOL |  +38 |  349 | 25 L90C (+112) | kose | 0/97/97/97
 21.71 | SOL |  +89 |  667 | 24 L90C (-83) | kose | 0/100/98/94
 22.74 | SOL |   +0 |    4 | 23 X (-17) | kavsakta | 7/6/98/42
 23.39 | SAG |  -80 |  384 | 22 R90C (-61) | kose | 99/99/21/0
 24.11 | SOL |  +76 |  411 | 21 L90C (-13) | kose | 3/98/97/97
 24.67 | SOL | +104 |  706 | 20 L90C (-72) | kose | 0/99/99/99
 26.15 | SOL |  +85 |  440 | 19 L90S (-66) | kose | 25/99/99/99
 26.81 | SOL |  +19 |  205 | 19 L90S (+144) | kose | 7/99/99/99
 27.27 | SOL | +120 |  637 | 18 R90S (-93) | TERS | 14/99/99/99
 27.91 | SAG | -110 |  538 | 12 L90S (+176) | TERS | 98/98/17/24
 28.64 | SAG |   +2 |   16 | 12 L90S (-57) | ters_kipirti | 91/76/5/5
 29.01 | SAG |  -15 |  169 | 13 X (+159) | kavsakta | 97/98/98/29
 29.61 | SAG |  -74 |  407 | 14 L90S (+125) | TERS | 96/98/98/29
 30.21 | SAG |  -76 |  501 | 14 L90S (-112) | TERS | 97/98/99/1
 30.87 | SAG |  -39 |  404 | 15 L90S (+40) | TERS | 100/99/99/13
 31.40 | SAG |  -87 |  610 | 15 L90S (-57) | TERS | 99/99/97/6
 32.25 | SOL |  +27 |  444 | 16 L90S (-108) | kose | 26/97/97/97

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 46 tetik, 7 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.50 | Sol | 13 | 99 | Yay | S viraj sonu |
| 2 | 2.21 | Sol | 22 | 98 | Yay | S viraj sonu |
| 3 | 2.56 | Sol | 6 | 98 | Yay | S viraj sonu |
| 4 | 3.31 | Sağ | 8 | 6 | Keskin | S viraj 2 |
| 5 | 4.06 | Sağ | 18 | 98 | Yay | S viraj 1 |
| 6 | 4.84 | Sağ | 24 | 99 | Yay | S viraj 1 |
| 7 | 5.21 | Sağ | 24 | 99 | Yay | S viraj 1 |
| 8 | 5.68 | Sağ | 23 | 99 | Yay | kesikli bölümün alt köşesi |
| 9 | 6.13 | Sol | 3 | 99 | Yay | kesikli bölümün alt köşesi |
| 10 | 6.81 | Sol | 6 | 99 | Yay | kesikli bölüm |
| 11 | 7.54 | Sol | 30 | 99 | Yay | sağ üst yuvarlak köşe |
| 12 | 7.87 | Sol | 0 | 99 | Yay | sağ üst yuvarlak köşe |
| 13 | 8.64 | Sol | 1 | 83 | Yay | çapraz sonu |
| 14 | 9.19 | Sol | 0 | 98 | Yay | çapraz sonu |
| 15 | 9.96 | Sağ | 5 | 99 | Yay | çapraz başlangıcı |
| 16 | 10.48 | Sağ | 9 | 98 | Yay | iç basamak |
| 17 | 10.78 | Sağ | 7 | 0 | Keskin | iç basamak |
| 18 | 11.72 | Sol | 22 | 3 | Keskin | üst kenar sonu köşesi |
| 19 | 12.45 | Sol | 5 | 97 | Yay | üst kenar sonu köşesi |
| 20 | 13.33 | Sol | 5 | 81 | Yay | sol üst köşe (bitişten önce) |
| 21 | 14.59 | Sağ | 19 | 99 | Yay | zikzak 3. köşe |
| 22 | 15.59 | Sol | 1 | 55 | Yay | zikzak 2. köşe |
| 23 | 16.30 | Sağ | 8 | 99 | Yay | zikzak 2. köşe |
| 24 | 17.42 | Sol | 6 | 99 | Yay | zikzak girişi |
| 25 | 17.96 | Sol | 13 | 99 | Yay | sol kenar köşesi |
| 26 | 18.67 | Sol | 2 | 99 | Yay | sol kenar köşesi |
| 27 | 19.10 | Sol | 15 | 99 | Yay | sol kenar köşesi |
| 28 | 19.96 | Sol | 1 | 99 | Yay | yuvarlak kare 3. köşe |
| 29 | 20.61 | Sol | 5 | 98 | Yay | yuvarlak kare 2. köşe |
| 30 | 21.24 | Sol | 0 | 97 | Yay | yuvarlak kare 2. köşe |
| 31 | 21.71 | Sol | 0 | 100 | Yay | yuvarlak kare 1. köşe |
| 32 | 22.74 | Sol | 7 | 6 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 33 | 23.39 | Sağ | 0 | 21 | Keskin | yuvarlak kare girişi |
| 34 | 24.11 | Sol | 3 | 98 | Yay | sol alt yuvarlak köşe 2 |
| 35 | 24.67 | Sol | 0 | 99 | Yay | sol alt yuvarlak köşe |
| 36 | 26.15 | Sol | 25 | 99 | Yay | alt basamak |
| 37 | 26.81 | Sol | 7 | 99 | Yay | alt basamak |
| 38 | 27.27 | Sol | 14 | 99 | Yay | kare çıkışı |
| 39 | 27.91 | Sağ | 24 | 17 | Keskin | sağ kare girişi |
| 40 | 28.64 | Sağ | 5 | 5 | Keskin | sağ kare girişi |
| 41 | 29.01 | Sağ | 29 | 98 | Yay | sağ kare kavşağı (1. geçiş) |
| 42 | 29.61 | Sağ | 29 | 98 | Yay | sağ kare 1. köşe |
| 43 | 30.21 | Sağ | 1 | 99 | Yay | sağ kare 1. köşe |
| 44 | 30.87 | Sağ | 13 | 99 | Yay | sağ kare 2. köşe |
| 45 | 31.40 | Sağ | 6 | 97 | Yay | sağ kare 2. köşe |
| 46 | 32.25 | Sol | 26 | 97 | Yay | sağ kare 3. köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.49 | 1.50 | Sol | 13 | altı | S viraj sonu | 1.50 sn dönüş başladı (okuma 13), 80° / 450 ms |
| 1.54 | 1.54 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.89 | 1.89 | Sol | 68 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.19 | 2.27 | Sol | 11 | altı | S viraj sonu | 2.21 sn dönüş başladı (okuma 22), 14° / 149 ms |
| 2.55 | 2.55 | Sol | 67 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.62 | 2.62 | Sol | 49 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.67 | 2.67 | Sol | 37 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.71 | 2.71 | Sol | 24 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.31 | 3.31 | Sağ | 8 | altı | S viraj 2 | 3.31 sn dönüş başladı (okuma 8), 80° / 384 ms |
| 3.33 | 3.33 | Sağ | 53 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.62 | 3.62 | Sağ | 31 | altı | S viraj 1 | Yeni dönüş yok |
| 4.06 | 4.06 | Sağ | 18 | altı | S viraj 1 | 4.06 sn dönüş başladı (okuma 18), 97° / 526 ms |
| 4.52 | 4.52 | Sağ | 34 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.83 | 4.85 | Sağ | 13 | altı | S viraj 1 | 4.84 sn dönüş başladı (okuma 24), 14° / 167 ms |
| 4.92 | 4.93 | Sağ | 11 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.21 | 5.21 | Sağ | 24 | altı | S viraj 1 | 5.21 sn dönüş başladı (okuma 24), 15° / 205 ms |
| 5.27 | 5.30 | Sağ | 30 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 5.35 | 5.35 | Sağ | 15 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 5.66 | 5.73 | Sağ | 15 | altı | kesikli bölümün alt köşesi | 5.68 sn dönüş başladı (okuma 23), 15° / 142 ms |
| 6.12 | 6.12 | Sol | 51 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.15 | 6.15 | Sol | 27 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.84 | 6.84 | Sol | 30 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 7.53 | 7.56 | Sol | 11 | altı | sağ üst yuvarlak köşe | 7.54 sn dönüş başladı (okuma 30), 20° / 188 ms |
| 7.62 | 7.64 | Sol | 14 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 7.86 | 7.86 | Sol | 72 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 8.37 | 8.37 | Sol | 52 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 8.39 | 8.39 | Sol | 65 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 8.67 | 8.67 | Sol | 48 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 9.19 | 9.19 | Sol | 60 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 9.42 | 9.42 | Sol | 50 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 9.45 | 9.45 | Sol | 15 | altı | çapraz sonu sonrası | Yeni dönüş yok |
| 10.23 | 10.23 | Sağ | 21 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 10.48 | 10.48 | Sağ | 9 | altı | iç basamak | 10.48 sn dönüş başladı (okuma 9), 17° / 202 ms, keskin köşe |
| 10.55 | 10.57 | Sağ | 20 | altı | iç basamak | Yeni dönüş yok |
| 10.63 | 10.63 | Sağ | 25 | altı | iç basamak | Yeni dönüş yok |
| 10.82 | 10.82 | Sağ | 68 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 11.20 | 11.20 | Sağ | 27 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 11.72 | 11.72 | Sol | 22 | altı | üst kenar sonu köşesi | 11.72 sn dönüş başladı (okuma 22), 73° / 346 ms, keskin köşe |
| 12.01 | 12.01 | Sol | 19 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.03 | 12.03 | Sol | 35 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.44 | 12.44 | Sol | 38 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 12.50 | 12.51 | Sol | 14 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 12.56 | 12.56 | Sol | 40 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 12.59 | 12.59 | Sol | 18 | altı | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.74 | 12.75 | Sağ | 57 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 13.35 | 13.35 | Sol | 27 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 14.08 | 14.08 | Sol | 8 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.10 | 14.10 | Sol | 61 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.21 | 14.24 | Sağ | 9 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.59 | 14.59 | Sağ | 19 | altı | zikzak 3. köşe | 14.59 sn dönüş başladı (okuma 19), 113° / 621 ms, keskin köşe |
| 14.61 | 14.61 | Sağ | 24 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 15.14 | 15.14 | Sağ | 38 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 15.16 | 15.16 | Sağ | 31 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 15.29 | 15.30 | Sol | 53 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 15.61 | 15.61 | Sol | 38 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 16.05 | 16.05 | Sol | 37 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 16.30 | 16.30 | Sağ | 8 | altı | zikzak 2. köşe | 16.30 sn dönüş başladı (okuma 8), 110° / 622 ms, keskin köşe |
| 16.34 | 16.34 | Sağ | 28 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 16.89 | 16.89 | Sağ | 47 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 17.45 | 17.45 | Sol | 62 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 17.68 | 17.68 | Sol | 28 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 17.71 | 17.71 | Sol | 56 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 17.96 | 17.96 | Sol | 13 | altı | sol kenar köşesi | 17.96 sn dönüş başladı (okuma 13), 87° / 527 ms, keskin köşe |
| 18.02 | 18.02 | Sol | 36 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 18.05 | 18.07 | Sol | 30 | altı | sol kenar köşesi | Yeni dönüş yok |
| 18.13 | 18.14 | Sol | 12 | altı | sol kenar köşesi | Yeni dönüş yok |
| 18.19 | 18.20 | Sol | 15 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 18.39 | 18.40 | Sol | 8 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.43 | 18.43 | Sol | 55 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.66 | 18.66 | Sol | 43 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.68 | 18.68 | Sol | 30 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.92 | 18.92 | Sağ | 37 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 18.92 | 18.92 | Sol | 55 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 18.94 | 18.94 | Sağ | 48 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 19.10 | 19.10 | Sol | 15 | altı | sol kenar köşesi | 19.10 sn dönüş başladı (okuma 15), 19° / 247 ms, keskin köşe |
| 19.13 | 19.13 | Sol | 28 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 19.25 | 19.25 | Sol | 28 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.29 | 19.29 | Sol | 14 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.95 | 19.95 | Sol | 62 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 20.33 | 20.33 | Sol | 33 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 20.65 | 20.66 | Sol | 13 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 20.91 | 20.92 | Sol | 25 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 21.02 | 21.02 | Sol | 37 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 21.50 | 21.50 | Sol | 32 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 21.53 | 21.53 | Sol | 11 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 22.31 | 22.31 | Sol | 73 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.33 | 22.33 | Sol | 65 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 22.74 | 22.74 | Sağ | 42 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.38 | 23.38 | Sağ | 65 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 23.73 | 23.73 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 24.10 | 24.10 | Sol | 67 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 24.13 | 24.13 | Sol | 61 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 24.43 | 24.43 | Sol | 49 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 24.47 | 24.47 | Sol | 29 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 25.33 | 25.33 | Sol | 27 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 25.65 | 25.69 | Sol | 50 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 25.91 | 25.93 | Sol | 64 | üstü veya eşit | sol alt yuvarlak köşe ile alt basamak arası | Yeni dönüş yok |
| 26.12 | 26.18 | Sol | 13 | altı | alt basamak | 26.15 sn dönüş başladı (okuma 25), 85° / 440 ms, keskin köşe |
| 26.55 | 26.55 | Sol | 62 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 26.80 | 26.80 | Sol | 59 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 26.85 | 26.85 | Sol | 17 | altı | alt basamak sonrası | Yeni dönüş yok |
| 26.91 | 26.91 | Sol | 29 | altı | alt basamak sonrası | Yeni dönüş yok |
| 26.95 | 26.95 | Sol | 12 | altı | alt basamak sonrası | Yeni dönüş yok |
| 27.27 | 27.27 | Sol | 14 | altı | kare çıkışı | 27.27 sn dönüş başladı (okuma 14), 120° / 637 ms, keskin köşe |
| 27.31 | 27.31 | Sol | 22 | altı | kare çıkışı | Yeni dönüş yok |
| 27.32 | 27.32 | Sağ | 67 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 27.35 | 27.35 | Sağ | 29 | altı | kare çıkışı | Yeni dönüş yok |
| 27.88 | 27.88 | Sağ | 65 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 27.91 | 27.91 | Sağ | 24 | altı | sağ kare girişi | 27.91 sn dönüş başladı (okuma 24), 110° / 538 ms, keskin köşe |
| 28.41 | 28.41 | Sağ | 20 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 28.55 | 28.55 | Sol | 27 | altı | sağ kare girişi | Yeni dönüş yok |
| 28.66 | 28.67 | Sol | 25 | altı | sağ kare girişi | Kavşak |
| 28.67 | 28.67 | Sağ | 12 | altı | sağ kare girişi | Kavşak |
| 28.72 | 28.72 | Sol | 43 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 29.00 | 29.03 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) | 29.01 sn dönüş başladı (okuma 29), 15° / 169 ms |
| 29.08 | 29.11 | Sağ | 8 | altı | sağ kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 29.61 | 29.61 | Sağ | 29 | altı | sağ kare 1. köşe | 29.61 sn dönüş başladı (okuma 29), 74° / 407 ms, keskin köşe |
| 29.64 | 29.64 | Sağ | 17 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 29.95 | 29.95 | Sağ | 10 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 30.20 | 30.20 | Sağ | 56 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 30.23 | 30.23 | Sağ | 51 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 30.47 | 30.47 | Sağ | 56 | üstü veya eşit | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 30.63 | 30.64 | Sağ | 13 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 30.87 | 30.88 | Sağ | 13 | altı | sağ kare 2. köşe | 30.87 sn dönüş başladı (okuma 13), 39° / 404 ms, keskin köşe |
| 31.18 | 31.18 | Sağ | 52 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 31.20 | 31.20 | Sağ | 45 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 31.94 | 31.94 | Sağ | 30 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 31.96 | 31.96 | Sağ | 10 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 32.25 | 32.25 | Sol | 26 | altı | sağ kare 3. köşe | 32.25 sn dönüş başladı (okuma 26), 27° / 444 ms, keskin köşe |
| 32.29 | 32.35 | Sol | 10 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 32.37 | 32.45 | Sağ | 32 | altı | sağ kare kavşağı (2. geçiş) sonrası | Yeni dönüş yok |
| 32.40 | 32.41 | Sol | 32 | altı | sağ kare kavşağı (2. geçiş) sonrası | Yeni dönüş yok |
| 32.47 | 32.60 | Sol | 8 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 32.56 | 32.60 | Sağ | 8 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.5, 9 R90C 3.4, 8 R90C 4.2, 7 L90C 6.1, 6 GAP 6.8, 5 L90C 7.7, 4 L60S 8.8, 3 R60S 10.0, 2 R90S 11.0, 1 L90S 11.8, 34 L90S 13.4, 33 L45S 13.9, 32 R90S 14.8, 31 L90S 15.7, 30 R90S 16.5, 29 L45S 17.6, 28 L90S 18.2, 27 X 19.5, 26 L90C 20.0, 25 L90C 20.8, 24 L90C 21.9, 23 X 22.8, 22 R90C 23.5, 21 L90C 24.1, 20 L90C 24.9, 19 L90S 26.3, 18 R90S 27.5, 17 X 27.9, 16 L90S 27.9, 15 L90S 27.9, 14 L90S 27.9, 13 X 27.9, 12 L90S 27.9

Gorseller:
- docs/analiz/pyb2_yay_065_ccw_kosu2/2026-11-28-pyb2-yay-065-ccw-kosu2_kart.png
- docs/analiz/pyb2_yay_065_ccw_kosu2/2026-11-28-pyb2-yay-065-ccw-kosu2_donusler.png
- docs/analiz/pyb2_yay_065_ccw_kosu2/2026-11-28-pyb2-yay-065-ccw-kosu2_genel.png
- docs/analiz/pyb2_yay_065_ccw_kosu2/2026-11-28-pyb2-yay-065-ccw-kosu2_yon.png
- docs/analiz/pyb2_yay_065_ccw_kosu2/2026-11-28-pyb2-yay-065-ccw-kosu2_olay1.png
- docs/analiz/pyb2_yay_065_ccw_kosu2/2026-11-28-pyb2-yay-065-ccw-kosu2_olay2.png
