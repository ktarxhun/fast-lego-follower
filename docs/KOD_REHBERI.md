# Fast LEGO Follower: Tum Kodlarin Ozellikleri ve Altyapi Secim Rehberi

Bu belge, repodaki tum surus kodlarinin ne ise yaradigini, nasil calistigini, gercek pist ve simulasyon hizlarini, guclu/zayif yonlerini ve yeni bir robot veya gelistirme icin **hangisini altyapi almaniz gerektigini** tek yerde ozetler. Hicbir kodun uzerine yazilmamis, calisan tum kilometre taslari ayri dosyalar halinde korunmustur.

---

## Hizli Karsilastirma Tablosu

| Dosya | Hedef Robot / Donanim | Gercek Pist En Iyi | Simulasyon Sonucu | Durumu ve Onerilen Rol |
| --- | --- | --- | --- | --- |
| `kuzeyking_yarisma_final.py` | `kuzeyking` (1:1, 88 mm, `iz=143`, `ileri=130`, `+-16/+-56`) | `aday_kuzeyking_v26.py` ile birebir ayni surus (**5/5 yenilgisiz**, CCW `24,82 sn`, CW `25,51 sn`) | CCW + CW tam tur dogrulandi | **HUB'DA YUKLU SAF YARISMA KODU (`--no-start`, ekranda `Y`).** Log/KZD/print YOK, saha disi / beyaz / donus otomatik durma YOK (sadece hub tusu ile durur). |
| `aday_kuzeyking_v26.py` (`surum/v26_ccw_cw_24sn_5of5.py`) | `kuzeyking` (1:1, 88 mm, `iz=143`, `ileri=130`, `+-16/+-56`) | **5/5 YENILGISIZ (CCW + CW, orta + %100 dolu pil):** **24,82 sn** krono (`24,84 sn` bitis, **`2,4°` hizalama rekoru!**, **`8,61 sn` donus rekoru!**, `0,91` tutunma, 0 hata) CCW; **25,51 sn** CW | **16/16 (%100)** (CCW 8/8, CW 8/8, `7700-8380 mV`) | **Loglu test sampiyonu (`kuzeyking_yarisma_final.py` tabani).** `main.py` sifir-patinaj tabani + tam duzluk/kavsak hizi + 1-satir `5 R90C -> GAP` korleme yamasi. |
| `aday_kuzeyking_hiz_2yon.py` (`surum/hiz_2yon_24sn.py`) | `kuzeyking` (1:1, 88 mm, `iz=143`, `ileri=130`, `+-16/+-56`) | Orta-dusuk pilde (`7932-7959 mV`) **24,51 sn** CW (CW rekoru, `2,8°`, 0 hata) / **24,57 sn** CCW; %100 dolu pilde (`8321-8351 mV`) CW'de 0/2 (`PRE_FLARE` + `-30%` riski) | `12/16` (`8300+` pilde hassas) | **Dusuk-orta pil hiz denemesi.** 1-satir GAP yamasi ile CW acildi ancak %100 pilde guvenli degil. |
| `aday_kuzeyking_yarisma.py` (`surum/yarisma_cw_25sn.py`) | `kuzeyking` (1:1, 88 mm, `iz=143`, `ileri=130`, `+-16/+-56`) | CW **2/2** (**25,15 sn** DTW, 0 hata, `0,88` tutunma); CCW `6 GAP`'te `TEMEL=100` yuzunden cikti | **35/36** (CCW 18/18, CW 17/18) | **CW hiz deneyi.** `TEMEL=100` CCW GAP'te PD payini kisitladigi icin yerini `v26`'ya birakti. |
| `aday_kuzeyking_hiz.py` (`surum/hiz_23sn_3of3.py`) | `kuzeyking` (1:1, 88 mm, `iz=143`, `ileri=130`, `+-16/+-56`) | **23,46 sn** kronometre / **23,80 sn** DTW (`23,33 sn` Pritt); son yamali haliyle **3/3 tam tur** (`25,27-25,55 sn @ ~8000 mV`) | **10/10** tam gecis (`21,67 sn @ 8325 mV`, `22,05 sn @ 8050 mV`) | **En hizli 1:1 `kuzeyking` kodu.** Hiz odakli 1:1 gelistirmeler icin ana taban. |
| `main.py` (`surum/v25_ccw_cw_25sn.py`) | `kuzeyking` (1:1, 88 mm, `iz=143`, `ileri=130`, `+-16/+-56`) | **24,93 sn** CCW (`8000 mV`), **26,72 / 27,19 sn** CW **2/2 arka arkaya** (`7718/7625 mV`) | **23/24** tam gecis (`22,52-23,38 sn`, iki yon simetrik) | **En guvenli iki yonlu sigorta kodu.** Yarismada "sifir risk, kesin bitirsin" yedegi. |
| `aday_disli_20sn.py` | `1,40x` disli + genis sensor bari (`+-16/+-48 mm`, `iz=136`, `ileri=104`) | Henuz gercek pistte kosulmadi | **6/6** tam gecis: **19,82 sn CCW / 19,92 sn CW** (`8350/450`) | **<= 20 sn hedefinin ana altyapisi.** Gercek disli robotta port/yon ve `DISLI_ORAN` uyarlanip kosulacak. |
| `pyb3_main.py` | `pyb-3` / Bogazici 4 (`1,40x`, 88 mm, `iz=128`, dar bar `+-12/+-36 mm`, `ileri=104`) | `v5.0-kosu3`: 11,18 m (%79 pist), `v5.2`: 1,67 m (`PIL_MV ~7200` dusuk pil) | `v4.4` tabani `10/10` (`32-33 sn`); `v5.2` sifir negatif PWM hibrit | **Dar barli `pyb-3` gelistirme kodu.** Duzlukte cok sakin (`1,4-1,8 deg`), dar bar yuzunden koselerde hassas. |
| `aday_disli.py` | `1,40x` Disli Roket v2 (`iz=144`, `ileri=104`, dar bar `+-12/+-36 mm`) | Henuz gercek pistte kosulmadi | Derleme temiz (`py_compile` OK), ilk disli taslagi | Eski `v2.5` tabanli `1,40x` taslagi (`DISLI_ORAN=1.40`, ters motor yonleri hazir). |
| `aday_v26.py` | `kuzeyking` (1:1) | `27,10 sn` tam tur (`7992 mV`), temiz lastikte `7 L90C` cikisinda erken kesti | 12/12 pil dengeli sim (`23,27-23,77 sn`) | `v2.5 -> main.py` arasi pil dengelemeli ve `cift_ic_yakala` deney surumu. |
| `aday_v25.py` (`surum/v25_temiz_26sn.py`) | `kuzeyking` (1:1, Release `r3-2026-11-26`) | **26,69 sn** DTW (`BITIS_ADAY 26,23 sn`, `7923 mV`, 0 hata, 4/4 kavsak) | 6/6 tam tur (`24,66 / 24,72 sn @ 7938 mV`) | `r3` temiz taban kodu (CCW kanitli, CW `5 R90C -> 6 GAP` yamasi `main.py`'de eklendi). |
| `aday_v3.py` | `kuzeyking` (1:1) | `pb-v31-kosu2`: %90 pist (`25,04 sn`), `14 L90S`'de koptu | **20/20** (`21,64-21,85 sn @ 8400 mV`, eski `85 mm` kol varsayiminda) | F1 surekli 4-sensor + Pontryagin Pre-Flare arastirma kodu; gercekte cok agresif (`15,9/sn` ani komut). |

---

## Aktif Ana Kodlarin Detayli Incelemesi

### 1. `aday_kuzeyking_hiz.py` (Arsiv kopyasi: `surum/hiz_23sn_3of3.py`)
- **Ne icin:** `kuzeyking` (1:1 dogrudan tahrik, 88 mm tekerlek) icin bugune kadar yapilan **en hizli ve 3/3 sinav gecen** kod.
- **Port ve donanim:** Sol `Port.E (CCW)`, Sag `Port.F (CW)`, sensorler soldan saga `C (L2), A (L1), B (R1), D (R2)`, `iz=143 mm`, `ileri=130 mm`.
- **Nasil calisir (ozellikler):**
  - **Pil kisitlamasi yok (`pil_olcek = 1.0`):** `TEMEL_DC = 100`, `DUZ_MAX_DC = 100`, `KAVSAK_DC = 100`. Dolu pilde (`8325 mV`) duzluklerde `826-844 mm/s` gorur.
  - **Jiroskopsuz dis-sensor erken yayi:** `DIS_GRI_KAZANC = 1.20`, `K_GYRO_DIS = 0.0` ile viraj yaklasirken dis sensor gri gordugu anda erken donuse baslar.
  - **Keskin / yuvarlak ayrimi (`KESKIN_IC_ESIK = 32`):** Gercek KZD kayitlarindan `90S (<32)` ve `90C (>=35)` ayrimi yapilir. Yuvarlakta `YAY_IC_NORMAL_DC = 0.0` (`brake()`), keskinde `YAY_IC_KESKIN_DC = -30.0` + oransal IMU-TCS (`TCS_ORAN = 0.72`).
  - **Yumusak fren + geri-patinaj kilidi (B4):** Giris freni `-80% / 48 ms / 420 deg/s`, geri-patinaj kilidi `YAY_IC_GERI_SINIR = -40 deg/s`. Bu ayar agir geri patinaji (`<-100 deg/s`) gercek pistte `124 -> 6` ornege (%95) dusurdu.
  - **Zaman asimli guvenli Pre-Flare (PF3):** `56 deg` sonrasi dis sensor `<40` gorunce ic tekere `%60` gaz verir (asla dumduz kacmaz), `60 ms` icinde cizgi gelmezse otomatik kapanip donuse geri doner.
  - **Kose atlama ve korleme guvenligi:** `DIS_SIYAH_ESIK = 30`, kucuk duzeltmelerde (`dyaw < 45 deg`) karsi sensor korlemesi `0 mm`, yuksek pilde (`>= 8150 mV`) cikis dis gucu `25 -> 18%`, `KAVSAK_IPTAL_ESIK = 46`.
- **Gercek pist olcumleri:**
  - En iyi hiz: **`23,46 sn` kronometre** (`23,80 sn` DTW, `8325 mV`, 0 hata, 4/4 kavsak); Pritt ile `23,33 sn`.
  - Yumusak fren ilk test (`8078 mV`): **`24,43 sn` kronometre** (`24,78 sn` DTW, 0 hata).
  - Son 10/10 yamali haliyle **3/3 arka arkaya kusursuz tam tur** (`7980-8011 mV` dusuk pilde `25,27 / 25,52 / 25,55 sn` DTW).
- **Artilar / Eksiler:** 1:1 `kuzeyking`'in fiziksel sinirina (`~23 sn`) dayaniyor. Tek eksigi son 3/3 yamali halinin gercek pistte ters yonde (CW) henuz kosulmamis olmasi (simulatorde iki yonde de `10/10`).

### 2. `main.py` (Arsiv kopyasi: `surum/v25_ccw_cw_25sn.py`)
- **Ne icin:** `kuzeyking` (1:1) icin **iki yonde de (CCW + CW) gercek pistte kanitli, en guvenli sigorta kodu.**
- **Nasil calisir (ozellikler):**
  - `TEMEL_DC = 84`, `DUZ_MAX_DC = 98`, `KAVSAK_DC = 96`, `KP_DC = 0.44`, `KD_DC = 0.20`, `K_GYRO = 0.15`, `DIS_SIYAH_ESIK = 34`.
  - **Sifir ters patinajli 2. asama:** Hem yuvarlak hem keskin koselerde `YAY_IC_NORMAL_DC = 0.0`, `YAY_IC_KESKIN_DC = 0.0` (`motor.brake()`), Pre-Flare kapali (`0.0`).
  - **Ust voltaj korumasi:** `8050 mV` uzeri taze pilde `pil_olcek = 8050 / pil_mv` ile cikis tasmasini engeller.
  - **CW `5 R90C -> 6 GAP` geri toparlama:** Karsi dis sensor siyah gorunce (`dyaw >= 30 deg`) aktif ters frenle (`-85% -> 0%`) cizgiye geri oturtur.
  - **Aci siniri kapali (`YAY_MAX_ACI = 0.0`):** Cizgiyi bulana kadar doner; yuvarlak virajlarda (`35..75 deg`) `CIKIS_DIS_DC = +15%`, keskin 90 derece (`>= 75 deg`) `0.0` fren.
- **Gercek pist olcumleri:**
  - Normal yon (CCW, temiz lastik, `8000 mV`): **`24,93 sn`** (`0` kritik olay, 4/4 kavsak, `4,3/sn` cok puruzsuz).
  - Ters yon (CW, dusuk pil `7718 / 7625 mV`): **2/2 arka arkaya tam tur (`26,72 sn` ve `27,19 sn`)**, 4/4 kavsak duz.
- **Artilar / Eksiler:** En oturmus, en sakin ve iki yonde gercek pist onayli kod. Taze pilde `8050 mV` siniri ve `YAY_IC = 0` nedeniyle `aday_kuzeyking_hiz.py`'den `~1,0-1,5 sn` daha yavas.

### 3. `aday_disli_20sn.py`
- **Ne icin:** **20 saniye alti hedefi** icin `1,40x` disli (`28T -> 20T`) + **genis sensor bari (`+-16 / +-48 mm`)** geometrisine ozel hazirlanmis hiz adayi.
- **Nasil calisir (ozellikler):**
  - `aday_kuzeyking_hiz.py` mimarisini temel alir ama `1,40x` disli hizina (~1220 mm/s) gore dengelenmistir: `TEMEL_DC = 86`, `DUZ_MAX_DC = 96`, `KAVSAK_DC = 90`, `YAY_DIS_DC = 76`, `KP_DC = 0.38`, `K_GYRO = 0.18`, `DIS_GRI_KAZANC = 0.50`, `DIS_SIYAH_ESIK = 32`.
  - **Sifir ters patinaj + aktif cikis freni:** `YAY_IC_NORMAL_DC = 0.0`, `YAY_IC_KESKIN_DC = 0.0`, Pre-Flare kapali (`0.0`); keskin kose cikisinda `CIKIS_DIS_DC = -15% / 55 ms` (keskin koselerde `-40%` aktif cikis freni) ile yuksek disli ataletini savrulmadan keser.
- **Simulasyon sonucu (`iz=136`, `ileri=104`, `+-16/+-48 mm`, `1,40x`):**
  - **6/6 tam gecis:** **`19,82 sn` CCW / `19,92 sn` CW** (`8350 mV / g=450`), `0` kritik olay, `4/4` kavsak duz, ortalama yon hatasi `2,9-3,1 derece`.
- **Onemli donanim uyarisi (piste cikarmadan once!):** Dosya simulasyon icin `kuzeyking` port/yon sabitleriyle olusturuldu (`Port.E CCW / Port.F CW`, `C A B D`, `MM_DERECE` 1:1). Gercek `1,40x` disli robota (`pyb-2`, `pyb-3` veya yeni disli robot) yuklemeden once **motor port/yonu**, **sensor port sirasi**, **kalibrasyon (`CAL_MIN/CAL_MAX`)** ve **`DISLI_ORAN = 28.0 / 20.0`** mutlaka o robota gore ayarlanmalidir.

### 4. `pyb3_main.py`
- **Ne icin:** **Bogazici 4 / `pyb-3`** (`1,40x` disli, `iz=128 mm`, tek hizada dip-dibe **dar sensor bari `+-12 / +-36 mm`**, `+104 mm` onde) icin gelistirilen ozel kod (`v5.2`).
- **Port ve donanim:** Sol `Port.F (CW)`, Sag `Port.E (CCW)`, sensorler soldan saga `D (L2), A (L1), B (R1), C (R2)`, `CAL_MIN=(13.5, 14.0, 13.9, 13.7)`, `CAL_MAX=(99.3, 99.5, 99.6, 99.5)`, `DISLI_ORAN = 28.0 / 20.0`.
- **Nasil calisir (ozellikler):**
  - **Sifir negatif PWM (`0..100%`) + voltaj dengeleme (`REF_PIL_MV = 7250`):** `v4.3`'teki "epilepsi" sarsintisini bitirmek icin tum ters darbeler kaldirildi; duzlukte `v4.6` akici 4-sensor lazer PD (`SLEW_DUZ = 9.0`, `1,4-1,8 deg` ortalama hizalama) + koselerde `v5.0` Kazak dis-sensor donusu (`YAY_DIS_DC = 58`, `YAY_IC_NORMAL_DC = 4.0`, `YAY_IC_KESKIN_DC = 0.0`).
- **Gercek pist olcumleri (26-27 Kasim, dusuk pil `~7200 mV`):**
  - `v3.1-kosu1`: %85 pist (11,3 m, motor mili cikana kadar).
  - `v5.0-kosu3`: **11,18 m (%79 pist)**, `27,61 sn`'de ters donusle koptu; `v5.2-kosu1`: 1,67 m'de koptu.
- **Artilar / Eksiler:** Duzlukte muthis sakin ve puruzsuz (`0,1-1,8/sn` ani komut). Ancak `+-12 / +-36 mm` dar sensor bari ve dusuk gri gecisi (`99` beyaz / `14` siyah) yuzunden koselerde hata payi dar. `pyb-3`'te sensor barini `+-16 / +-48 mm`'ye acmak hem kararliligi hem hizi ciddi artirir.

---

## Eski Arastirma ve Arsiv Kodlari

| Dosya | Aciklama ve Gercek Pist Sonucu |
| --- | --- |
| `aday_disli.py` | 26 Kasim'da `bogazici3_disli_roket.mpd` (`1,40x`, `iz=144`, `+-12/+-36`) icin `v2.5` tabanindan yazilan ilk disli taslagi (`Port.E CW / Port.F CCW`, `MM_DERECE` 1,40x ayarli). Gercek pistte kosulmadi. |
| `aday_v26.py` | `kuzeyking` icin pil dengelemeli (`REF_PIL_MV=7950`) + `cift_ic_yakala` (K2) + `-75%/36ms` deney surumu. Gercek pistte `27,10 sn` tam tur atti ama temiz lastikte `CIKIS_DIS_DC=0` yuzunden `7 L90C`'de erken kesti. |
| `aday_v25.py` / `surum/v25_temiz_26sn.py` | `r3-2026-11-26` release kodu. Gercek pistte `26,69 sn` DTW (`7923 mV`, `0` hata, 4/4 kavsak, `4,4/sn` puruzsuz). |
| `aday_v3.py` | F1 surekli 4-sensor viraj + Pontryagin Pre-Flare + IMU-TCS arastirma surumu. Simulatorde `21,64 sn` verdi ama gercek `kuzeyking` sasisinde `KP_DIS=3.15` sert ters darbeler yuzunden `15,9/sn` ani komut ve ping-pong uretti (%90 pistte kaldi). |
| `surum/v24_tamtur_28sn.py` | `v2.4` yumusak `-50%` fren deneyi. Gercek pistte `28,34-28,44 sn` tam tur (`8000 mV`, `0` cikma). |
| `surum/v22_temiz_27sn.py` | `v2.2` temiz mimarinin dogdugu surum. Gercek pistte `~27,25 sn` (`8054 mV`, `0` kritik olay, `2,7 deg` ort. yon hatasi). Bugunku `main.py` ve `aday_kuzeyking_hiz.py` bunun ustune kuruldu. |
| `surum/r2_29sn.py` | Ilk kararli Pybricks release (`r2-2026-11-25`). Gercek pistte **2/2 arka arkaya** `29,65 / 29,86 sn`, `0` kritik olay, 4/4 kavsak. |

---

## Hangisini Altyapi Almaliyiz? (Karar Rehberi)

1. **`1,40x` disli robotla `<= 20 sn` hedefliyorsaniz (en buyuk oncelik):**
   - **Genis sensor barli (`+-16 / +-48 mm`) robot (`pyb-2` veya bar genisletilmis `pyb-3`):** Dogrudan **`aday_disli_20sn.py`** altyapisini alin (`19,82 / 19,92 sn` sim onayli). Ilk adimda motor/sensor portlarini, kalibrasyonu ve `DISLI_ORAN = 28.0 / 20.0` sabitini robota uyarlayip dusuk PWM (%65-70) ile ilk tam turu alin, sonra `%86/96`'ya acin.
   - **Dar sensor barli (`+-12 / +-36 mm`) `pyb-3` ile devam edilecekse:** **`pyb3_main.py`** (`v5.2` lazer PD + sifir negatif PWM) uzerinden devam edin, ama once mutlaka pili doldurun (`>8100 mV`) ve mumkunse sensor barini genisletin.
2. **`kuzeyking` (1:1) ile yarismaya cikilacaksa:**
   - **Kesin puan / garanti tur icin:** **`main.py`** (`surum/v25_ccw_cw_25sn.py`) iki yonde de gercek pistte kanitli (`24,93 sn` CCW / `26,72 sn` CW).
   - **En hizli 1:1 derece icin:** **`aday_kuzeyking_hiz.py`** (`surum/hiz_23sn_3of3.py`) dolu pil + temiz lastikle `23,4-24,0 sn` bandinda ve 3/3 sinavi gecti (yarisma oncesi ters yonde de 1-2 tur dogrulanmali).
3. **Ortak ders (tum robotlar icin):**
   - 1:1 tahrik + 88 mm tekerlekte fiziksel tavan `~23 sn`; `<= 20 sn` icin `1,40x` disli sart.
   - Duzlukte yumusak PD (`MAX_DUZ_DC <= 60`, sifir ters darbe) + koselerde kontrollu yumusak fren (`-80%`, geri-patinaj kilidi) gercek LEGO sasisinde sert F1 PD'den hem cok daha kararli hem daha hizli.
