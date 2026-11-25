# Fast LEGO Follower (AGENTS.md)

## Proje Özeti ve Geçiş [Antigravity, 2026-11-25]
- Bu repo, aktif yarışma robotu **Boğaziçi 2** üzerine **Pybricks v4.1.3** (`kuzeyking`) kurulmasıyla açılan yeni ana geliştirme reposudur. Önceki orijinal LEGO SPIKE 3 kod ve log arşivi `/home/kuzey/Projeler/line-follower-4sensor` reposunda saklanır.
- **Hedef:** Fibonacci LLF yarışmasında **<= 21 sn** ham tur süresi (kusursuzluk bonusu öncesi, 14,1 m pist, ortalama >= 671 mm/s).
- **Kısıt ve kurallar:**
  - Rota hafızası YASAK (sadece sırasız genel kurallar; Kuzey'in kararı).
  - Em dash (uzun çizgi) hiçbir yerde kullanılmaz.
  - Commit gövdesinde araç imzası (`Tool: Antigravity` / `Tool: Claude Code` / `Tool: Codex`) yazılır, `Co-Authored-By` eklenmez.
  - GitHub remote ve push sadece Kuzey'in açık onayıyla yapılır.
  - Güvenlik: Robot kullanıcı hazır demeden hareket ettirilmez.
  - Görsel ve depolama kuralı (25 Kas 2026, Kuzey'in kesin kararı): Tüm ham loglar `docs/loglar/` ve tüm analiz görselleri `docs/analiz/` proje klasörlerinde saklanır ve git'e işlenir (önbellekte değil). Her saha koşusu için `scripts/kazak_analiz.py` iki ayrı, temiz görsel üretir: (1) `*_kart.png` yalnız numaralı pist haritası + koşu özeti (altta "Kaynak:" yazısı ve büyük dönüş tablosu YOK), (2) `*_donusler.png` (veya önceki koşuyla karşılaştırma için `karsilastirma_*_donusler.png`) yalnız tüm dönüşlerin listesi.

## Donanım ve Bağlantı [Antigravity, 2026-11-25]
- **Hub:** `kuzeyking` (eski Boğaziçi 2 şasisi, Pybricks `fw 4.1.3`, `sw 1.7.0`, BLE MAC `D0:CF:AD:EA:2D:4F`, USB `0694:0009`).
- **Yükleme aracı:** `/home/kuzey/.local/bin/pybricksdev` (`pybricksdev run ble --name kuzeyking ...`, yükleme < 1 sn, flash'ta saklanır).
- **Portlar:**
  - Sol motor: `Port.E` (`Direction.COUNTERCLOCKWISE`)
  - Sağ motor: `Port.F` (`Direction.CLOCKWISE`)
  - Sensörler (soldan sağa): `Port.C` (Sol Dış, 1 stud önde), `Port.A` (Sol İç), `Port.B` (Sağ İç), `Port.D` (Sağ Dış, 1 stud önde).
- **Fiziksel ölçüler:** 88 mm tekerlek (1:1 doğrudan tahrik, 0,768 mm/deg), ~143 mm iz genişliği. Orijinal bellenimde %100 PWM ile boşta 1175 deg/s (`902 mm/s`) ölçülmüştü; Pybricks'te `dc()` ve `hub.imu.angular_velocity()` ile gerçek pist hızı ve dönüş tepkisi ölçülecek.

## Güncel Durum ve Sıradaki Adım [Antigravity, 2026-11-25]
- [Antigravity, 2026-11-25] GitHub private repo oluşturuldu ve bağlandı: `https://github.com/ktarxhun/fast-lego-follower`.
- [Antigravity, 2026-11-25] Otomatik yerinde kalibrasyon (`tests/oto_kalibre.py`, pil `8266 mV`) başarıyla tamamlandı:
  - Sensör ham değerleri (siyah / beyaz / aralık): `L2(C)` `7.2 / 56.2` (`49.0`), `L1(A)` `7.1 / 61.3` (`54.2`), `R1(B)` `8.0 / 66.0` (`58.0`), `R2(D)` `7.0 / 57.7` (`50.7`).
  - Motor ve IMU yönü doğrulandı: `Port.E` (`CCW`) sol, `Port.F` (`CW`) sağ; sola komut `(-35, +35)` -> `heading` negatif (`-13.3°`), `angular_velocity(Axis.Z)` pozitif (`+158.4 deg/s`); sağa komut `(+35, -35)` -> `angular_velocity(Axis.Z)` negatif (`-161.7 deg/s`).
- [Antigravity, 2026-11-25] İlk Pybricks sürüş kodu `main.py` yazıldı ve `--no-start` ile `kuzeyking` flash belleğine derlenip yüklendi (`7.44 KB`): sensör başına `0-100` normalizasyon, `dc()` doğrudan PWM (`TEMEL_DC=62`, `DUZ_MAX_DC=76`, `YAY_DIS_DC=88`), 2 ms kontrol döngüsü, donanım gyro sönümlemesi (`K_GYRO=0.10`), dönüş başında 45 ms aktif ters fren (`-38%`), 35 ms kavşak iptali (`K_IPTAL`), ok tuşuyla (`DUR_DUGME`) ve havada (`DUR_HAVADA`) tam `KZD` kayıt dökümü (`kazak_analiz.py` uyumlu).
- [Antigravity, 2026-11-25] **Pybricks Koşu 1 (`docs/loglar/2026-11-25-pb-v1-kosu1.txt`, pil `8227 mV`, 62/76/88 PWM):**
  - **Sonuç:** İlk denemede ~**29,3 sn** (`BITIS_ADAY` `29,299 sn`, `14440 mm`; `29,590 sn` `DUR_HAVADA`, `14607 mm`, `1080°`). Önceki en iyi LEGO 550 turuna (`41,62 sn`) göre her elemanda daha hızlı, son köşede `-11,56 sn`, toplamda **~12,3 sn kazanç**!
  - DTW hizalama `13943 / 14096 mm` ilerledi (bitiş çizgisinin ~15 cm gerisinde kaldırıldığı için otomatik tur süresi kesildi, gerçekte tam tura ulaştı).
  - `2748` yoğun kayıt (`550` blok) **0 eksikle** alındı. `34` dönüş toplam `9,2 sn` (eski `13,87 sn`), `0` ters dönüş, `0` düzlük düzeltmesi, **4/4 kavşak düz geçildi** (`K_IPTAL` 3 kavşakta 20 ms içinde iptal etti; `19,1 sn` `H1` olayı `K_IPTAL` anında rota kestirmesi, fiziksel sapma yok).
  - Düzlük hızları `540-600 mm/s`, en uzun köşeler `0,43-0,48 sn` (`82-113°`). 21 sn hedefine giden yol: düz PWM `76 -> 92-100` (~5 sn kazanç) + dönüş dış `100%` / iç ters pivot `-40..-50%` (~3,5 sn kazanç).
- [Antigravity, 2026-11-25] **Release `r1-2026-11-25`** yayınlandı (değiştirilmemiş ilk `main.py`).
- [Antigravity, 2026-11-25] **Pybricks `r1` Koşu 2 (`docs/loglar/2026-11-25-pb-v1-kosu2.txt`, pil `8189 mV`, değiştirilmemiş `r1`):**
  - 11,2 sn'ye kadar Koşu 1 ile aynı tempoda ve hatasız geldi (GAP 6,08 sn). `11,209 sn`'de #10 sol üst 90° köşede (`L90S`) dış sensör `L2=31` ile `SOL_BAS` tetiklendi; dış sensörler 1 stud (8 mm) önde olduğu için o an iki iç sensör beyazdı (`88/79`, `ic_birakti=True`). Yalnızca `26 ms` sonra (`11,235 sn`, robot henüz `1°` dönmüşken) 8 mm gerideki `L1` aynı köşe çizgisini gördü (`l1=8`) ve `dt_y >= 25 ms` şartı sağlanınca `SOL_BIT` dönüşü iptal etti; robot köşeden düz çıkıp `12,023 sn` `DUR_SAHA_DISI` ile durdu (`1112` yoğun kayıt eksiksiz).
  - Kök sebep kesin: 1 stud öndeki dış sensör düzeninde `ic_birakti` t=0'da True olabiliyor; dönüş çıkışı için en az `YAY_MIN_ACI = 15°` ve `YAY_MIN_MS = 55 ms` şartı konmalı. Ayrıca haritada düzlüklerde ~14° hafif yılanlama var (`KP_DC` hafif azaltılıp `K_GYRO` artırılabilir).
- [Antigravity, 2026-11-25] **Pybricks `r1 + 15°/55ms fix` Koşu 1 (`docs/loglar/2026-11-25-pb-v1-fix-kosu1.txt`, pil `8175 mV`):**
  - `YAY_MIN_MS=55`, `YAY_MIN_ACI=15.0`, `YAY_ZORLA_ACI=22.0` eklendi.
  - **KUSURSUZ TUR (`0 kritik olay`):** `BITIS_ADAY` **`29,65 sn`** (`14598 mm`, `1074°`), `29,89 sn` `DUR_HAVADA` (`14708 mm`). `2776` yoğun kayıt (`556` blok, 0 eksik).
  - **4/4 kavşak `K_IPTAL` ile düz geçildi** (yön sapmaları `+1°, +1°, -7°, +3°`), `0` ters dönüş, `0` düzlük düzeltmesi, jiroskop kayması `0°`, #10 sol üst köşe (`11,14 sn`) tertemiz dönüldü. (Not: bitiş çizgisinden hemen kaldırıldığı için DTW `13900 / 14096 mm` gördü.)
  - Sırada: bu sağlam tabanı dondurup **2. vitese** (hedef `~24 sn` -> ardından `~21 sn`) çıkmak için Kuzey'in onayı bekleniyor.
- [Antigravity, 2026-11-25] **Pybricks `r1 + 15°/55ms fix` Koşu 2 (`docs/loglar/2026-11-25-pb-v1-fix-kosu2.txt`, pil `8151 mV`):**
  - **OTOMATİK DOĞRULANMIŞ TEMİZ TAM TUR: `29,86 sn`** (`BITIS_ADAY 29,435 sn`, Kuzey'in fiziksel kronometre ölçümü **`29 sn`**, `DUR_HAVADA 30,004 sn`, `2786` yoğun kayıt / `558` blok, 0 eksik).
  - **0 kritik olay, 4/4 kavşak `K_IPTAL` ile düz geçildi** (`-1°, +2°, -2°, +4°`), `0` ters dönüş, `0` düzlük düzeltmesi, jiroskop kayması `-1°`, son köşe `29,05 sn` (Koşu 1 ile **`0,01 sn`** fark!).
  - Düzeltme sonrası **2/2 arka arkaya kusursuz tur** (`29,65` ve `29,86 sn`).
- [Antigravity, 2026-11-25] **Release `r2-2026-11-25`** yayınlandı (`15° / 55 ms` erken çıkış kilidi + 2/2 kusursuz `~29 sn` tur, 0 kritik olay, 4/4 kavşak düz).
- [Antigravity, 2026-11-25] **2. Vites Koşu 1 (`docs/loglar/2026-11-25-pb-v2-kosu1.txt`, pil `8130 mV`, `76/92` düz, `100/-60/-15/-42` dönüş, `KP 0.36 / K_GYRO 0.15`):**
  - İlk düzlük (`10 L90C`'ye kadar) ip gibi düz (`yaw 0..-2°`) ve `29,86 sn` referansından **`0,32 sn` daha hızlı** (`1,49 sn` vs `1,81 sn`, ~750 mm/s).
  - Ancak sert ters iç teker (`-42%` / `-60%`) yüzünden 1. köşede dönüş `275 ms -> 370 ms` uzadı ve çıkışta duran/geri dönen iç teker hemen hızlanamadığı için robot `+21°` açısal savrulma yaptı (`+86° -> +107°`; 3. köşede `-98° -> -119°`). Bu savrulma karşı dış sensörü tetikleyip sağ-sol pinpon üretti ve `4,3 sn`'de (S viraj çıkışı) çizgiden koptu (`6,1 sn DUR_HAVADA`, `571` örnek eksiksiz).
  - Net ders: `DUZ_MAX_DC=92` ve `KP 0.36 / K_GYRO 0.15` düzlükte süper çalıştı; sorun yalnız `-42%` sert iç ters teker + dönüş çıkışı savrulması. Çözüm (v2.1): iç tekeri sağlam `r2` değerine geri çek (`YAY_IC_NORMAL=0`, `YAY_IC_KESKIN=-20`, `YAY_FREN=-45 / 40 ms`), dış tekeri `%96` tut ve dönüş bitişinde **`25 ms` çıkış karşı-denge darbesi** (duran iç tekere `+95%`, hızlı dış tekere `+20%`) ekleyerek `+21°` çıkış savrulmasını sıfırla.
- [Antigravity, 2026-11-25] **`v2.1` Koşu 1 (`docs/loglar/2026-11-25-pb-v21-kosu1.txt`, pil `8114 mV`, `74/88` düz, hız kontrollü `-100%` fren, çıkış hız eşitleme, `KP 0.36 / K_GYRO 0.15`):**
  - **KUSURSUZ HIZLI TUR (`0 kritik olay`):** **`BITIS_ADAY 27,11 sn`** (`14455 mm`), `27,45 sn` `DUR_SAHA_DISI` (`14643 mm`, `1088°`, `2512` yoğun kayıt eksiksiz). DTW `14011 / 14096 mm` (8,5 cm kala kaldırıldı; `r2` `29,86 sn` turundan son köşede **`-2,29 sn`**, toplamda **`~2,6 sn` daha hızlı**!).
  - **Düzlük kalitesi devrim yarattı:** Düzlük hızı `583 -> 708 mm/s` çıktı, yön salınımı 3-10 kat düştü (`10->9`: `12,7° -> 1,1°`, `8->7`: `10,8° -> 3,0°`, `1->34`: `17,0° -> 7,4°`, `20->19`: `22,6° -> 5,2°`, `13->12`: `11,3° -> 1,6°`).
  - **Bir sonraki 3-4 sn kazanç kaynağı bulundu (`KZD 491-492`):** Düzlükler `20,8 -> 16,8 sn` (`-4,0 sn`) hızlandığı halde dönüş toplamı `9,2 -> 10,5 sn` (`+1,3 sn`) uzadı! Nedeni: `motor.speed()` ~20 ms gecikmeli olduğundan `-100%` fren `v_ic <= 40` olana kadar sürünce iç teker aslında `-360 deg/s` geri hızlanıp erken pivot yaptı (köşeler `60°` yerine `85-90°` döndü). Çözüm (`v2.2`): `-100%` freni `v_ic <= 250 deg/s` (veya max `45 ms`) olunca kesip `brake()`/`hold()` (veya `+10%` yumuşak yay) geç + `DUZ_MAX 88 -> 98%`, `TEMEL 74 -> 82%` (hedef `~22-24 sn`).
- [Antigravity, 2026-11-25] **`scripts/kazak_analiz.py` görsel düzeltmesi (`eae56f2`):** Sıfır olaylı tam turlarda bitişte erken kaldırma yüzünden DTW birkaç cm kısa kalırsa (`BITIS_ADAY` var ve `s_ilerleme >= L - 250 mm`) artık kırmızı "TUR TAMAMLANMADI" yerine yeşil `İLK TUR ~XX.XX sn (Hub)` + şeffaf DTW mesafesi gösteriliyor; `--karsilastir` tablosunda sol sütun başlığı gerçek log adını kullanıyor.
- [Antigravity, 2026-11-25] **`v2.1` Koşu 2 (`docs/loglar/2026-11-25-pb-v21-kosu2.txt`, pil `8095 mV`, değiştirilmemiş `v2.1`):**
  - `8,7 sn`'ye kadar Koşu 1'den bile `~0,1 sn` daha hızlı ve kusursuz geldi (`884` yoğun kayıt eksiksiz).
  - `8,05 sn` #8 iç basamak sağ köşesinde (`2 R90S`) `-100%` fren gecikmesi yüzünden sağ teker **`-390 deg/s`** geri kaçtı, çıkışta da `40 ms` / `+25%` dış teker eşitlemesi yetmeyince robot çizginin sağına **`-18°`** savruldu (`yaw -0.7° -> -18.0°`).
  - Çizgiye yan girerken `8,707 sn`'de #9 sol köşede (`1 L90S`) `L2=24` ile sol dönüş başladı, ancak `8,862 sn`'de (`dyaw=21,6°`, `yaw=+5,7°`) `L2=7` (dış sensör hâlâ siyah!) iken `L1=28` eski/köşe çizgisine değince `SOL_BIT` erken çıktı. Hemen ardından `L2` 60 ms boyunca `0` (gerçek 90° köşe!) okuduğu halde **`YAY_SONRASI_KOR_MM = 45 mm` aynı taraftaki `L2`'yi de kör ettiği için** robot köşeyi dönmeyip düz çıktı (`9,716 sn DUR_SAHA_DISI`).
  - **Üçlü kesin çözüm (`v2.2`):** (1) Freni erken kes (`YAY_FREN_DUR_HIZ: 40 -> 450 deg/s`, `YAY_FREN_MAX_MS: 90 -> 48 ms`) + aktif `brake()` ile iç tekerin `-390 deg/s` geri kaçmasını tamamen önle; (2) Çıkış eşitlemede dış tekeri `0` (`brake`), iç tekeri `+100%` (`65 ms` tavan) yaparak `-18°` çıkış savrulmasını kes; (3) Dönüş bitişinde dış sensör hâlâ siyahken (`dis_n < 45`, `dyaw < 60°`) erken çıkışı engelle VE `YAY_SONRASI_KOR_MM`'yi **yalnız karşı dış sensöre** uygula (aynı taraf asla kör edilmesin).
- [Antigravity, 2026-11-25] **`v2.2` Koşu 1 (`docs/loglar/2026-11-25-pb-v22-kosu1.txt`, pil `8054 mV`, `74/88` düz + üçlü düzeltme + `KAVSAK_IPTAL 38ms/54`):**
  - **EN TEMİZ TAM TUR (`0 kritik olay`):** **`İLK TUR ~27,25 sn (Hub)`** (`BITIS_ADAY 27,260 sn`, `14571 mm`, `1081°`; DTW `13987/14096 mm`, bitişte hemen kaldırıldı; `2479` yoğun kayıt, 0 eksik).
  - **Tarihi çizgi kalitesi:** Tüm pistte en çok sallanan düzlük `19° -> 12°`, ilk düzlük `0,6°`, `2->1` (Koşu 2'de hata olan yer) `11,9° -> 6,0°`, `17 X` kavşağı `+21° -> 0°` (4/4 kavşak `0°, +1°, 0°, +2°`), jiroskop kayması `0°`, ortalama rota yön hatası `2,7°`.
  - **Fizik analizi (27,25 sn -> <= 21 sn yolu):** `v_ic = 0` (`brake()`) ile maksimum dönüş hızı fiziksel olarak `~308 deg/s` (dönüşler `10,1 sn`). `v2.2` temeli ray gibi sağlamlaştığı için artık (1) düz gazı `74/88 -> 86/100` bandına çıkarmak (`~-3,5 sn`), (2) dönüşlerde iç tekeri fren sonrası kontrollü `-20..-25%` ters çekip (`omega ~410 deg/s`) dönüşleri `10,1 -> ~7,5 sn`'ye indirmek (`~-2,5 sn`) ve (3) pili tam doluya (`>8300 mV`) getirmekle `21-22 sn` bandı doğrudan ulaşılabilir.
- [Antigravity, 2026-11-25] **Görsel ayrımı + proje klasörü kaydı + `v2.3` (3. Vites) hazırlandı:**
  - `scripts/kazak_analiz.py` güncellendi: `*_kart.png` artık yalnız numaralı harita + koşu özeti (`Kaynak:` yazısı ve alt tablo kaldırıldı), `*_donusler.png` ise tüm dönüşleri ayrı temiz görsel olarak üretiyor. `.gitignore`'dan `docs/analiz/*.png` çıkarıldı; loglar `docs/loglar/`, görseller `docs/analiz/` altında kalıcı proje dosyası olarak saklanıyor.
  - `main.py` **3. Vites (`v2.3`)** için hazırlandı (henüz çalıştırılmadı, Kuzey'in hazır onayı bekleniyor): `TEMEL_DC=86`, `DUZ_MAX_DC=100`, `DUZ_RAMPA_10MS=4`, `KAVSAK_DC=84`, `K_GYRO=0.16`, `MAX_DUZ_DC=60`, `YAY_DIS_DC=100`, `YAY_IC_NORMAL=-15`, `YAY_IC_KESKIN=-22`, `CIKIS_MAX_MS=55 / CIKIS_DIS_DC=0`.
