# Yarın Okulda Pist Testi ve Donanım Planı (26 Kas 2026)

Bu dosya, 25 Kasım 2026 akşamı yapılan çalışmaların unutulmaması ve yarın okulda robota hemen uygulanabilmesi için hazırlanmıştır. [Antigravity, 2026-11-25]

---

## 1. Bugün Nereden Nereye Geldik? (Gerçek Pist + Simülasyon)

- **Sabah (LEGO SPIKE 3 bellenimi):** En iyi tam tur `41,62 sn`.
- **Pybricks v4.1.3 (`kuzeyking`) ilk geçiş:**
  - `r2` (`surum/r2_29sn.py`): **29,86 sn** (2/2 kusursuz tam tur, kronometre 29 sn, 0 kritik olay, 4/4 kavşak).
  - `v2.2` (`surum/v22_temiz_27sn.py`): **~27,25 sn** (en temiz gerçek koşu, 0 kritik olay, 0,6° düzlük salınımı, 4/4 kavşak `0°, +1°, 0°, +2°`).
  - `v2.3`: `86/100%` düzlükte `800-849 mm/s` tepe hız doğrulandı (1. köşeye `1,33 sn`), ama `-100% / -22%` sert fren tozlu lastikte %31 patinaj yaptı.
  - `v2.4` (`main.py`, yedeği `surum/v24_tamtur_28sn.py`): **28,44 sn** otomatik yeşil tam tur (0 pist çıkışı, 0 patinaj, ama yumuşak fren dönüşleri `12,4 sn`'ye uzattı).
- **Akşam (Dijital İkiz Simülasyonu + `aday_v3.py`):**
  - Gerçek KZD loglarından kalibre edilmiş simülatör yazıldı: `scripts/pybricks_sim.py`.
  - Sıfır rota hafızalı, iki yönde (CCW ve CW) tam simetrik yeni sürüm yazıldı: `aday_v3.py` (mevcut çalışan `main.py`'ye dokunulmadı).
  - Yenilikler:
    1. **12 yuvarlak virajda (`R=100 mm`) ve 45°/60° köşelerde durmadan F1 akışı** (iç teker `+%18` ileri taban; toplam pivot sayısı `29 -> 15`, pivot süresi `12,4 sn -> 3,6 sn`).
    2. **13 sivri 90° köşede hız limitli adaptif IMU patinaj kontrolü (TCS)** (tozlu zeminde patinajı anlık keser, temiz zeminde hızlanır; iç teker `-340 deg/s` altına aşırı geri gitmez).
    3. **Pontryagin Pre-Flare (erken tam gaz çıkış):** Dış sensör yeni çizgiyi gördüğü an iki tekere de `%100 / %100` tam gaz verilir; motor gecikmesi kalan ~18° dönüşü tamamlar ve robot dış tekeri frenlemeden `600+ mm/s` ile çıkar.
    4. **Tavanlı düzlük jiroskopu + sıkı kavşak filtresi + gerçek pist beyaz gürültü tabanı (`DIS_BEYAZ_TABAN = 78`).**
  - **Simülasyon doğrulaması (`20/20` senaryo kusursuz, 0 kritik olay, 4/4 kavşak, `0 ms` pist dışı, Madde 5.6 uyumlu):**
    - Tozlu okul pisti (`8050 mV`, `g=315`): CCW **`23,81 sn`** (DTW `23,98 sn`), CW **`24,32 sn`**.
    - Silinmiş lastik + dolu pil (`8350 mV`, `g=420`): CCW **`21,93 sn`**, CW **`22,15 sn`**.
    - Temiz yarışma zemini + taze pil (`8400 mV`, `g=550`): CCW **`21,64 sn`** (DTW `21,84 sn`), CW **`21,76 sn`** (DTW `21,85 sn`).
    - Sensör çubuğu `+20 mm` (2,5 stud) öne alındığında (`105 mm`, aynı 88 mm tekerlek): CCW **`21,14 sn`**, CW **`21,29 sn`**.

---

## 2. Yarın Okulda Adım Adım Yapılacaklar Listesi

> Güvenlik kuralı: Robotu Kuzey "hazır" demeden asla hareket ettirme.

### Adım 1: 2 Dakikalık Hazırlık (Mekanik ve Bakım)
- [ ] **Pil:** Hub bataryasını tam dolu hâle getir (hedef `>= 8300 mV`; bugünkü testlerde `8000 mV`'ye düşmüştü).
- [ ] **Lastik temizliği:** İki tahrik lastiğini nemli bez veya koli bandıyla tozdan arındır (tutunma tavanını `262 deg/s`'den `380+ deg/s`'ye çıkarır).
- [ ] **Arka destek kontrolü:** Arka desteğin (kızak/küçük teker/top) yan sürtünme yapıp dönüşü yavaşlatmadığını kontrol et.
- [ ] **Sensör yüksekliği ve yerleşimi:** 4 renk sensörünün zemine yakın ve sabit olduğunu, kabloların sürtmediğini kontrol et.

### Adım 2: İlk Gerçek Pist Testi (`aday_v3.py`, mevcut 88 mm donanımla)
- [ ] Gerekirse önce pistte hızlı kalibrasyon doğrula (`tests/oto_kalibre.py` ile siyah/beyaz değerleri değişmiş mi bak).
- [ ] `aday_v3.py` kodunu `kuzeyking`'e yükle (`pybricksdev run ble --name kuzeyking aday_v3.py` veya `--no-start` ile flash'a at) ve logu `docs/loglar/2026-11-26-pb-v3-kosu1.txt` olarak kaydet.
- [ ] **Test 1 (CCW):** Normal yönde 1 tam tur at, bitişi 30-40 cm geçince kaldır (veya ok tuşuna bas) ki DTW otomatik tam tur süresini net ölçsün.
- [ ] **Test 2 (CW):** Aynı kodu hiç değiştirmeden ters yönde (saat yönü) 1 tam tur dene (Madde 5.5 kuralı gereği).
- [ ] `scripts/kazak_analiz.py` ile iki temiz görseli (`*_kart.png` ve `*_donusler.png`) üretip `docs/analiz/` içine kaydet.

### Adım 3: Gerçek KZD Loguna Göre İnce Ayar
- [ ] Gerçek pistte 12 yuvarlak virajda taşma veya fazla yavaşlama varsa `KP_DIS` (`3.15`) ve `F1_OM_ESIK` (`275`) ince ayarla.
- [ ] Sivri 90° köşelerde patinaj veya erken/geç Pre-Flare varsa `TCS_ALT_ORAN` (`0.73`), `V_IC_MIN_DEG` (`-340`) ve `PREFLARE_MIN_ACI` (`50`) ince ayarla.
- [ ] `aday_v3.py` gerçek pistte `v2.4`'ü net geçip stabilleşince Kuzey onayıyla `main.py` yapıp yeni release etiketi at.

---

## 3. Donanım İyileştirme Seçenekleri (Yarışma Kuralları Dahilinde)

**Şartname sınırı (Madde 4.1 & 5.10):** Max `25 x 25 x 25 cm`, max `1000 g`, yalnız orijinal lisanslı LEGO parçaları ve LEGO onaylı batarya. Eşitlikte daha hafif robot kazanır.

1. **Sensör çubuğunu +20 mm (+2,5 stud) öne alma (`85 mm -> 105 mm`, sıfır yeni parça):**
   - Simülasyonda aynı 88 mm tekerlekle **`~0,5 sn`** net kazanç verdi (`21,64 -> 21,14 sn`). `115+ mm` GAP'ı bozduğu için sınır `105 mm`.
2. **Ağırlık merkezini tahrik aksına yaklaştırma + hafifletme:**
   - Ağırlığın tahrik tekerleri üstünde olması lastik tutunmasını artırır (patinajı azaltır), şasinin hafiflemesi hem ivmelenmeyi hem fren mesafesini doğrudan iyileştirir (ve Madde 5.10 eşitlik avantajı sağlar).
3. **Arka destek sürtünmesini düşürme (düşük sürtünmeli çift nokta destek):**
   - Rakip 21,55 sn robotunda iki arka noktada serbest dönen küçük destek var; ileri-geri sallanmayı (pitch) sıfırlayıp dönüşte yanal sürtünmeyi azaltır.
4. **Hız tavanını yükseltme (88 mm 1:1 fiziksel tabanı `19,06 sn`):**
   - **Daha büyük LEGO tekerlek (~94-100 mm, ör. 94,8 mm motosiklet / büyük Technic teker):** 1:1 doğrudan tahrikle tork kaybı çok az, `+8%..+14%` tepe hız -> simülasyonda **`~19,5 - 20,3 sn`**.
   - **Hafif dişli oranı (~1,2x - 1,4x, ör. 24T -> 20T = `1,20x` veya 28T -> 20T = `1,40x`):** Mevcut 88 mm tekerlekle hızı `1050-1200 mm/s` bandına taşır; boşluk (backlash) ve ekstra ağırlık/sürtünme yapmaması için sağlam çift yataklama gerekir.
5. **İz genişliği (iki teker arası mesafe) ayarı:**
   - Mevcut iz genişliği `~147 mm`. İz genişliğini `~120-130 mm`'ye daraltmak aynı teker hızıyla açısal dönüş hızını (`omega = delta_v / iz`) doğrudan **+%13..+%20** artırır (90° köşeler daha hızlı döner), sadece ağırlık merkezi alçak tutularak devrilme/sallanma engellenmelidir.

---

## 4. Önemli Dosya Yolları

- Yeni aday kod (yarın yüklenecek): `aday_v3.py`
- Mevcut çalışan kod (dokunulmadı, `v2.4`): `main.py`
- Çalışan yedekler: `surum/r2_29sn.py`, `surum/v22_temiz_27sn.py`, `surum/v24_tamtur_28sn.py`
- Dijital ikiz simülatör: `scripts/pybricks_sim.py`
- Analiz ve görsel script'i: `scripts/kazak_analiz.py`
- Gerçek loglar: `docs/loglar/`
- Simülasyon logları: `docs/loglar/sim/`
- Kalıcı görseller: `docs/analiz/`
- Proje günlüğü: `AGENTS.md`
- 3D LeoCAD tasarımları (26 Kas 2026):
  - **GÜNCEL ANA ROBOT (ÖNERİLEN) Boğaziçi 4 "Temiz Roket" (`1,40x` yatay `28T->20T` minimalist dişli roket):** **`100` parça** (`7` yapım adımı, `22` parça türü, %100 resmi SPIKE Prime `45678+45680`, sıfır yarım burç `4265c`), **`621,8 g`**, **`152,0 x 95,9 x 223,6 mm`**, iz `128,0 mm` (`5,0 mm` lastik boşluğu), 4 sensör tek düz hizada `+104,0 mm` (`+-16 / +-40 mm`, ortada 1 stud `32523` kirişle %100 pinli montaj, `8,31 mm` yükseklik, `39793 + 11L` ön gergili), ortada tek arka çelik bilye (`+0,51 mm` zemin farkı), `CoM = -22,1 mm`, **`%76,9` tahrik / `%23,1` arka bilye (`a_tip = 4,28 m/s²`)**, `scripts/cad_dogrula.py` ile **0 hata, 0 çarpışma, 0 boşta/hayalet pin**: `docs/tasarim/bogazici4_temiz_roket.mpd`, `docs/tasarim/bogazici4_parca_listesi.md`, `docs/tasarim/render/v4_*.png`.
  - **Yayınlanan en iyi mevcut robot sürümü (GitHub Release `r3-2026-11-26`):** `main.py` (`surum/v25_temiz_26sn.py`, gerçek pist `26,69 sn` DTW tam tur, 0 olay, 4/4 kavşak düz, 0 patinaj).
  - *(Arşiv eski modeller: `docs/tasarim/bogazici3_disli_roket.mpd` [154 parça, karmaşık/pin hatalı olduğu için yerine Boğaziçi 4 geçti], `docs/tasarim/bogazici3_1to1_hiz.mpd` [1:1 yedek].)*
