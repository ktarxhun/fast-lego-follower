# Fast LEGO Follower: 25-26 Kasım 2026 Detaylı Oturum ve Mühendislik Kaydı

Bu belge, `25 Kasım 2026 15:18` ile `26 Kasım 2026 20:33` arasında yürütülen **2 günlük yoğun geliştirme maratonunun** (126 kullanıcı mesajı, 35 gerçek pist koşusu, 4 donanım/kalibrasyon testi, 3 GitHub Release, 3 adet 3D LeoCAD tasarımı, dijital ikiz simülatör ve 4 robotluk filo düzeni) eksiksiz, dürüst ve veri doğrulamalı özetidir.

> **Ana Hedef:** Fibonacci LLF (Classic, `14,096 m` pist, 29 dönüş, 4 `+` kavşak, `6 GAP` kesikli bölüm) yarışmasında **rota hafızası kullanmadan**, **hem CCW hem CW** yönde tam simetrik biçimde **21,0 saniyenin altına (`<= 21 sn`)** inmek.
>
> **Güncel Gerçek Durum (26 Kasım 2026 akşamı):**
> - **Garantili yarışma yedeği (`kuzeyking`, 1:1):** **`26,69 sn`** DTW tam tur (`BITIS_ADAY 26,23 sn`, `0` kritik olay, `4/4` kavşak düz, düşük `7923 mV` pil). GitHub Release `r3-2026-11-26` olarak sabitlendi.
> - **Ana hız adayı (`pyb-3`, 1,40x Dişli Roket / Boğaziçi 4):** Mekanik olarak **`479°/sn`** dönüş tavanı ve **%85 pist (27/30 eleman)** kapasitesi doğrulandı, ancak tüm gün `7,20 - 7,25 V` bitik pille çalışıldığı, dip-dibe alçak sensörler ile yüksek yön hassasiyeti (`1,94x`) yüzünden henüz temiz tam tur + 21 sn altı kilitlenemedi. Sıfır negatif PWM'li **`v4.4`** sürümü simülatörde `10/10` tam tur geçti ve ilk pist testini bekliyor.

---

## 1. 4 Robotluk Saha Filosu ve Doğrulanmış Donanım Gerçekleri

26 Kasım 2026'da `/home/kuzey/Masaüstü/robotlar/` altındaki 16 gerçek fotoğraf incelenerek ve doğrudan Hub ölçümleriyle 4 robotun envanteri çıkarıldı:

| Robot / BLE Adı | Hub / MAC | Tahrik ve Teker | Gerçek Geometri | Sensör Düzeni ve Kalibrasyon | Görev ve Durum |
|---|---|---|---|---|---|
| **`kuzeyking`** (Boğaziçi 2) | Hub `47` / `D0:CF:AD:EA:2D:4F` | 1:1 doğrudan, 2x Büyük Motor (`E` CCW sol, `F` CW sağ), 88 mm teker (`0,768 mm/deg`) | İz `143 mm`, iç sensör `+130 mm`, dış `+138 mm` (`+1 stud` önde), ön beyaz sarhoş top (~%45-50 yük önde) | `C(L2) A(L1) B(R1) D(R2)`, `±16 / ±56 mm` (aralar boşluklu), ham `7-8 / 56-66` (geniş gri bant) | **Garantili yedek (`r3-2026-11-26`, `26,69 sn`)**, dokunulmuyor |
| **`pyb-1`** | BLE `pyb-1` / `EB:52:17:45:5A:14` | 1:1 doğrudan, 88 mm teker | Ön beyaz top, daha uzun sensör bomu (`~150-160 mm`), `±16 / ±56 mm` | Geniş bar | 2. yedek şasi |
| **`pyb-2`** (Boğaziçi 3 v2) | Hub `Halil` / `FB:D4:96:3F:00:98` | Yatay **1,40x** (`28T` koyu gri -> `20T` krem), çift pembe `5x7` çerçeve | İz `~136 mm`, arka tek beyaz top, Hub 180° ters (güç tuşu önde) | 4 sensör tek hizada, aralarında **1'er stud boşluk** (`±16 / ±48 mm`, `96 mm`) | **Onur'un robotu** (ayrı laptoptan geliştiriliyor, bu laptop asla bağlanmaz) |
| **`pyb-3`** (Boğaziçi 4 "Temiz Roket") | Hub `Abdullah` / `DD:15:D3:85:F6:67` | Yatay **1,40x** (`28T -> 20T`), Sol `Port.F` (`CW`), Sağ `Port.E` (`CCW`), 88 mm teker (`1,0751 mm/deg_motor`) | İz `128 mm` (etkin `~110-118 mm`), arka tek beyaz top (~%77 yük tahrikte), `sensor_ileri = 104 mm` | `D(L2) A(L1) B(R1) C(R2)`, **4 sensör dip-dibe** (`±12 / ±36 mm`, `72 mm`), ~8 mm alçak, ham `13,5-14,0 / 99,3-99,6` (dar gri bant) | **Kuzey'in ana geliştirme robotu** (`pyb3_main.py`) |

**Temel çalışma kuralları (Kuzey kararları):**
- Rota hafızası kesinlikle **YASAK**; tüm kurallar genel ve iki yönde (CCW / CW) simetrik olmak zorunda.
- Robot kullanıcı açıkça **"hazır"** demeden hareket ettirilmez (`--no-start` ile hareketsiz yükleme yapılabilir).
- Tüm ham loglar `docs/loglar/`, tüm analiz grafikleri (`*_kart.png` + `*_donusler.png`) `docs/analiz/` altında kalıcı olarak saklanır ve git'e işlenir.

---

## 2. Gün 1 (25 Kasım 2026): Pybricks Geçişi ve `kuzeyking` Hız Merdiveni (`41,62 sn -> 27,25 sn`)

