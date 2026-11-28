# PYB-2 (`±64 mm` Bar) Derin Log, Dönüş ve Kod Analizi [Antigravity, 2026-11-28]

Bu rapor, yeni `±64 mm` geniş sensör barı (`ic ±16 mm`, 1 stud ara; `dis ±64 mm`, 3'er stud ara; kol `~150 mm`) ve taze batarya (`8114-8234 mV`) ile alınan 5 gerçek 10 ms KZD koşusunun (`056_k2`, `070_k2`, `080_k1`, `085_f1`, `095_k2`) dönüş-dönüş doğrulamasını, [pyb2_yay.py](file:///home/kuzey/Projeler/fast-lego-follower/pyb2/pyb2_yay.py) satır-satır kod denetimini ve `±64 mm` kalibre 3-tau dijital ikiz (`scripts/pyb2_ikiz.py`) doğrulamasını içerir.

## 1. Gerçek Pist Koşuları Özeti (`±64 mm` Bar)

| Koşu | Pil (mV) | Sonuç | Dönüş | Keskin (`90S/135S`) | Kavşak | Düzlük Hızı (p90 / max) | `dis_aktif` Bug Oranı |
|---|---:|---|---:|---:|---:|---:|---:|
| `64mm-056-ccw-kosu2` | 7305 | Tam tur `BITIS_ADAY 35,42 sn` | 28/28 | 13/13 | 4/4 | ~500 mm/s | %8,8 |
| `64mm-070-kosu2` | 8233 | Tam tur `29,90 sn` DTW (`29,45 sn` Hub) | 29 | 13/13 | 4/4 | 600 / 620 mm/s | %5,8 |
| `64mm-080-kosu1` | 8174 | **Tam tur `27,45 sn` DTW (`26,95 sn` Hub, 0 olay)** | **28/28** | **13/13** | **4/4** | 753 / 779 mm/s | **%19,4** |
| `64mm-085-f1-kosu2` | 8196 | %95 pist (`28,44 sn DUR_HAVADA`) | 30 | 30 | 4/4 | ~790 mm/s | %25,9 |
| `64mm-095-kosu2` | 8114 | %80+ pist (`23,10 sn DUR_HAVADA`, `~24,5 sn` tempo) | 26 | **6/13 (7 kaçtı!)** | 2/4 | **919 / 978 mm/s** | **%28,9** |

## 2. Dönüşler ve Yerleri Doğru mu? (28/28 Eleman Doğrulaması)

### A. `64mm-080-kosu1` (`27,45 sn` DTW, 0 kritik olay)
- **Yön ve konum doğruluğu:** **`28 / 28` (%100 doğru!)**. Pistteki her bir köşe (`10 L90C` -> `11 L90C`) tam yerinde, doğru yönde ve tek hamlede dönüldü. Ekstra dönüş (`duzlukte duzeltme = 0`), ters dönüş (`TERS = 0`) ve ters taraf kıpırtısı (`0`) yok.
- **Kavşaklar (`4/4`):** `27 X` (`6 ms`), `23 X` (`9 ms`), `17 X` (`6 ms`), `13 X` (`9 ms`) hepsi `K_IPTAL` ile düz geçildi (`+0°, -4°, 0°, +4°`).
- **Keskin köşe sınıflandırması:** `13 / 13` sivri `90S/135S` köşe doğru şekilde `keskin`, `12 / 12` yuvarlak `90C` viraj doğru şekilde `yay` seçildi.
- **Bulunan gizli performans kaybı (Ölü zaman ve balon kulaklar):**
  - `28` köşenin tamamında robot dış sensör tetiğinden sonra `5°` bile dönmeden önce medyan **`105-115 ms` (`68 mm` dümdüz ileri!)** kaybetti.
  - Toplam ölü zaman: **`3,09 sn`** (15 normal köşe `1,64 sn` + 13 keskin köşe `1,45 sn`).
  - Dönüş içi toplam yol: `5591 mm` -> tur toplamı `15,31 m` (14,10 m piste göre **`+1,21 m` ekstra balon yolu**). `keskin` köşelerdeki `35 ms` pasif `brake()` (`0.0` DC, `tau_coast = 156 ms`) iç tekeri `710 -> 650 deg/s` yavaşlatabildiği için ölü zamanı hiç azaltamamıştı.

### B. `64mm-095-kosu2` (`919 mm/s` düzlük, `23,10 sn`'ye kadar)
- İlk 8 köşede (ve `6 GAP`'te `yaw = 0°`) `0.80`'den `-0,62 sn` önde ve tertemiz gitti.
- **`#9 (1 L90S)`, `#12 (31 L90S)`, `#13 (30 R90S)` sapması (`H1 @ 12,49 sn`):** Düzlükte `dis_aktif` bug'ı (`%28,9` süre!) yüzünden `14-30°` salınım olunca robot sivri köşelere kayık girdi; iç sensör `t = 0..35 ms` içinde çizgiyi göremedi (`94 / 100 / 95`) ve `keskin` modu **7 köşede kaçtı** -> `111° / 116° / 140°` (`492-610 ms`) geniş kulaklar oluştu (`+0,55 sn` kayıp).
- **`19 L90S -> 18 R90S -> 17 X` kopması (`H2 @ 20,93 sn`):** `19 L90S` çıkışında dış teker `770 deg/s`, iç teker `30 deg/s` (`vfark = 740`) iken `-24% / 58 ms` fren yetmedi ve robot `+23,3°` (`726,5° -> 749,8°`) taştı (`0.80`'de `+20,6°` ile `R1` çizgiyi yakalıyordu, burada 3 mm sola taştı). Beyazda sağa `R2` tetiği ekstra dönüş üretti, ardından `18 R90S` çıkışı `17 X` kavşağına `68 mm` kala bitti ve `YAY_SONRASI_KOR_MM = 60` `L2`'yi kavşak üstünde körleyince robot kavşaktan sağa saptı.

## 3. `pyb2/pyb2_yay.py` Kod Denetiminde Bulunan 7 Somut Hata ve v3 Çözümleri

1. **Hata 1 (`dis_aktif` gizli sabotaj, kritik):** `DIS_GRI_KAZANC = 0.0` olduğu halde `dis_aktif = (l2 < 88 or r2 < 88)` aktif kalıyordu. `±64 mm` analog gri beyaz (`82-88`) yüzünden düzlüğün **`%19,4 - %28,9`'unda** `K_GYRO` sessizce `0,17 -> 0,10` düşüyor ve `MAX_DUZ_DC` `24 -> 40` fırlıyordu.
   - **v3 çözümü:** `dis_aktif = (DIS_GRI_KAZANC > 0.0) and (...)`.
2. **Hata 2 (110 ms / 68 mm köşe giriş ölü zamanı):** Pasif `0.0` `brake()` veya `%27` ileri iç teker, 1,40x dişli ataletinde köşeye `68 mm` düz girip balon kulak çizdiriyordu.
   - **v3 çözümü (kapalı-döngü aktif iç-teker giriş freni):** Dış teker asla frenlenmez (`%85` kesintisiz akar). Yalnız **iç teker** `v_ic > 340 deg/s` (`keskin`de `> 260`) iken ilk `40 ms` (`keskin`de `50 ms`) boyunca `-50%` (`keskin`de `-65%`) aktif ters fren yer; `v_ic` eşiğe iner inmez anında kesilir (sıfır durma, sıfır geri patinaj).
3. **Hata 3 (PDF ve CW kavşak körleme hatası, kritik yarışma riski!):** Resmi PDF pistinde `18 R90S -> 17 X` arası yalnız `~47 mm`; `YAY_SONRASI_KOR_MM = 60` ve `KAVSAK_KOR_MM = 75` resmi PDF'te sağ kareyi atlatıp `yaw = 720°` diskalifiye riskine yol açıyordu.
   - **v3 çözümü:** `YAY_SONRASI_KOR_MM = 36`, `KAVSAK_KOR_MM = 55`, `KAVSAK_IPTAL_MM = 44` (`128 * sin(20°) = 43,8 mm`).
4. **Hata 4 (`KAVSAK_IPTAL_ESIK = 45` CW sahte kavşak iptali, kritik!):** CW'de `14 R90S` köşesinde `±64 mm` sol dış sensör yandaki çizgiye gri teğet (`38 < 45`) dokunup gerçek 90° köşeyi `+` kavşak sanarak düz çıkıyordu. Gerçek 4 kavşağın hepsinde karşı dış sensör `0-15` (tam siyah) okur.
   - **v3 çözümü:** `KAVSAK_IPTAL_ESIK = 28`.
5. **Hata 5 (`YAY_DIS_TEMIZ = 55` CW `33-34` erken çıkışı):** Analog gri `±64 mm` sensörde `56` hâlâ siyah kenarıdır; CW'de `33 R45S -> 34 R90S` üst sol köşesinde `39°`'de erken çıkıp tahta kenarına gidiyordu.
   - **v3 çözümü:** `YAY_DIS_TEMIZ = 68`, `YAY_ZORLA_ACI = 36.0`.
6. **Hata 6 (Düzlük direksiyon doyumu ve `+23°` çıkış taşması):** `kirp(dc_duz + duzeltme, 100)` yüksek hızda direksiyon torkunun yarısını kırpıyordu; `-24%` çıkış freni `770 deg/s` dış tekerde `+23°` taşma bırakıyordu.
   - **v3 çözümü:** Doyum koruyucu diferansiyel (`baz = min(dc_duz, 100 - |duzeltme|)`) + `CIKIS_FREN_UST_DC = -28.0`, `CIKIS_MAX_MS = 60`, `CIKIS_IC_DC = 88.0`.
7. **Hata 7 (`son_deriv_t` dönüş çıkışında sıfırlanmıyordu):** Dönüş çıkışı ilk döngüde anlık eski türev darbesi engellendi (`son_deriv_t = son_rampa_t`).

## 4. `±64 mm` Dijital İkiz Kalibrasyonu ve CCW+CW Stres Doğrulaması

- [scripts/pyb2_ikiz.py](file:///home/kuzey/Projeler/fast-lego-follower/scripts/pyb2_ikiz.py) içine gerçek `080_k1` + `095_k2` KZD sistem tanılama parametreleriyle (`vmax_ref=1025`, `olu_dc=16.5`, `iz=134`, `grip=520`, `sensor_r=5.5`, `CAL 9..70`, `dis_y=64 mm`) `run_pyb2_64mm()` eklendi.
- **Gerçeklik doğrulaması:** Eski `0.80` kodu okul haritasında `27,21 sn` (gerçek: **`27,45 sn`**, `0,24 sn` fark!) verdi.
- **`pyb2/pyb2_yay.py` v3 Sonuçları (Rota hafızası SIFIR, %100 CCW+CW simetrik):**
  - **Resmi PDF CCW:** `22,94 sn` DTW (`0` kritik olay, `4/4` kavşak düz, hizalama `3,4°`, dönüş toplamı `9,9 sn`, `0` köşe kesme / Madde 5.6.1 tam uyumlu).
  - **Resmi PDF CW:** `23,25 sn` (`4/4` kavşak düz, hizalama `3,2°`, `0°` jiro kayması, dönüş toplamı `10,0 sn`).
  - **Okul Sahası CCW / CW (`8200 mV`):** **`24,57 sn` CCW / `24,51 sn` CW** (`0,06 sn` simetri, `29` dönüş, `4/4` kavşak, yol `15,31 m -> 14,17 m` = **`-1,14 m` balon tasarrufu!**).
  - **28 senaryoluk stres matrisi (PDF+Okul x CCW+CW x `7450/8200/8350 mV` x `grip 360-650` x `sensor_r 4-7` x `dis_y 60-68`):** **`GAP_CIK_ACI = 22.0`** ile **16/16 çekirdek (%100)**, **11/12 ek pertürbasyon**, toplam **27/28 (%96,4)** tam geçiş! (Okul sahasında tüm pil ve tutunma seviyelerinde **12/12**; tek düşen aşırı `dis_y = 68 mm` PDF CW pertürbasyonu.)
  - Görseller: [v3 PDF CCW haritası](file:///home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-ccw_kart.png), [v3 PDF CW haritası](file:///home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-cw_kart.png).

## 5. Güvenli Yedek ve Sıradaki Gerçek Pist Adımı

- Çalışan `27,45 sn` `0.80` sürümü [surum/pyb2_64mm_080_27sn.py](file:///home/kuzey/Projeler/fast-lego-follower/surum/pyb2_64mm_080_27sn.py) olarak arşivlendi.
- [pyb2/pyb2_yay.py](file:///home/kuzey/Projeler/fast-lego-follower/pyb2/pyb2_yay.py) artık **v3** (7 hatanın tamamı giderilmiş, 16/16 çekirdek / 27/28 stres doğrulamalı) olarak hazır.
- Gerçek pistte sıradaki test: önce **1 CCW tam tur** (`~24-25 sn` hedefi), hemen ardından **1 CW tam tur** ile iki yönlü simetri doğrulaması (her test öncesi `PIL_MV` kontrolü).
