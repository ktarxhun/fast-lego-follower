# Bogazici 4 "Temiz Roket" (1.40x Disli) Parca Listesi ve Yapim Kilavuzu

- **3D Model Dosyasi:** [bogazici4_temiz_roket.mpd](file:///home/kuzey/Projeler/fast-lego-follower/docs/tasarim/bogazici4_temiz_roket.mpd)
- **Uretici ve Dogrulama Scriptleri:** [bogazici4_uret.py](file:///home/kuzey/Projeler/fast-lego-follower/scripts/bogazici4_uret.py) | [cad_dogrula.py](file:///home/kuzey/Projeler/fast-lego-follower/scripts/cad_dogrula.py)
- **Parca Uyumlulugu:** %100 resmi LEGO Education SPIKE Prime (`45678` + `45680` Ek Seti) envanterinden dogrulandi. **Sifir yarim burc (`4265c` yok).**
- **Mekanik Denetim Sonucu (`cad_dogrula.py`):** **0 hata**, **0 carpisma**, **0 bosta/hayalet pin**, **0 tasan aks**, **1 tek rijit govde**.

## Dogrulanmis Fiziksel Ozellikler ve Yarisma Kurali Kontrolu

| Ozellik | Deger | Fibonacci LLF Siniri / Hedef |
|---|---|---|
| Toplam parca sayisi | **100 parca** (22 farkli tur, 7 yapim adimi) | Eski 154 parcadan %35 daha sade |
| Boyutlar (G x Y x U) | **152.0 x 95.9 x 223.6 mm** | <= 250 x 250 x 250 mm (UYGUN) |
| Toplam agirlik | **621.8 g** (eski 673 g'dan 51 g hafif!) | <= 1000 g (Esitlikte hafif robot kazanir) |
| Disli orani | **1.40x** (28T `46372` -> 20T `32269`, tam 3.000 stud = 60 LDU) | Cift yatakli, sifir dis atlama |
| Tekerlekler ve iz | **2x 88 mm SPIKE teker**, iz genisligi **128.0 mm** | Teker-sasi arasi 5.0 mm temiz bosluk |
| Agirlik merkezi (CoM) | `X = 0.00 mm`, yukseklik `50.8 mm`, aks gerisi `-22.1 mm` | Tam simetrik |
| Agirlik dagilimi | **%76.9 tahrik tekerleri** / **%23.1 tek arka celik bilye** | Yuksek tutunma, sifir patinaj |
| Fren burun dalisi esigi | **`4.28 m/s^2`** | >= 4.0 m/s^2 (Devrilmez) |
| Zemin duzey farki | Teker vs arka celik bilye **`+0.51 mm`** | <= 0.6 mm (Tam terazi) |
| On sensor dizilimi | **4x tek duz hizada**, aksa **`+104.0 mm`** onde, **`+-16 / +-40 mm`** (ortada 1 stud 3L kiris) | Yerden yukseklik **`8.31 mm`**, %100 pinli |
| Port ve kablo erisimi | 6 Hub portu (`A-F`), USB-C, 4 sensor ve 2 motor kablosu **%100 acik** | Sifir sikisma |

## Port ve Kablo Baglanti Semasi

| Hub Portu | Baglanan Eleman | Konum |
|---|---|---|
| **Port A** | Sol Ic Renk Sensoru (`L1`) | `-16 mm`, `+104 mm` |
| **Port B** | Sag Ic Renk Sensoru (`R1`) | `+16 mm`, `+104 mm` |
| **Port C** | Sol Dis Renk Sensoru (`L2`) | `-40 mm`, `+104 mm` |
| **Port D** | Sag Dis Renk Sensoru (`R2`) | `+40 mm`, `+104 mm` |
| **Port E** | Sol Buyuk Motor (`54675`) | Sol tahrik (28T -> 20T) |
| **Port F** | Sag Buyuk Motor (`54675`) | Sag tahrik (28T -> 20T) |

> **Onemli yazilim notu:** 1.40x disli kutusu (tek kademe disli cifti) teker yonunu motora gore ters cevirir. `aday_disli.py` veya yeni yazilimda motor yonlerini (`CCW`/`CW`) buna gore ayarlayip pistte tek adimlik yon testiyle dogrulayacagiz.

## Tam Parca Listesi (BOM, Toplam 100 Parca)

| Adet | LEGO Parca No | Parca Adi | Renk / Set | Birim (g) | Toplam (g) |
|---:|---|---|---|---:|---:|
| **1** | `45601c01` | SPIKE Prime 6-Port Hub + Batarya | Beyaz / Sari (45678) | 210.00 | 210.0 |
| **2** | `54675` | Buyuk SPIKE Aci Motoru (Large Angular Motor) | Beyaz / Turkuaz (45678+45680) | 75.00 | 150.0 |
| **4** | `37308` | SPIKE Renk Sensoru (Color Sensor) | Beyaz / Siyah (45678+45680) | 20.00 | 80.0 |
| **2** | `49295` | 88 mm SPIKE Tekerlek (Tumlesik Lastikli) | Siyah / Turkuaz (45680) | 30.00 | 60.0 |
| **1** | `39370` | 5x3 Celik Bilye Yuvasi (Ball Caster Frame) | Acik Gri (45678+45680) | 4.50 | 4.5 |
| **1** | `99948` | 18 mm Celik Bilye (Metal Ball) | Metalik Gri (45678+45680) | 24.00 | 24.0 |
| **2** | `46372` | 28 Disli Cift Konik Disli (28T Gear) | Turkuaz / Mavi (45678+45680) | 3.50 | 7.0 |
| **2** | `32269` | 20 Disli Cift Konik Disli (20T Gear) | Siyah (45678+45680) | 1.60 | 3.2 |
| **1** | `64179` | 5x7 Acik Merkezli Cerceve (Open Frame) | Koyu Gri (45678+45680) | 4.80 | 4.8 |
| **2** | `39793` | 3x3 Biskuvi Cerceve (Biscuit Frame) | Turkuaz (45678+45680) | 1.60 | 3.2 |
| **2** | `32278` | 1x15 Duz Kiris (15L Liftarm) | Turkuaz / Mavi (45678+45680) | 5.30 | 10.6 |
| **1** | `32525` | 1x11 Duz Kiris (11L Liftarm) | Koyu Gri (45678+45680) | 3.90 | 3.9 |
| **6** | `40490` | 1x9 Duz Kiris (9L Liftarm) | Koyu / Acik Gri (45678+45680) | 3.20 | 19.2 |
| **4** | `32524` | 1x7 Duz Kiris (7L Liftarm) | Koyu Gri (45678+45680) | 2.50 | 10.0 |
| **2** | `32316` | 1x5 Duz Kiris (5L Liftarm) | Acik Gri (45678+45680) | 1.80 | 3.6 |
| **1** | `32523` | 1x3 Duz Kiris (3L Liftarm) | Koyu Gri (45678+45680) | 1.10 | 1.1 |
| **4** | `32526` | 3x5 L-Kiris (90 Derece Bent Liftarm) | Acik Gri (45678+45680) | 2.50 | 10.0 |
| **38** | `2780` | 2L Siyah Surtunmeli Pin (Friction Pin) | Siyah (45678+45680) | 0.21 | 8.0 |
| **16** | `6558` | 3L Mavi Surtunmeli Pin (Long Friction Pin) | Mavi (45678+45680) | 0.32 | 5.1 |
| **2** | `3705` | 4L Aks (Axle 4L) | Siyah (45678+45680) | 0.48 | 1.0 |
| **2** | `3706` | 6L Aks (Axle 6L) | Siyah (45680) | 0.72 | 1.4 |
| **4** | `3713` | Tam Burc (Full Bush) | Acik Gri (45678+45680) | 0.30 | 1.2 |
| **100** | | **TOPLAM** | | | **621.8 g** |

## Adim Adim Yapim Plani (LeoCAD `0 STEP` Sirasiyla Birebir)

LeoCAD icinde ustteki **Step** tuslariyla (Adim 1'den Adim 7'ye) sirayla ilerleyip her adimda yalnizca asagidaki parcalari takmaniz yeterlidir:

### Adim 1: Merkezi Motor Cekirdegi (7 parca)

5x7 cerceveyi ortaya koyup iki Buyuk Motoru 4 adet mavi 3L pinle tek hamlede kenetle (pinlerin 2 studluk tarafi cerceveden gecip sag motora, 1 studluk tarafi sol motora girer).

- **Bu adimdaki parcalar (7 adet):** **4x** `6558` (3L Mavi Surtunmeli Pin (Long Friction Pin)), **2x** `54675` (Buyuk SPIKE Aci Motoru (Large Angular Motor)), **1x** `64179` (5x7 Acik Merkezli Cerceve (Open Frame))

### Adim 2: Ic Sasi Raylari ve Arka Disli Kopruleri (16 parca)

Her iki motorun ust ve alt yan deliklerine 7L raylari 2'ser siyah pinle tak. Arka 5L dikey kopruleri ust rayin Z=-120 deligine 1'er siyah pinle tuttur.

- **Bu adimdaki parcalar (16 adet):** **10x** `2780` (2L Siyah Surtunmeli Pin (Friction Pin)), **4x** `32524` (1x7 Duz Kiris (7L Liftarm)), **2x** `32316` (1x5 Duz Kiris (5L Liftarm))

### Adim 3: Yatay 1.40x Disli Kutusu ve Alt Ana Bomlar (22 parca)

Ic 3x5 L-kiris (teker ic yatagi), on 3x5 L-kiris (disli on koprusu) ve 15L alt ana bomu 3'er mavi 3L pinle tek blok yap. Motorlara 4L aks + 28T disliyi tak, 20T disliyi onune hizala ve 9L dis yatak kirisiyle her iki aksi birden kapat.

- **Bu adimdaki parcalar (24 adet):** **6x** `6558` (3L Mavi Surtunmeli Pin (Long Friction Pin)), **4x** `32526` (3x5 L-Kiris (90 Derece Bent Liftarm)), **4x** `2780` (2L Siyah Surtunmeli Pin (Friction Pin)), **2x** `32278` (1x15 Duz Kiris (15L Liftarm)), **2x** `3705` (4L Aks (Axle 4L)), **2x** `46372` (28 Disli Cift Konik Disli (28T Gear)), **2x** `32269` (20 Disli Cift Konik Disli (20T Gear)), **2x** `40490` (1x9 Duz Kiris (9L Liftarm))

### Adim 4: 88 mm Tekerler, On Sensor Kollari ve On Gergi (23 parca)

6L teker aksini ic L-kiristen, 20T disliden ve dis 9L kiristen gecir; 1 tam burc (5 mm bosluk) + 88 mm teker + 1 dis kilit burcu tak. 9L on sensor kollarini ve 3x3 biskuvitleri 2'ser mavi 3L pinle kilitleyip ustune 11L yatay gergi kirisini 4 siyah pinle oturt.

- **Bu adimdaki parcalar (21 adet):** **4x** `3713` (Tam Burc (Full Bush)), **4x** `6558` (3L Mavi Surtunmeli Pin (Long Friction Pin)), **4x** `2780` (2L Siyah Surtunmeli Pin (Friction Pin)), **2x** `3706` (6L Aks (Axle 6L)), **2x** `49295` (88 mm SPIKE Tekerlek (Tumlesik Lastikli)), **2x** `40490` (1x9 Duz Kiris (9L Liftarm)), **2x** `39793` (3x3 Biskuvi Cerceve (Biscuit Frame)), **1x** `32525` (1x11 Duz Kiris (11L Liftarm))

### Adim 5: SPIKE Prime Hub Dogrudan Montaj (5 parca)

SPIKE Hub'i dogrudan iki Buyuk Motorun ustune koy ve 4 koseden 4 siyah pinle dogrudan motor ust deliklerine kilitle. Tum 6 port ve on USB-C tamamen acik kalir.

- **Bu adimdaki parcalar (5 adet):** **4x** `2780` (2L Siyah Surtunmeli Pin (Friction Pin)), **1x** `45601c01` (SPIKE Prime 6-Port Hub + Batarya)

### Adim 6: Ortada Tek Arka Celik Bilye (12 parca)

Arka bilye yuvasina celik bilyeyi yerlestir. Hub arka yuzundeki deliklerden bilye yuvasina iki adet 9L dikey dikmeyi 4'er siyah pinle bagla.

- **Bu adimdaki parcalar (12 adet):** **8x** `2780` (2L Siyah Surtunmeli Pin (Friction Pin)), **2x** `40490` (1x9 Duz Kiris (9L Liftarm)), **1x** `39370` (5x3 Celik Bilye Yuvasi (Ball Caster Frame)), **1x** `99948` (18 mm Celik Bilye (Metal Ball))

### Adim 7: 4x Renk Sensoru Tek Duz Hizada (15 parca, %100 pinli)

4 renk sensorunu lensler asagi bakacak sekilde yan yana koy; orta iki sensor (L1 ve R1) arasina 1 adet 3L kiris (32523) koyup 2 mavi 3L pinle (6558) kilitle. Dis sensorleri ic sensorlere 4 siyah pinle, ardindan tum 4-sensor blogunu sol ve sag 9L on kollara dogrudan 4 siyah pinle sabitle (sifir yarim burc, sifir sensor aksi, kablolar yukari tamamen acik).

- **Bu adimdaki parcalar (15 adet):** **8x** `2780` (2L Siyah Surtunmeli Pin (Friction Pin)), **4x** `37308` (SPIKE Renk Sensoru (Color Sensor)), **2x** `6558` (3L Mavi Surtunmeli Pin (Long Friction Pin)), **1x** `32523` (1x3 Duz Kiris (3L Liftarm))

## 6 Aci Dogrulama Renderleri

- On izometrik: [v4_iso_on.png](file:///home/kuzey/Projeler/fast-lego-follower/docs/tasarim/render/v4_iso_on.png)
- Arka izometrik: [v4_iso_arka.png](file:///home/kuzey/Projeler/fast-lego-follower/docs/tasarim/render/v4_iso_arka.png)
- Yan gorunum (zemin ve disli hizasi): [v4_yan.png](file:///home/kuzey/Projeler/fast-lego-follower/docs/tasarim/render/v4_yan.png)
- Ust gorunum (simetri ve lastik boslugu): [v4_ust.png](file:///home/kuzey/Projeler/fast-lego-follower/docs/tasarim/render/v4_ust.png)
- Alt gorunum (4 duz sensor ve tek arka bilye): [v4_alt.png](file:///home/kuzey/Projeler/fast-lego-follower/docs/tasarim/render/v4_alt.png)
- On gorunum (USB-C ve sensor hizasi): [v4_on.png](file:///home/kuzey/Projeler/fast-lego-follower/docs/tasarim/render/v4_on.png)