### 2.1. Başlangıç ve Altyapı Kurulumu (`15:18 - 16:45`)
- Önceki `line-follower-4sensor` (orijinal LEGO SPIKE 3 bellenimi) reposunda Codex ile yapılan denemeler `41,62 sn` tavanında takılmıştı (yavaş döngü, sınırlı motor PWM kontrolü, jiroskop erişim gecikmesi).
- Okuldaki Hub'lar BLE ve USB ile tarandı; Kuzey aktif robot olan Boğaziçi 2 (`kuzeyking`) üzerine **Pybricks v4.1.3** kurdu.
- Yeni private GitHub reposu **`fast-lego-follower`** (`https://github.com/ktarxhun/fast-lego-follower`) açıldı.
- `tests/oto_kalibre.py` (`8266 mV`) ile yerinde otomatik kalibrasyon yapıldı:
  - Ham siyah/beyaz: `L2(C) 7,2/56,2`, `L1(A) 7,1/61,3`, `R1(B) 8,0/66,0`, `R2(D) 7,0/57,7`.
  - IMU işareti doğrulandı: sola dönüşte `heading` negatif, `angular_velocity(Axis.Z)` pozitif (`+158,4 deg/s`).
- `main.py` yazıldı: 2 ms kontrol döngüsü, doğrudan `dc()` PWM, donanım jiroskop sönümlemesi, `K_IPTAL` kavşak koruması, `DUR_HAVADA` / `DUR_SAHA_DISI` güvenliği ve `kazak_analiz.py` ile birebir uyumlu 19 baytlık ikili `KZD` telemetri tamponu.

### 2.2. Gün 1 `kuzeyking` Gerçek Pist Koşuları (10 Koşu)

| # | Log / Sürüm | Pil (mV) | Ayar Özeti (Düz / Dönüş) | Sonuç | Kök Neden ve Ders |
|---|---|---:|---|---|---|
| 1 | `2026-11-25-pb-v1-kosu1.txt` (**r1**) | 8227 | `62/76%`, yay `88/-38%` | **~29,30 sn** (`BITIS_ADAY`), 4/4 kavşak, 0 ters dönüş | İlk Pybricks denemesinde eski 41,62 sn'den **-12,3 sn** dev sıçrama! `r1-2026-11-25` yayınlandı. |
| 2 | `2026-11-25-pb-v1-kosu2.txt` (r1) | 8189 | r1 aynısı | `12,02 sn` / `6,08 m` `DUR_SAHA_DISI` | 1 stud öndeki dış sensör `#10 L90S`'yi görünce `ic_birakti=True` idi; 26 ms sonra (`1°` dönmüşken) `L1` köşe çizgisini görüp dönüşü iptal etti. Çözüm: `YAY_MIN_ACI=15°`, `YAY_MIN_MS=55 ms`. |
| 3 | `2026-11-25-pb-v1-fix-kosu1.txt` | 8175 | `r1 + 15°/55ms` | **29,65 sn** (`BITIS_ADAY`), 0 kritik olay, 4/4 kavşak | Erken çıkış hatası tamamen kapandı. |
| 4 | `2026-11-25-pb-v1-fix-kosu2.txt` (**r2**) | 8151 | `r1 + 15°/55ms` | **29,86 sn** DTW (`29,43 sn` Hub, Kuzey kronometresi `29 sn`), 0 olay | Arka arkaya **2/2 kusursuz tur** (`0,01 sn` tutarlılık). **`r2-2026-11-25`** yayınlandı. |
| 5 | `2026-11-25-pb-v2-kosu1.txt` (2. vites) | 8130 | `76/92%`, yay `100/-60/-42%`, `KP 0.36`, `K_GYRO 0.15` | `6,11 sn` / `3,38 m` (yere çakıldı, sağlam) | Düzlük süper (`750 mm/s`, `-0,32 sn`), ama `-42%` sert iç ters teker dönüş çıkışında `+21°` savrulma ve sağ-sol pinpon yaptı. |
| 6 | `2026-11-25-pb-v21-kosu1.txt` (v2.1) | 8114 | `74/88%`, hız kontrollü `-100%` fren, çıkış eşitleme | **27,11 sn** (`BITIS_ADAY`), 0 kritik olay | Düzlükler `708 mm/s` ve 3-10x daha düz (`1,1°` salınım)! Ancak `motor.speed()` ~20 ms gecikmeli olduğu için `-100%` fren iç tekeri `-360 deg/s` geri kaçırdı (`10,5 sn` dönüş). |
| 7 | `2026-11-25-pb-v21-kosu2.txt` (v2.1) | 8095 | v2.1 aynısı | `9,72 sn` / `5,36 m` `DUR_SAHA_DISI` | `2 R90S`'de `-390 deg/s` geri kaçış -> `-18°` savrulma -> `1 L90S`'de `L2=7` siyahken erken çıkış + `YAY_SONRASI_KOR_MM=45` aynı taraf `L2`'yi de körleyince pist dışı. |
| 8 | `2026-11-25-pb-v22-kosu1.txt` (v2.2) | 8054 | `74/88%`, erken fren kesme (`450 deg/s`), sert çıkış eşitleme (`0/100%`), tek-taraf körleme | **27,25 sn** (`BITIS_ADAY 27,26 sn`), **0 kritik olay, `2,7°` hizalama, 4/4 kavşak `0°`** | 1. günün **en temiz turu**! En çok sallanan düzlük `12°`, ilk düzlük `0,6°`, jiroskop kayması `0°`. |
| 9 | `2026-11-25-pb-v23-kosu1.txt` (v2.3) | 8025 | `86/100%` düz, `100/-15/-22%` dönüş | `26,12 sn` / `13,99 m` `DUR_SAHA_DISI`, 3 kritik olay | **Kritik fizik keşfi:** İlk düzlük `800-840 mm/s` (`1,33 sn`), ama dönüşte `%100 / -22%` **%31 patinaj** yaptı! Statik tutunma tavanı `~210-262 deg/s` aşıldığı için hız artmadı, aksine dönüşler `11,4 sn`'ye uzadı. |
| 10 | `2026-11-25-pb-v24-kosu1.txt` (v2.4) | 8000 | `82/96%` düz, `84/-50/0%` tutunmalı dönüş | **28,44 sn** DTW (`28,12 sn` Hub), 4/4 kavşak, 0 pist çıkışı | Düzlükler harika (`15,6 sn`), ama `-50%` fren ve `84%` dış teker dönüşü `12,4 sn`'ye uzattı (`228,5 deg/s` vs `v2.2` `261,6 deg/s`). |

