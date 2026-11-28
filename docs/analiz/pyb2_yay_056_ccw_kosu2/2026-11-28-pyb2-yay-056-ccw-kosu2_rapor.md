# Kosu analizi: 2026-11-28-pyb2-yay-056-ccw-kosu2

Kaynak: YOGUN bellek kaydi (3335 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 36.8 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-48. Beyaz 98, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 4.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +3 derece (duzeltildi).
TUR SURESI: 35.26 sn.
Son durum: SOL_BIT. Donus 36 (kose 30, duzlukte duzeltme 1, kavsakta 3, ters taraf kipirtisi 1, TERS 1), donuslerde toplam 17.0 sn. Ani teker komut degisimi 47 (1.3/sn).

## Kritik olaylar

### 1. TERS_DONUS  (11.38 - 12.48 sn)
Yer: rota 4480 mm: onceki eleman 2 R90S (100 mm geride), sonraki 1 L90S (216 mm ileride)
- robot SOL dondu (+67 derece, 1102 ms); burada beklenen eleman 2 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 33/99/99/100
- olaydan once cizgi: -132 ms robotun SOLUNDA 10 mm, -120 ms robotun SAGINDA 6 mm, -108 ms robotun SOLUNDA 16 mm, -16 ms robotun SOLUNDA 48 mm, -5 ms robotun SOLUNDA 48 mm
- olaydan onceki 7 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -120 ms T        D/C/E/F 100  14  58  62  komut  560/ 559  yon    -10 rota     -2 hata   -9  rota  4465 mm
    -108 ms T        D/C/E/F  99  62  99 100  komut  387/ 732  yon    -11 rota     -1 hata  -10  rota  4468 mm
     -95 ms T        D/C/E/F  98 100  99 100  komut  508/ 611  yon    -12 rota     -1 hata  -10  rota  4471 mm
     -84 ms T        D/C/E/F  97  99  99  99  komut  479/ 640  yon    -12 rota     -1 hata  -11  rota  4473 mm
     -73 ms T        D/C/E/F  98  99  99 100  komut  492/ 627  yon    -13 rota     -0 hata  -13  rota  4475 mm
     -62 ms T        D/C/E/F  99 100 100 100  komut  418/ 701  yon    -14 rota     -0 hata  -13  rota  4476 mm
     -52 ms T        D/C/E/F  98  99 100 100  komut  449/ 670  yon    -14 rota     -1 hata  -14  rota  4477 mm
     -42 ms T        D/C/E/F  98 100 100 100  komut  417/ 702  yon    -15 rota     -1 hata  -14  rota  4478 mm
     -16 ms T        D/C/E/F  47 100 100 100  komut  333/ 786  yon    -16 rota     -1 hata  -14  rota  4478 mm
      -5 ms T        D/C/E/F  41  99  99 100  komut  311/ 808  yon    -16 rota     -1 hata  -16  rota  4480 mm
      +0 ms SOL_BAS  D/C/E/F  33  99  99 100  komut  280/ 720  yon    -16 rota     -1 hata  -16  rota  4480 mm
     +10 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -1 hata  -16  rota  4481 mm
     +20 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -1 hata  -16  rota  4481 mm
     +30 ms SOL      D/C/E/F  35  98  99  99  komut  280/ 720  yon    -16 rota     -1 hata  -16  rota  4481 mm
     +41 ms SOL      D/C/E/F  34  99  99  99  komut  280/ 720  yon    -16 rota     -1 hata  -16  rota  4482 mm
     +51 ms SOL      D/C/E/F  36  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4483 mm
     +61 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4484 mm
     +71 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4484 mm
     +82 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4485 mm
     +95 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4486 mm
    +105 ms SOL      D/C/E/F  36  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4487 mm
    +115 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4488 mm
    +125 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4488 mm
    +135 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4490 mm
    +146 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4490 mm
    +157 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4491 mm
    +168 ms SOL      D/C/E/F  36  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4492 mm
    +178 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4492 mm
    +189 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4493 mm
    +199 ms SOL      D/C/E/F  36  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4493 mm
    +209 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4495 mm
    +219 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4496 mm
    +229 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4496 mm
    +239 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4497 mm
    +250 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4498 mm
    +260 ms SOL      D/C/E/F  36  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4499 mm
    +270 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4500 mm
    +280 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4501 mm
    +291 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4502 mm
    +301 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4503 mm
    +311 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4504 mm
    +321 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4504 mm
    +331 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4505 mm
    +342 ms SOL      D/C/E/F  36  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4506 mm
    +352 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4506 mm
    +362 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4507 mm
    +372 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4508 mm
    +382 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4508 mm
    +392 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4509 mm
    +402 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4509 mm
    +412 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4509 mm
    +422 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4510 mm
    +432 ms SOL      D/C/E/F  36  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4510 mm
    +443 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4511 mm
    +453 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4512 mm
    +463 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4512 mm
    +473 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4512 mm
    +484 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4513 mm
    +494 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4514 mm
    +504 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     +0 hata  -16  rota  4514 mm
    +514 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4516 mm
    +524 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4516 mm
    +534 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4517 mm
    +544 ms SOL      D/C/E/F  35  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4517 mm
    +554 ms SOL      D/C/E/F  34  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4518 mm
    +565 ms SOL      D/C/E/F  38  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4518 mm
    +575 ms SOL      D/C/E/F  45  99  99  99  komut  280/ 720  yon    -16 rota     -0 hata  -16  rota  4519 mm
    +586 ms SOL      D/C/E/F  56  99  99  99  komut  280/ 720  yon    -15 rota     +0 hata  -16  rota  4519 mm
    +596 ms SOL      D/C/E/F  70  98  98  99  komut  280/ 720  yon    -15 rota     +0 hata  -15  rota  4520 mm
    +606 ms SOL      D/C/E/F  75  98  98  99  komut  280/ 720  yon    -15 rota     +0 hata  -15  rota  4520 mm
    +616 ms SOL      D/C/E/F  84  98  98  99  komut  280/ 720  yon    -15 rota     +0 hata  -15  rota  4521 mm
    +626 ms SOL      D/C/E/F  97  98  98  99  komut  280/ 720  yon    -14 rota     -0 hata  -14  rota  4523 mm
    +636 ms SOL      D/C/E/F  98  98  98  99  komut  280/ 720  yon    -14 rota     -0 hata  -13  rota  4524 mm
    +647 ms SOL      D/C/E/F  97  98  98  99  komut  280/ 720  yon    -13 rota     -0 hata  -13  rota  4525 mm
    +657 ms SOL      D/C/E/F  97  98  99  99  komut  280/ 720  yon    -12 rota     +0 hata  -12  rota  4526 mm
    +667 ms SOL      D/C/E/F  97  65  99  99  komut  280/ 720  yon    -11 rota     +0 hata  -11  rota  4528 mm
    +677 ms SOL      D/C/E/F  97   7  99  99  komut  280/ 720  yon    -10 rota     +0 hata  -10  rota  4530 mm
    +687 ms SOL      D/C/E/F  94   0  99  99  komut  280/ 720  yon     -8 rota     +0 hata   -9  rota  4532 mm
    +698 ms SOL      D/C/E/F  89   1  99  99  komut  280/ 720  yon     -7 rota     +0 hata   -7  rota  4534 mm
    +708 ms SOL      D/C/E/F  90  51  99  99  komut  280/ 720  yon     -6 rota     +0 hata   -6  rota  4536 mm
    +718 ms SOL      D/C/E/F  96  99  99  99  komut  280/ 720  yon     -4 rota     +0 hata   -5  rota  4556 mm
    +728 ms SOL      D/C/E/F  97  99  99  99  komut  280/ 720  yon     -3 rota     +0 hata   -3  rota  4576 mm
    +738 ms SOL      D/C/E/F  97  99  66  99  komut  280/ 720  yon     -1 rota     +0 hata   -2  rota  4596 mm
    +749 ms SOL      D/C/E/F  97  99   1  99  komut  280/ 720  yon     +0 rota     +0 hata   -0  rota  4616 mm
    +759 ms SOL      D/C/E/F  97  99   0  99  komut  280/ 720  yon     +1 rota     +1 hata   +1  rota  4636 mm
    +769 ms SOL      D/C/E/F  97  99   0  99  komut  280/ 720  yon     +2 rota     +1 hata   +2  rota  4656 mm
    +779 ms SOL      D/C/E/F  97  99   8  99  komut  280/ 720  yon     +4 rota     +1 hata   +2  rota  4666 mm
    +790 ms SOL      D/C/E/F  97  99  50  99  komut  280/ 720  yon     +4 rota     +1 hata   +3  rota  4686 mm
    +800 ms SOL      D/C/E/F  97  99  89  99  komut  280/ 720  yon     +6 rota     +2 hata   +4  rota  4697 mm
    +810 ms SOL      D/C/E/F  97  99  99  99  komut  280/ 720  yon     +6 rota     +2 hata   +4  rota  4699 mm
    +820 ms SOL      D/C/E/F  97  99  99  99  komut  280/ 720  yon     +7 rota     +3 hata   +4  rota  4701 mm
    +830 ms SOL      D/C/E/F  97  98  98  99  komut  280/ 720  yon     +8 rota     +4 hata   +4  rota  4703 mm
    +841 ms SOL      D/C/E/F  97  98  99  99  komut  280/ 720  yon    +10 rota     +5 hata   +4  rota  4705 mm
    +851 ms SOL      D/C/E/F  97  98  99  61  komut  280/ 720  yon    +11 rota     +7 hata   +4  rota  4706 mm
    +861 ms SOL      D/C/E/F  97  98  98   7  komut  280/ 720  yon    +12 rota     +9 hata   +4  rota  4709 mm
    +872 ms SOL      D/C/E/F  97  98  94   3  komut  280/ 720  yon    +14 rota    +10 hata   +3  rota  4711 mm
    +884 ms SOL      D/C/E/F  97  98  99  54  komut  280/ 720  yon    +15 rota    +14 hata   +1  rota  4715 mm
    +894 ms SOL      D/C/E/F  97  98  99  99  komut  280/ 720  yon    +17 rota    +18 hata   -1  rota  4718 mm
    +904 ms SOL      D/C/E/F  97  98  98  99  komut  280/ 720  yon    +18 rota    +21 hata   -2  rota  4720 mm
    +915 ms SOL      D/C/E/F  97  98  98  80  komut  280/ 720  yon    +20 rota    +21 hata   -1  rota  4720 mm
    +925 ms SOL      D/C/E/F  97  98  98  25  komut  280/ 720  yon    +22 rota    +21 hata   +1  rota  4720 mm
    +945 ms SOL      D/C/E/F  97  98  98   1  komut  280/ 720  yon    +22 rota    +21 hata   +2  rota  4720 mm
    +957 ms SOL      D/C/E/F  97  98  98   2  komut  280/ 720  yon    +27 rota    +28 hata   -1  rota  4724 mm
    +968 ms SOL      D/C/E/F  97  98  63  37  komut  280/ 720  yon    +29 rota    +35 hata   -6  rota  4728 mm
    +979 ms SOL      D/C/E/F  97  98  29  85  komut  280/ 720  yon    +30 rota    +35 hata   -4  rota  4728 mm
    +989 ms SOL      D/C/E/F  97  98   4  99  komut  280/ 720  yon    +32 rota    +35 hata   -2  rota  4728 mm
   +1000 ms SOL      D/C/E/F  97  98   1  98  komut  280/ 720  yon    +34 rota    +34 hata   -1  rota  4728 mm
   +1010 ms SOL      D/C/E/F  97  98   0  98  komut  280/ 720  yon    +36 rota    +35 hata   +1  rota  4728 mm
   +1020 ms SOL      D/C/E/F  97  98   0  98  komut  280/ 720  yon    +37 rota    +34 hata   +3  rota  4728 mm
   +1030 ms SOL      D/C/E/F  97  98   0  98  komut  280/ 720  yon    +39 rota    +35 hata   +4  rota  4728 mm
   +1041 ms SOL      D/C/E/F  97  98   0  98  komut  280/ 720  yon    +40 rota    +41 hata   -1  rota  4732 mm
   +1051 ms SOL      D/C/E/F  97  98   0  98  komut  280/ 720  yon    +42 rota    +47 hata   -5  rota  4735 mm
   +1061 ms SOL      D/C/E/F  97  98   0  98  komut  280/ 720  yon    +44 rota    +49 hata   -5  rota  4736 mm
   +1071 ms SOL      D/C/E/F  97  98   4  98  komut  280/ 720  yon    +46 rota    +49 hata   -3  rota  4736 mm
   +1081 ms SOL      D/C/E/F  97  98   0  98  komut  280/ 720  yon    +47 rota    +49 hata   -2  rota  4736 mm
   +1089 ms SOL      D/C/E/F  97  97   0  97  komut  280/ 720  yon    +49 rota    +49 hata   -0  rota  4736 mm
   +1102 ms SOL_BIT  D/C/E/F  97  97   0  97  komut  640/   0  yon    +51 rota    +49 hata   +2  rota  4736 mm
   +1112 ms T        D/C/E/F  97  97   0  97  komut  640/   0  yon    +53 rota    +49 hata   +3  rota  4736 mm
   +1122 ms T        D/C/E/F  97  97   0  98  komut  640/   0  yon    +54 rota    +49 hata   +6  rota  4736 mm
   +1135 ms T        D/C/E/F  97  98   0  98  komut  640/   0  yon    +56 rota    +49 hata   +8  rota  4736 mm
   +1145 ms T        D/C/E/F  97  97   0  97  komut  792/ 192  yon    +58 rota    +49 hata   +9  rota  4736 mm
```

## Kavsaklar
- eleman 27 X, 20.2 sn: K algisi yok, donus -, yon degisimi -4 -> duz gecti
- eleman 23 X, 23.3 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +8 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 28.8 sn: K algisi yok, donus [('SAG', -15)], yon degisimi -16 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 32.0 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  479 |  1.7 /  0.5 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  477 |  7.6 /  2.3 |  9.9 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  465 | 13.1 /  4.3 |  4.4 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  108 | 16.4 /  3.6 |  0.0 | 5 |  17% | 1
 1 L90S  -> 34 L90S  |  616 |  468 | 18.5 /  6.1 |  3.1 | 1 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  415 | 20.5 /  4.9 | 10.0 | 1 |  56% | 1
32 R90S  -> 31 L90S  |  316 |  447 | 14.4 /  3.8 |  5.7 | 0 |  66% | 1
31 L90S  -> 30 R90S  |  316 |  410 | 28.8 /  7.4 | 12.0 | 1 |  49% | 1
30 R90S  -> 29 L45S  |  324 |  413 | 18.7 /  4.3 | 20.3 | 1 |  56% | 1
28 L90S  -> 27 X     |  344 |  433 | 21.1 /  6.5 | 10.8 | 1 |  95% | 1
24 L90C  -> 23 X     |  280 |  422 | 13.0 /  5.0 | 11.2 | 1 | 100% | 0
23 X     -> 22 R90C  |  452 |  451 | 29.7 / 11.0 |  3.6 | 1 |  49% | 2
20 L90C  -> 19 L90S  |  540 |  465 | 11.4 /  3.6 |  0.0 | 0 |  98% | 1
19 L90S  -> 18 R90S  |  340 |  436 | 13.3 /  4.5 | 15.9 | 2 | 100% | 0
17 X     -> 16 L90S  |  292 |  474 |  3.7 /  0.9 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  448 | 11.6 /  3.9 | 16.1 | 2 |  80% | 1
13 X     -> 12 L90S  |  388 |  495 |  6.0 /  1.9 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  467 | 13.1 /  3.1 |  7.7 | 2 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  472 | 28.1 /  7.3 |  2.5 | 2 |  80% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  2.22 | SOL |  +80 |  534 | 10 L90C (+0) | kose | 37/99/99/99
  3.89 | SAG |  -87 |  517 | 9 R90C (-34) | kose | 98/98/99/14
  4.66 | SAG |  -80 |  470 | 8 R90C (-44) | kose | 98/98/99/22
  6.29 | SOL |  +98 |  598 | 7 L90C (-47) | kose | 18/99/99/99
  7.92 | SOL |  +77 |  497 | 5 L90C (+11) | kose | 18/99/99/99
  8.62 | SOL |  +48 |  350 | 4 L60S (-64) | kose | 4/99/98/99
  9.67 | SAG |  -44 |  304 | 3 R60S (-58) | kose | 98/98/99/19
 10.51 | SAG |  -94 |  575 | 2 R90S (-20) | kose | 97/97/75/35
 11.38 | SOL |  +67 | 1102 | 2 R90S (+172) | TERS | 33/99/99/100
 12.67 | SOL |  +31 |  261 | 1 L90S (+40) | kose | 2/98/97/97
 13.81 | SOL | +162 |  977 | 34 L90S (-59) | kose | 3/27/97/97
 15.10 | SAG | -123 |  742 | 32 R90S (-121) | kose | 98/98/99/32
 16.21 | SOL | +112 |  718 | 31 L90S (-131) | kose | 7/98/98/97
 17.14 | SAG | -134 |  783 | 30 R90S (-104) | kose | 99/99/2/1
 18.21 | SOL |  +55 |  399 | 29 L45S (-136) | kose | 21/98/97/96
 19.18 | SOL |  +96 |  594 | 28 L90S (-59) | kose | 3/27/98/97
 19.93 | SAG |   -1 |    4 | 28 L90S (+168) | ters_kipirti | 97/4/4/2
 20.83 | SOL |  +78 |  501 | 26 L90C (-30) | kose | 1/99/99/99
 21.61 | SOL |  +86 |  546 | 25 L90C (-63) | kose | 37/98/99/98
 22.46 | SOL |  +87 |  555 | 24 L90C (-56) | kose | 15/98/98/97
 23.41 | SOL |   -0 |   28 | 23 X (-11) | kavsakta | 11/17/99/97
 23.82 | SOL |  +15 |  179 | 23 X (+191) | kavsakta | 34/99/98/97
 24.07 | SAG |  -27 |  189 | 22 R90C (-101) | kose | 99/98/98/2
 24.32 | SAG |  -75 |  539 | 22 R90C (-15) | kose | 99/99/19/28
 25.02 | SOL |  +58 |  308 | 21 L90C (-18) | kose | 1/98/97/97
 25.49 | SOL | +107 |  651 | 20 L90C (-112) | kose | 4/99/99/98
 27.00 | SOL |  +90 |  572 | 19 L90S (-64) | kose | 26/97/99/99
 28.02 | SAG |  -89 |  495 | 18 R90S (-47) | kose | 97/98/5/3
 28.82 | SAG |  -15 |   75 | 17 X (-80) | kavsakta | 97/97/98/2
 29.52 | SOL |  +93 |  573 | 16 L90S (-60) | kose | 1/2/99/99
 30.31 | SOL |  +87 |  536 | 15 L90S (-39) | kose | 0/14/99/99
 31.09 | SOL |  +85 |  477 | 14 L90S (-34) | kose | 34/6/97/97
 31.82 | SOL |   +3 |   39 | 14 L90S (+184) | kose | 32/99/99/97
 32.80 | SOL |  +86 |  505 | 12 L90S (-52) | kose | 2/0/98/98
 34.41 | SOL |  +82 |  501 | 11 L90C (-9) | kose | 1/99/99/99
 36.52 | SOL |   +2 |  306 | - | duzeltme | 29/98/98/98

## Numaralı dış sensör dönüşleri
İlk tur: 35 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 2.22 | Sol | 37 | 99 | Yay | S viraj sonu |
| 2 | 3.89 | Sağ | 14 | 99 | Yay | S viraj 2 |
| 3 | 4.66 | Sağ | 22 | 99 | Yay | S viraj 1 |
| 4 | 6.29 | Sol | 18 | 99 | Yay | kesikli bölümün alt köşesi |
| 5 | 7.92 | Sol | 18 | 99 | Yay | sağ üst yuvarlak köşe |
| 6 | 8.62 | Sol | 4 | 99 | Yay | çapraz sonu |
| 7 | 9.67 | Sağ | 19 | 99 | Yay | çapraz başlangıcı |
| 8 | 10.51 | Sağ | 35 | 75 | Yay | iç basamak |
| 9 | 11.38 | Sol | 33 | 99 | Yay | iç basamak |
| 10 | 12.67 | Sol | 2 | 98 | Yay | üst kenar sonu köşesi |
| 11 | 13.81 | Sol | 3 | 27 | Keskin | sol üst köşe (bitişten önce) |
| 12 | 15.10 | Sağ | 32 | 99 | Yay | zikzak 3. köşe |
| 13 | 16.21 | Sol | 7 | 98 | Yay | zikzak 2. köşe |
| 14 | 17.14 | Sağ | 1 | 2 | Keskin | zikzak 1. köşe |
| 15 | 18.21 | Sol | 21 | 98 | Yay | zikzak girişi |
| 16 | 19.18 | Sol | 3 | 27 | Keskin | sol kenar köşesi |
| 17 | 19.93 | Sağ | 2 | 4 | Keskin | sol kenar köşesi |
| 18 | 20.83 | Sol | 1 | 99 | Yay | yuvarlak kare 3. köşe |
| 19 | 21.61 | Sol | 37 | 98 | Yay | yuvarlak kare 2. köşe |
| 20 | 22.46 | Sol | 15 | 98 | Yay | yuvarlak kare 1. köşe |
| 21 | 23.41 | Sol | 11 | 17 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 23.82 | Sol | 34 | 99 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 23 | 24.07 | Sağ | 2 | 98 | Yay | yuvarlak kare girişi |
| 24 | 24.32 | Sağ | 28 | 19 | Keskin | yuvarlak kare girişi |
| 25 | 25.02 | Sol | 1 | 98 | Yay | sol alt yuvarlak köşe 2 |
| 26 | 25.49 | Sol | 4 | 99 | Yay | sol alt yuvarlak köşe |
| 27 | 27.00 | Sol | 26 | 97 | Yay | alt basamak |
| 28 | 28.02 | Sağ | 3 | 5 | Keskin | kare çıkışı |
| 29 | 28.82 | Sağ | 2 | 98 | Yay | sağ kare kavşağı (2. geçiş) |
| 30 | 29.52 | Sol | 1 | 2 | Keskin | sağ kare 3. köşe |
| 31 | 30.31 | Sol | 0 | 14 | Keskin | sağ kare 2. köşe |
| 32 | 31.09 | Sol | 34 | 6 | Keskin | sağ kare 1. köşe |
| 33 | 31.82 | Sol | 32 | 99 | Yay | sağ kare 1. köşe |
| 34 | 32.80 | Sol | 2 | 0 | Keskin | sağ kare girişi |
| 35 | 34.41 | Sol | 1 | 99 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 2.22 | 2.22 | Sol | 37 | üstü veya eşit | S viraj sonu | 2.22 sn dönüş başladı (okuma 37), 80° / 534 ms |
| 2.27 | 2.28 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.65 | 2.65 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.69 | 2.69 | Sol | 55 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.89 | 3.89 | Sağ | 14 | altı | S viraj 2 | 3.89 sn dönüş başladı (okuma 14), 87° / 517 ms |
| 3.93 | 3.93 | Sağ | 40 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 4.33 | 4.33 | Sağ | 11 | altı | S viraj 1 | Yeni dönüş yok |
| 4.66 | 4.66 | Sağ | 22 | altı | S viraj 1 | 4.66 sn dönüş başladı (okuma 22), 80° / 470 ms |
| 4.71 | 4.71 | Sağ | 48 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 5.03 | 5.03 | Sağ | 73 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.07 | 5.07 | Sağ | 16 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.29 | 6.29 | Sol | 18 | altı | kesikli bölümün alt köşesi | 6.29 sn dönüş başladı (okuma 18), 98° / 598 ms |
| 6.34 | 6.34 | Sol | 56 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 6.96 | 6.96 | Sağ | 10 | altı | kesikli bölüm | Yeni dönüş yok |
| 6.98 | 7.00 | Sağ | 27 | altı | kesikli bölüm | Yeni dönüş yok |
| 7.04 | 7.04 | Sağ | 44 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 7.92 | 7.92 | Sol | 18 | altı | sağ üst yuvarlak köşe | 7.92 sn dönüş başladı (okuma 18), 77° / 497 ms |
| 7.96 | 7.96 | Sol | 52 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 8.32 | 8.32 | Sol | 73 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 8.37 | 8.37 | Sol | 30 | altı | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 8.65 | 8.65 | Sol | 60 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 8.88 | 8.88 | Sol | 70 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.92 | 8.92 | Sol | 60 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 9.67 | 9.67 | Sağ | 19 | altı | çapraz başlangıcı | 9.67 sn dönüş başladı (okuma 19), 44° / 304 ms, keskin köşe |
| 9.72 | 9.73 | Sağ | 20 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 9.88 | 9.89 | Sağ | 10 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.93 | 9.93 | Sağ | 59 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 10.51 | 10.51 | Sağ | 35 | üstü veya eşit | iç basamak | 10.51 sn dönüş başladı (okuma 35), 94° / 575 ms, keskin köşe |
| 10.54 | 10.54 | Sağ | 51 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 11.00 | 11.00 | Sağ | 10 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 11.02 | 11.02 | Sağ | 70 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 11.22 | 11.22 | Sağ | 45 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 11.23 | 11.23 | Sol | 38 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 11.26 | 11.26 | Sağ | 62 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 11.36 | 11.97 | Sol | 33 | altı | iç basamak | 11.38 sn dönüş başladı (okuma 33), 67° / 1102 ms, keskin köşe |
| 12.23 | 12.23 | Sağ | 61 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.26 | 12.26 | Sağ | 54 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.30 | 12.30 | Sağ | 25 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.35 | 12.35 | Sağ | 37 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.69 | 12.69 | Sol | 27 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 12.88 | 12.88 | Sol | 69 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 14.74 | 14.74 | Sol | 23 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.89 | 14.93 | Sağ | 41 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 15.10 | 15.10 | Sağ | 32 | altı | zikzak 3. köşe | 15.10 sn dönüş başladı (okuma 32), 123° / 742 ms, keskin köşe |
| 15.15 | 15.15 | Sağ | 45 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.76 | 15.76 | Sağ | 27 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 17.13 | 17.13 | Sağ | 40 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 17.18 | 17.18 | Sağ | 58 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 17.86 | 17.86 | Sağ | 8 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 17.88 | 17.88 | Sağ | 13 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 18.21 | 18.21 | Sol | 21 | altı | zikzak girişi | 18.21 sn dönüş başladı (okuma 21), 55° / 399 ms, keskin köşe |
| 18.52 | 18.52 | Sol | 35 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 18.56 | 18.57 | Sol | 16 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 19.17 | 19.17 | Sol | 46 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 19.20 | 19.20 | Sol | 55 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 19.69 | 19.69 | Sol | 31 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 19.72 | 19.72 | Sol | 43 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 19.89 | 19.89 | Sağ | 19 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 19.93 | 19.93 | Sağ | 28 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 19.93 | 19.93 | Sol | 11 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 19.95 | 19.95 | Sol | 10 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 21.24 | 21.24 | Sol | 20 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 21.60 | 21.62 | Sol | 10 | altı | yuvarlak kare 2. köşe | 21.61 sn dönüş başladı (okuma 37), 86° / 546 ms |
| 21.68 | 21.68 | Sol | 23 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 22.06 | 22.07 | Sol | 9 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 22.10 | 22.10 | Sol | 64 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 22.44 | 22.46 | Sol | 15 | altı | yuvarlak kare 1. köşe | 22.46 sn dönüş başladı (okuma 15), 87° / 555 ms |
| 22.52 | 22.53 | Sol | 9 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 22.91 | 22.91 | Sol | 31 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.95 | 22.95 | Sol | 15 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.41 | 23.41 | Sol | 11 | altı | yuvarlak kare kavşağı (1. geçiş) | 23.41 sn dönüş başladı (okuma 11), 0° / 28 ms |
| 23.43 | 23.43 | Sağ | 56 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.46 | 23.46 | Sağ | 44 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 23.81 | 23.84 | Sol | 10 | altı | yuvarlak kare kavşağı (1. geçiş) | 23.82 sn dönüş başladı (okuma 34), 15° / 179 ms |
| 23.91 | 23.92 | Sol | 26 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare girişi arası | Yeni dönüş yok |
| 24.13 | 24.13 | Sağ | 8 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 24.20 | 24.21 | Sağ | 9 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 24.32 | 24.32 | Sağ | 28 | altı | yuvarlak kare girişi | 24.32 sn dönüş başladı (okuma 28), 75° / 539 ms |
| 24.37 | 24.37 | Sağ | 41 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 24.78 | 24.78 | Sağ | 32 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 24.80 | 24.80 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 24.94 | 24.94 | Sol | 32 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 25.24 | 25.27 | Sol | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 25.52 | 25.52 | Sol | 41 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 26.05 | 26.05 | Sol | 62 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 26.10 | 26.10 | Sol | 72 | üstü veya eşit | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 27.00 | 27.00 | Sol | 26 | altı | alt basamak | 27.00 sn dönüş başladı (okuma 26), 90° / 572 ms, keskin köşe |
| 27.03 | 27.03 | Sol | 35 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 27.49 | 27.49 | Sol | 33 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 27.52 | 27.52 | Sol | 19 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 28.04 | 28.04 | Sağ | 18 | altı | kare çıkışı | Yeni dönüş yok |
| 28.42 | 28.42 | Sağ | 15 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 28.45 | 28.45 | Sağ | 14 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 28.60 | 28.60 | Sol | 42 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 28.63 | 28.63 | Sağ | 22 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 28.65 | 28.66 | Sol | 27 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 28.66 | 28.66 | Sağ | 53 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 28.74 | 28.74 | Sağ | 13 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 28.79 | 28.79 | Sağ | 14 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 28.84 | 28.84 | Sağ | 27 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 29.52 | 29.52 | Sol | 62 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 29.55 | 29.55 | Sol | 39 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 30.01 | 30.01 | Sol | 23 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 30.04 | 30.04 | Sol | 57 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 30.76 | 30.76 | Sol | 48 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 30.79 | 30.79 | Sol | 71 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 31.09 | 31.09 | Sol | 34 | altı | sağ kare 1. köşe | 31.09 sn dönüş başladı (okuma 34), 85° / 477 ms, keskin köşe |
| 31.12 | 31.12 | Sol | 12 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 31.47 | 31.47 | Sol | 38 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 31.51 | 31.51 | Sol | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 31.82 | 31.82 | Sol | 32 | altı | sağ kare 1. köşe | 31.82 sn dönüş başladı (okuma 32), 3° / 39 ms, keskin köşe |
| 31.86 | 31.86 | Sol | 21 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 31.86 | 31.86 | Sağ | 27 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 32.82 | 32.82 | Sol | 18 | altı | sağ kare girişi | Yeni dönüş yok |
| 33.22 | 33.22 | Sol | 52 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 33.25 | 33.25 | Sol | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 34.43 | 34.43 | Sol | 21 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 34.81 | 34.81 | Sol | 9 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 34.84 | 34.84 | Sol | 25 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 36.52 | 36.52 | Sol | 29 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 36.52 sn dönüş başladı (okuma 29), 2° / 306 ms |
| 36.55 | 36.55 | Sol | 54 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 36.66 | 36.70 | Sağ | 13 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 36.66 | 36.71 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 2.2, 9 R90C 4.0, 8 R90C 4.8, 7 L90C 6.4, 6 GAP 7.1, 5 L90C 7.9, 4 L60S 8.8, 3 R60S 9.8, 2 R90S 10.6, 1 L90S 12.2, 34 L90S 13.9, 33 L45S 14.4, 32 R90S 15.4, 31 L90S 16.4, 30 R90S 17.4, 29 L45S 18.5, 28 L90S 19.3, 27 X 20.4, 26 L90C 20.9, 25 L90C 21.7, 24 L90C 22.6, 23 X 23.4, 22 R90C 24.4, 21 L90C 25.0, 20 L90C 25.7, 19 L90S 27.1, 18 R90S 28.1, 17 X 29.0, 16 L90S 29.7, 15 L90S 30.4, 14 L90S 31.2, 13 X 32.1, 12 L90S 32.9, 11 L90C 34.4

Gorseller:
- docs/analiz/pyb2_yay_056_ccw_kosu2/2026-11-28-pyb2-yay-056-ccw-kosu2_kart.png
- docs/analiz/pyb2_yay_056_ccw_kosu2/2026-11-28-pyb2-yay-056-ccw-kosu2_donusler.png
- docs/analiz/pyb2_yay_056_ccw_kosu2/2026-11-28-pyb2-yay-056-ccw-kosu2_genel.png
- docs/analiz/pyb2_yay_056_ccw_kosu2/2026-11-28-pyb2-yay-056-ccw-kosu2_yon.png
- docs/analiz/pyb2_yay_056_ccw_kosu2/2026-11-28-pyb2-yay-056-ccw-kosu2_olay1.png