### 2.3. 1. Gün Görsel ve Analiz İyileştirmeleri
- Kuzey'in talebiyle `scripts/kazak_analiz.py` iki ayrı temiz görsel üretecek şekilde düzenlendi:
  1. `*_kart.png`: Yalnız numaralı harita + koşu özeti ("Kaynak:" satırı ve alt tablo kaldırıldı).
  2. `*_donusler.png`: Yalnız tüm dönüşlerin temiz tablosu.
- Erken kaldırma nedeniyle DTW'nin birkaç cm kısa kaldığı sıfır olaylı turlarda yeşil `İLK TUR ~XX.XX sn (Hub)` gösterimi eklendi.
- **5 Sürüm KZD Dönüş Analizi Bulusu:** `v2.2` logundaki 28 köşenin **27'sinde** dönüş tarafındaki dış sensör (`L2/R2`) önce beyaza çıkıp `dyaw >= 25°` döndükten sonra yeni çizgiyi iç sensörden tam **`47-65 ms` (`14-18°`) ÖNCE** kesiyor.

---

## 3. Gün 1 Akşamı: Şartname, 21,55 sn Rakip, Dijital İkiz ve 3D CAD Tasarımları

### 3.1. Şartname ve 21,55 sn Rakip Video Analizi
- **Fibonacci Kuralları:**
  - **Madde 5.6:** Yalnız robotun **tüm gövdesi** çizgiden koparsa `+5 sn` ceza uygulanır; çizgi gövde/teker altında kaldığı sürece pistten çıkmış sayılmaz.
  - **Madde 5.6.1:** Köşe kesmek veya çizginin içinden dönerek yolu kısaltmak **hile sayılır ve turu geçersiz kılar**.
- **21,55 sn Rakip Ölçümü:** 1:1 doğrudan tahrik + ~88 mm teker + 4 yan yana renk sensörü kullanıyor. Düzlükte `800-930 mm/s` (biz zaten `806-849 mm/s` gördük), **12 yuvarlak `R=100 mm` virajda** durmadan akıcı yay çiziyor, **17 sivri köşede** `0,17-0,25 sn`'de (`400-500 deg/s`) temiz pivot yapıp `0,15 sn`'de `600+ mm/s`'ye çıkıyor.

### 3.2. Pybricks Dijital İkiz Simülatörü (`scripts/pybricks_sim.py`) ve Kinematik Sınır
- Gerçek `kuzeyking` KZD loglarından kalibre edilen tam fizik simülatörü yazıldı: 88 mm teker, motor DC hız eğrisi (`1095 * pil/8050 deg/s`), elektromekanik zaman sabiti, `30 ms` `motor.speed()` gecikmesi, zemin tutunma tavanı ve patinaj modeli, hem CCW hem CW gerçek `saha_2mm.npy` pisti, `kazak_analiz.py` uyumlu `KZK+KZD` çıktısı.
- **Doğrulanan Matematiksel Sınır (1:1, 88 mm teker, 14,096 m):**
  - `8350 mV` (`872 mm/s` tepe) ile dış teker tüm tur %100 kalsaydı bile sıfır patinaj/ivme kaybında kinematik taban **`19,06 sn`** (`902 mm/s`'de `18,43 sn`).
  - Kuzey'in F1 sorusunun fizik yanıtı: 12 yuvarlak `R=100` virajda akıcı F1 yayı büyük kazanç sağlıyor (`piv 29 -> 15`), ancak 13 sivri `90S` (`R=0`) köşede geniş F1 yayı pistten taşırıyor; orada hızlı IMU-TCS pivot + **Pontryagin Pre-Flare** en hızlı yöntem olarak modellendi.
- **`aday_v3.py` Simülasyon Sonucu (`20/20` tam geçiş, 0 kritik olay, `4/4` kavşak):**
  - Tozlu pist (`8050 mV, g=315`): CCW `23,81 sn` / CW `24,32 sn`.
  - Yarışma zemini (`8400 mV, g=550`): CCW **`21,64 sn`** / CW **`21,76 sn`** (`0,01 sn` simetri).
  - Donanım keşfi: Sensör barını `85 -> 105 mm` öne almak `-0,5 sn`, `1,286x - 1,40x` dişli ise `<= 19-20 sn` kapısını açıyor.

### 3.3. 3D LeoCAD Şampiyonluk Robot Tasarımları (v1 -> v2)
Kuzey LeoCAD arayüzünün zor olduğunu belirtip SPIKE Prime (`45678+45680`, okulda 12 set mevcut) parçalarıyla subagent'lara 2 ayrı 3D tasarım yaptırmamızı istedi:
1. **Robot A (`docs/tasarim/bogazici3_1to1_hiz.mpd`, 1:1 Yedek):** v2 revizyonunda `147` parça, `8` adım, `600 g`, `142,0 x 94,4 x 239,6 mm`, ortada **tek arka çelik bilye**, 4 sensör tek düz hizada `+104,3 mm`, `%80,6` tahrik yükü (`a_tip = 3,51 m/s²`).
2. **Robot B (`docs/tasarim/bogazici3_disli_roket.mpd`, Ana Dişli Roket):** Kuzey'in 3D incelemesindeki 3 keskin sorusu (dış sensörler öne alınmalı mı, neden çift sarhoş teker var, denge hataları) simülasyonla test edildi:
   - **Sensör dizilimi bulgusu:** `+104 mm` uzun barda 4 sensörün **tek düz hizada (`104/104 mm`)** durması tek 4/4 geçen ve en hızlı seçenek çıktı (`+8 mm` öne almak CW'de taştı, `-8 mm` geriye almak köşede kör bölge yarattı).
   - **v2 Revizyonu (Kuzey kararı: Dişli Roket ana robot):** `154` parça, `10` adım, `673 g`, `200,0 x 94,4 x 223,6 mm`, yatay `1,40x` (`28T 46372 -> 20T 32269`, `60,0 LDU`), ortada **tek arka çelik bilye** (`0,51 mm` zemin farkı), `CoM_fwd = -29,5 mm`, `%69,3` tahrik / `%30,7` arka bilye, fren burun dalışı eşiği **`5,75 m/s²`** (v1'deki `1,18 m/s²`'den ~5x güvenli).

---

## 4. Gün 2 Sabahı (26 Kasım 09:40 - 14:40): `kuzeyking` Rekoru (`r3`), Boğaziçi 4 ve Onur Paketi

### 4.1. `kuzeyking` Gerçek Pist Testleri (10 Koşu) ve `r3-2026-11-26` Rekoru

| # | Log / Sürüm | Pil (mV) | Sonuç | Kök Neden ve Ders |
|---|---|---:|---|---|
| 11 | `2026-11-26-pb-v3-kosu1.txt` (aday_v3) | 7988 | `7,13 sn` / `3,60 m` `DUR_ACI` | `PREFLARE` yuvarlak `10 L90C`/`7 L90C`'de ~20° erken tetiklenip `+100%/+100%` ile `6 GAP`'e taşırdı; `65 ms -100%` fren patinaj yaptı. |
| 12 | `2026-11-26-pb-v31-kosu2.txt` (v3.1, silinmiş lastik) | 7971 | `27,64 sn` / `13,96 m` (%90 pist, `14 L90S`'de kopma) | **Kritik sim-gerçek dersi:** İlk 3 virajda `v2.2`'den `0,36 sn` önde olmasına rağmen düz sürüşteki `KP_DIS=3.15 + KD_DIS=1.40` (-100% darbe) gerçek LEGO şasisinde `440` ani komut (`15,9/sn`) ve 8 fazla pivot üretti (`v2.2` sadece `122`). `v2.2` mimarisine dönüldü. |
| - | **Cetvel + 6 Fotoğraf Ölçümü** | - | Gerçek `kuzeyking` ölçüleri ortaya çıktı | Eski `85 mm / ±12 / ±36` varsayımı yanlıştı! Gerçek: **`143 mm` iz, `130 mm` iç, `138 mm` dış, `±16 / ±56 mm`**, öndeki beyaz plastik top ağırlığın ~%45-50'sini alıyor -> arka teker tutunması sınırlı (`~270-305 deg/s`). |
| 13 | `2026-11-26-pb-v25-kosu1.txt` (v2.5) | 7938 | `6,77 sn` / `4,07 m` (masadan atladı, Onur yakaladı) | Çok pürüzsüz (`3,7/sn`, `v3.1`'den **4,3x yumuşak**), ama `KAVSAK_BEKLE_MS=18` sırasında `5 L90C` çizgisini aşıp köşe tetiğini sildi -> `KAVSAK_BEKLE_MS=0` + `KAVSAK_IPTAL_MS=38`. |
| 14 | **`2026-11-26-pb-v25-kosu2.txt` (`r3`)** | **7923** | **YENİ REKOR: `26,69 sn` DTW (`BITIS_ADAY 26,23 sn`), `0` kritik olay, `4/4` kavşak, `0` patinaj!** | Düşük `7923 mV` pilde bile `v2.2`'yi (`27,25 sn`) **-0,86 sn** geçti! Sadece `119` ani komut (`4,4/sn`), lastik silmeyle `p90=305 deg/s`. **`surum/v25_temiz_26sn.py` -> `main.py` ve GitHub Release `r3-2026-11-26` olarak yayınlandı!** |
| 15 | `2026-11-26-pb-v25-sarjli-kosu3.txt` | 8067 | `24,65 sn` / `13,85 m` (`16 L90S` sonrası ters) | `16 L90S`'ye kadar `kosu2`'den `-0,35 sn` önde gitti; artan voltajda `CIKIS_DIS_DC=15%` `+18°` taşma bırakıp karşı dış sensörü tetikledi. |
| 16 | `2026-11-26-pb-v26-test1.txt` | 8036 | `22,01 sn` / `13,34 m` (%80'de `2,6°` hizalama, `-0,92 sn` önde!) | `~25,5 sn` temposunda giderken `19 L90S`'de `YAY_PRE_MIN_ACI=64` (+50% erken gaz) robotu sağa itip `18 R90S`'yi kavşak sandırdı -> Pre-Flare kapatıldı (`G1`). |
| 17 | `2026-11-26-pb-v26-g1-test1.txt` | 8010 | `24,52 sn` (`BITIS_ADAY`), ancak `17 X`'te kestirme | `18 R90S -> 17 X` mesafesi `~72 mm` olduğu için `YAY_SONRASI_KOR_MM=90` sol dış sensörü körledi -> `K1` (`YAY_SONRASI_KOR_MM=45`, `CIKIS_DIS=0`). |
| 18 | `2026-11-26-pb-v26-k1-test1.txt` | 7992 | **27,10 sn** (`DTW 27,35 sn`), 4/4 kavşak, 0 kestirme (`1/3`) | 3'te 3 güvenilirlik testinin ilk koşusu temiz geçti. |
| 19 | `2026-11-26-pb-v26-k1-test2.txt` | 7972 | `25,87 sn` / `13,67 m` (`15 L90S` sonrası ters) | `+16°` taşma sonrası `SAG_BAS` `l1=0, r1=2` tam çizgi ortasına oturduğu halde `dyaw=8° < 15°` kilidi çıkışı engelledi -> `K2` (`cift_ic_yakala`). |
| 20 | `2026-11-26-pb-v26-k2-test1.txt` | 7952 | `27,28 sn` / `15,11 m` (`2 R90S` ve son bölümde 2 ters dönüş) | `kuzeyking`'in ön-ağırlıklı 1:1 donanımında `86/98%` hızda 3'te 3 tutarlılık sınırına gelindiği netleşti; `r3` (`26,69 sn`) güvenli yedek olarak dondurulup **yeni şasiye (`pyb-3`)** geçildi. |

- **Pybricks otomatik uyku araştırması:** Pybricks belleniminde ~5 dakikalık boşta kapanmayı yazılımla kapatan resmi API yok; molalarda **USB-C takılı bırakmak** hem uyanık tutuyor hem şarj ediyor.

### 4.2. Boğaziçi 4 "Temiz Roket" (`bogazici4_temiz_roket.mpd`) ve `scripts/cad_dogrula.py`
- Kuzey `/goal` ile eski `bogazici3_disli_roket.mpd` (154 parça) üzerindeki gereksiz pinleri ve karmaşıklığı temizleyip sıfır hatalı yeni model istedi.
- `/usr/share/leocad/library.bin` gerçek delik geometrisine karşı her pin ve aksı matematiksel olarak denetleyen **`scripts/cad_dogrula.py`** ve üretici **`scripts/bogazici4_uret.py`** yazıldı.
- Kuzey sensör kısmındaki sarı yarım burçların (`4265c`) SPIKE Core `45678`'de olmadığını bildirince Rebrickable CSV'lerinden doğrulandı (`45678=0`, `45680=34`), yarım burçlar tamamen kaldırıldı (`107 -> 100` parça, %100 pinli montaj); eski 107 parçalı sürüm de Kuzey'in fiilen kurduğu şasi için `/home/kuzey/Masaüstü/robotlar/pyb-3/PYB3_model.mpd` olarak arşivlendi.
- **Sonuç (`docs/tasarim/bogazici4_temiz_roket.mpd`):** **100 parça**, 7 yapım adımı, **0 hata, 0 çarpışma, 54/54 pin, 4/4 aks**, `152,0 x 95,9 x 223,6 mm`, **`621,8 g`**, `1,40x` (`28T->20T`), `128 mm` iz, **`%76,9` tahrik / `%23,1` tek arka çelik bilye**, fren burun dalışı **`4,28 m/s²`**.

### 4.3. İki Laptop İş Bölümü ve Onur'un `pyb-2` Paketi
- Okuldaki 4 laptoptan ikisi kullanılmaya karar verildi: **Kuzey bu laptoptan `pyb-3`**, **Onur başka laptoptan `pyb-2`** geliştirecek.
- Onur için sıfırdan bağımsız başlangıç paketi hazırlandı (`/home/kuzey/Masaüstü/onur-pyb2-paket.zip`, `873 KiB`, `Ventoy` USB belleğe atıldı, şablonlar `docs/onur-pyb2/`): `ONUR_BASLANGIC.md`, Claude Code için `CLAUDE.md`, hareketsiz `tests/pyb2_port_tani.py`, `pyb2_main.py`, `referans/v25_temiz_26sn.py`, `kazak_analiz.py`, `pybricks_sim.py` ve saha PDF'i.

---

## 5. Gün 2 Öğleden Sonra (26 Kasım 14:40 - 16:45): `pyb-3` Gerçek Pist Geliştirmesi (`v1 -> v4.4`)

### 5.1. Claude Code Oturumu (`14:40 - 15:27`: Port/Kalibrasyon + `v1 -> v1.3`)
- Antigravity kotası dolduğu arada `run.sh`'ye `HUB=pyb-3` desteği eklendi, `pyb-3` (`DD:15:D3:85:F6:67`) portları ve kalibrasyonu iki bağımsız testle doğrulandı:
  - **Sensör sırası soldan sağa:** `D (L2)`, `A (L1)`, `B (R1)`, `C (R2)` (`13,5-14,0` siyah / `99,3-99,6` beyaz).
  - **Motorlar:** `v1-kosu1` geri gidince doğru eşleme kesinleşti: **Sol `Port.F` (`CLOCKWISE`), Sağ `Port.E` (`COUNTERCLOCKWISE`)**.
- **`v1.1`'de çok kritik optik keşif:** `pyb-3` sensörleri yere çok yakın (~8 mm) ve dip-dibe (`±12 / ±36 mm`) olduğu için `20 mm` çizgi iki iç sensör arasında kalırken **4 sensör de `96-99` beyaz** okuyor; kenara kayınca aniden `99 -> 0` düşüyor (gri geçiş çok dar). `kuzeyking`'in `KP=0,44`'ü burada `±20°` zikzak yaptı; `KP=0,22` (`v1.2`) düzlüğü anında durulttu.
- `v1.3` (`5,86 m`, %42 pist): S virajlar, `6 GAP`, sağ üst yuvarlak köşe ve çapraz geçildi; iç basamakta (`1 L90S`) koptu.

### 5.2. Antigravity Oturumu (`15:31 - 16:45`: `v2.0 -> v4.4`)
- `scripts/pybricks_sim.py`'ye geriye uyumlu `--disli-oran`, `--sensor-r` ve `--beyaz-oran` eklenerek `pyb-3`'ün gerçek fiziği simüle edildi (gerçek KZD'den motor hızı `vmax_ref ≈ 1000 deg/s`, dönüş hızı **`p90 = 479 deg/s`**, yön hassasiyeti **`om/(vg-vs) = 0,582`** = `kuzeyking`'in **`1,94x`'i** ölçüldü!).

### 5.3. Tüm `pyb-3` Gerçek Pist Koşuları (15 Koşu, Tamamı `7204 - 7260 mV` Bitik Pil!)

| # | Log / Sürüm | Araç | Pil (mV) | Mesafe / Süre | Ne Oldu ve Kök Neden |
|---|---|---|---:|---|---|
| 1 | `pyb3-v1-kosu1.txt` | Claude | 7260 | `0,69 m` / `2,78 sn` | Geri gitti -> motor portları `Sol=F CW, Sag=E CCW` olarak düzeltildi. |
| 2 | `pyb3-v1-kosu2.txt` | Claude | 7253 | `2,67 m` / `4,58 sn` | `82%` PWM 1,40x'te ilk koşu için aşırı hızlı (`746 mm/s`, `479 deg/s` p90 dönüş!); `KAYIP_DUR_MS=2500` ile 81 cm kör gitti. |
| 3 | `pyb3-v11-kosu1.txt` | Claude | 7247 | `2,84 m` / `7,72 sn` | `50/60%`, `KP=0,44` dar gri sensörde `±20°` zikzak + 19 sahte dış tetik -> `DUR_KAYIP`. |
| 4 | `pyb3-v12-kosu1.txt` | Claude | 7242 | `0,37 m` / `0,81 sn` | `KP=0,22` zikzağı bitirdi (`-5..+1°`), ama gri kenar `SIYAH_ESIK=45`'in üstünde kaldığı için sahte `DUR_KAYIP`. |
| 5 | `pyb3-v13-kosu1.txt` | Claude | 7232 | `5,86 m` / `14,43 sn` | %42 pist; `1 L90S` kopmasının 4 kök nedeni bulundu: sabit `480` fren 2 ms'de kesiliyordu, yanlış taraf `R1` 18°'de çıkış verdi, tavansız `K_GYRO` `+44%` basıp `L1=0`'ı yendi, `45 mm` körleme `L2=0`'ı gizledi. |
| 6 | `pyb3-v2-kosu1.txt` | Antigravity | 7223 | `0,96 m` / `2,37 sn` | **`om/(vg-vs)=0,582` (`1,94x`) keşfi:** `KP=0,30` düzlükte `+18°` salındı; `SAG_BIT` tam `+1°`'de yakalasa da `brake()` `-430°/sn` ataleti durduramadı (`-39°` taşma) ve `24 mm` körleme `L2=3` kurtarmasını engelledi. |
| 7 | `pyb3-v21-kosu1.txt` | Antigravity | 7252 | `4,04 m` / `10,35 sn` | `KP=0,22` ile düzlük jilet (`±2-4°`), ancak `1,40x` ataletine `-20%/38 ms` çıkış freni yetmedi (`+20..31°` taşma, pinpon). |
| 8 | `pyb3-v22-kosu1.txt` | Antigravity | 7245 | **`9,19 m` / `24,90 sn`** | **%65 pist, `0` kritik olay!** `-85%/78 ms` taşmayı kesti, 16 elemanı hatasız geçti (Kuzey `#46`'da kaldırdı); ama `YAY_IC=0` ile her viraj 4-5 dur-kalkla (`46` dönüş) kütük gibi dönüldü. |
| 9 | `pyb3-v30-kosu1.txt` | Antigravity | 7241 | `3,78 m` / `6,55 sn` | `YAY_IC_NORMAL=+14%` ilk köşeyi 3x hızlı ve tek akışta döndü! Ancak `76%/-55%` 2. virajda `+30°` taşıp çıktı. |
| 10 | **`pyb3-v31-kosu1.txt`** | Antigravity | 7234 | **`14,53 m` (DTW `11,30 m`) / `35,74 sn`** | **EN UZUN `pyb-3` KOŞUSU: Pistin %85'i (27/30 eleman, S virajlar + GAP + zikzak + 2 kavşak + alt halka + alt kare) HATASIZ!** Bitişe 1,5 m kala `34,26 sn`'de **sol motor mili yerinden çıktı** (KZD'den `v_sol=890 deg/s` boşa dönme + `yaw=649,7°` sabit röntgeniyle tespit edildi; Kuzey doğrulayıp pinlerle destekledi). |
| 11 | `pyb3-v31-kosu2.txt` | Antigravity | 7228 | `4,10 m` / `9,28 sn` | `7 L90C` 3 dur-kalkla bölünüp `6 GAP`'e `-18°` girdi. Kuzey: *"dönüşlerde epilepsi krizi geçiriyor gibi"* -> eski `-100% / -70%` darbeli durum makinesi terk edildi! |
| 12 | `pyb3-v40-kosu1.txt` | Antigravity | 7225 | `1,38 m` / `4,36 sn` | Yeni sürekli 4-sensör mimarisi (`v4.0`), ama `bsum` bölme hatası `L1=86` gölgesini tam siyah (`-1,0`) sandı -> `denom=max(bsum, 55)`. |
| 13 | `pyb3-v41-kosu1.txt` | Antigravity | 7218 | `4,08 m` / `10,41 sn` | Düzlük lazer (`±1°`), tüm S virajları az dönüşle geçti; sıfır çıkış freni yüzünden `+18°` taşıp `6 GAP`'te çıktı. |
| 14 | `pyb3-v42-kosu1.txt` | Antigravity | 7213 | `3,47 m` / `8,66 sn` | İlk `83 cm` `yaw=0,0°`, ancak `KOSE_MIN_ACI=18°` iç sensörün `10-12°`'de çıkmasını engelledi + `SLEW` içindeki `-35%` fren geç kaldı. |
| 15 | `pyb3-v43-kosu1.txt` | Antigravity (yeni sekme) | 7204 | `3,39 m` / `8,17 sn` | `CIKIS` (`+95%/-65%`, `aninda=True`) dış tekeri `570->90`'a çakıp `-12°` geri teptirdi (tekrar epilepsi, `9,3/sn` ani komut); `KP=24, KD=10` dar gri sensörde 2-3x sert geldi; `kose_yon` `7 L90C`'de sıfırlanmadığı için ters yöne döndü. |
| - | **`pyb3_main.py` (`v4.4`, hazır)** | Antigravity (yeni sekme) | - | Henüz pistte koşulmadı | **Sıfır negatif PWM** (`0..100%`, `SLEW=8.0`), sakin kademeli PD (`KP_LIN=7.5, KP_QUAD=4.2, KD=4.0`), pil voltaj dengelemesi, anlık `kose_yon` sıfırlama. Gerçekçi `pyb-3` siminde (`sr=1,5/2,0/2,5`, `iz=118`) **10/10 tam tur** (`0` olay, `4/4` kavşak, ani komut `9,3 -> 2,1/sn`, salınım `22,7° -> 6,3°`). |

---

## 6. Acımasızca Dürüst Mühendislik Değerlendirmesi: Neden Hâlâ `<= 21 sn` Mükemmel Değil?

İki gün boyunca çok büyük yol aldık (`41,62 sn -> 26,69 sn` garantili yedek + `1,40x` yeni şasi + kalibreli simülatör + sıfır hatalı CAD), ama **21 saniyenin altına inemememizin ve `pyb-3`'te istediğimiz akıcılığı henüz göremememizin 5 net, ölçülebilir nedeni var:**

1. **Tüm `pyb-3` koşuları neredeyse boş pille (`7204 - 7260 mV`) yapıldı:**
   - Tam dolu SPIKE pili **`8350 mV`**. `7,22 V` ile motorlar tam gücünün yalnızca **~%86'sında** çalışıyor. Bu tek başına tam turda **+3,0 ila +4,0 saniye** kayıp demek (simülatörde `7,25 V -> 8,30 V` farkı doğrudan `-3,0 sn`). Ayrıca pil değiştirdiğimizde takılan ikinci pilin de `7252 mV` boş çıkması hız kazanımını gizledi.
2. **`pyb-3`'ün dip-dibe (`±12 / ±36 mm`) ve yere çok yakın (`~8 mm`) sensör geometrisi yazılıma dar bir çalışma penceresi bırakıyor:**
   - `20 mm` çizgi `±12 mm` iç sensörlerin arasında kör beyaz (`98/98`) kalıyor; 2-3 mm kayınca okuma `99`'dan `0`'a bıçak gibi atlıyor. `kuzeyking`'de sensörler hem biraz daha yüksek (geniş gri geçiş) hem dışlar `±56 mm` geniş olduğu için PD çok yumuşak ve toleranslı çalışıyor.
   - `pyb-3`'te bu dar gri bant, yüksek kazançlı PD'yi (`KP=24` veya `0,30`) anında sağ-sol zikzağa (`23°`) sokuyor; dış sensörlerin `±36 mm` yakın olması ise en ufak sapmada köşe mantığını tetikliyor.
3. **`1,40x` dişlinin `2x` yansıyan ataleti (`1,40²`) + `1,94x` yön hassasiyeti (`om/(vg-vs)=0,582`) ile eski sert darbeli mimari çarpıştı:**
   - `kuzeyking`'de işe yarayan `-100%` fren ve `-65..-85%` çıkış darbesi, `pyb-3`'te hem tekerleri geri teptirip "epilepsi" sarsıntısı üretti hem de her virajda robotun enerjisini öldürdü.
   - `v4.4` bu dersi tamamen aldı (**sıfır negatif PWM, `SLEW=8.0`, kademeli sakin PD**), ama henüz gerçek pistte denenmedi.
4. **`kuzeyking` (`1:1`, ön beyaz top) şasisinin fiziksel sınırı `~25-26 sn`:**
   - Öndeki plastik sarhoş top ağırlığın ~%45-50'sini taşıdığı için arka tahrik tekerlerinin tutunma tavanı `~270-305 deg/s` ile sınırlı. `86/98%` üstünde 3'te 3 kararlılık düşüyor; bu şasiyle `26,69 sn` (`r3`) zaten fiziksel sınıra çok yakın ve mükemmel bir güvenli yedek.
   - Buna karşılık `pyb-3` (`%77` tahrik yükü + `1,40x`) gerçek pistte **`479 deg/s` p90 dönüş hızı** ve **`746 mm/s` (bitik pilde!)** gösterdi; yani **`<= 20-21 sn` potansiyeli kesinlikle `pyb-3` (ve Onur'un `pyb-2`'si) üzerinde**, ama henüz doğru pille ve sıfır-sarsıntılı yazılımla buluşamadı.
5. **Simülatör kalibrasyon gecikmesi ve saha kesintileri:**
   - İlk simülatörde `sensor_r=4,5 mm` ve `iz=128 mm` olduğu için `pyb-3`'ün gerçek dar optik görüşünü (`sr=1,5-2,0 mm`), gerçek etkin izini (`~110-118 mm`) ve `2x` motor ataletini başlangıçta gizledi. Artık simülatör gerçek `pyb-3` KZD loglarına göre kalibre (`--disli-oran 1.40 --sensor-r 2.0 --beyaz-oran 0.98 --iz 118`); bu sayede eski `v4.3`'ün `8,26 sn` kopmasını birebir öngörebiliyor!
   - Sol motor milinin `v3.1-kosu1`'de bitişe 1,5 m kala çıkması (pin desteğiyle kalıcı çözüldü) ve Hub'ın 5 dk otomatik uykusu da sahada vakit kaybettirdi.

---

## 7. Yarın / Sonraki Oturum İçin Net `<= 21 sn` Yol Haritası

1. **Önce TAM DOLU PİL (`>= 8300 mV`) ve USB-C disiplini:**
   - Piste çıkmadan önce en az 2 SPIKE pili tam şarj edilsin; molalarda `pyb-3`'e USB-C takılı kalsın (hem uyku biter hem voltaj `8,3 V` sabit kalır).
2. **`pyb3_main.py` (`v4.4`, sıfır negatif PWM, `SLEW=8`) ilk pist testi:**
   - Önce `v4.4` ile "epilepsi" sarsıntısının gerçek pistte **%100 bittiğini** ve **sıfır olaylı tam tur** attığını doğrula (`30-32 sn` civarı beklenir, amaç önce pürüzsüz tam tur tabanı!).
3. **Donanım yüksek-kaldıraç kararı (sensör optiği, 5 dakikalık test):**
   - `v4.4` tam tur attıktan sonra şu soruyu gerçek logla değerlendir: Sensör barını yerden **~4-5 mm yukarı** almak (daha geniş yumuşak gri bant) ve/veya dış 2 sensörü (`L2/R2`) **1 stud dışa açmak** (Onur'un `pyb-2`'si gibi `±16 / ±48 mm`) yüksek hızda (`85-100%`) zikzak ve erken tetik riskini kökünden bitirir. (Onur'un `pyb-2` sonuçlarıyla da karşılaştırılabilir!)
4. **Kademeli hızlandırma (`v4.4` -> `v4.5` -> `v4.6` -> `<= 21 sn`):**
   - `8,3 V` tam pille `v4.4` pürüzsüz tam tur atınca hız basamakları: `TEMEL 58 -> 72 -> 84 -> 95%`, `VIRAJ 44 -> 54 -> 64%`, `KOSE_DIS 50 -> 62 -> 74%`. Her adımda simülatör (`sr=1,5/2,0/2,5`, CCW + CW) + gerçek KZD analizi.
5. **Yarışma kilidi (3'te 3 kuralı + iki yön):**
   - Hedef süreye inen sürümde **hem CCW hem CW** yönde **arka arkaya 3/3 sıfır olaylı tam tur** doğrulanıp `r4` Release yayınlanır. O ana kadar `kuzeyking` (`r3-2026-11-26`, `26,69 sn`) dokunulmadan garantili yedek olarak tutulur.

---

## 8. Kalıcı Dosya ve Sürüm Haritası

- **GitHub Deposu:** `https://github.com/ktarxhun/fast-lego-follower`
- **GitHub Sürümleri (Releases):**
  - `r1-2026-11-25`: `kuzeyking` ilk Pybricks tam turu (`~29,3 sn`).
  - `r2-2026-11-25`: `kuzeyking` `15°/55 ms` erken çıkış kilidi, 2/2 kusursuz (`29,86 sn`).
  - **`r3-2026-11-26` (Aktif Güvenli Yedek):** `kuzeyking` `v2.5` (`main.py`, **`26,69 sn` DTW**, `0` olay, `4/4` kavşak, `7923 mV`).
- **Ana Kod ve Araçlar:**
  - `main.py` (`kuzeyking` `r3` stabil sürüm) ve `surum/` arşivleri (`r2_29sn.py`, `v22_temiz_27sn.py`, `v24_tamtur_28sn.py`, `v25_temiz_26sn.py`)
  - `pyb3_main.py` (`pyb-3` aktif geliştirme kodu, güncel `v4.4`)
  - `run.sh` (`HUB=pyb-3 ./run.sh pyb3_main.py`, varsayılan `kuzeyking`)
  - `scripts/kazak_analiz.py` (10 ms KZD çözümleme + `*_kart.png` ve `*_donusler.png`)
  - `scripts/pybricks_sim.py` (1:1 ve 1,40x dijital ikiz simülatörü)
  - `scripts/bogazici4_uret.py` ve `scripts/cad_dogrula.py` (otomatik 3D CAD üretici ve pin/aks/çarpışma denetleyici)
- **3D Tasarımlar ve Paketler:**
  - `docs/tasarim/bogazici4_temiz_roket.mpd` (100 parça, 0 hata, sıfır yarım burç) ve `docs/tasarim/bogazici4_parca_listesi.md`
  - `docs/tasarim/bogazici3_disli_roket.mpd` (`pyb-2` v2 tabanı) ve `docs/tasarim/bogazici3_1to1_hiz.mpd`
  - `docs/onur-pyb2/` ve `/home/kuzey/Masaüstü/onur-pyb2-paket.zip` (Onur'un `pyb-2` başlangıç paketi)
- **Tüm Loglar ve Analizler:**
  - `docs/loglar/` (39 ham kayıt: 20 `kuzeyking`, 15 `pyb-3`, 4 tanı/kalibrasyon)
  - `docs/analiz/` (tüm koşuların `*_kart.png`, `*_donusler.png`, `*_genel.png`, `*_yon.png` ve `*_rapor.md` çıktıları)
  - `AGENTS.md` (tüm AI araçlarının ortak canlı proje hafızası)
