# 20 Saniye Altı Planı (27 Kasım 2026, Claude Code)

Amaç: Fibonacci LLF pistinde (14,096 m) **ham tur süresi 20 saniyenin altı**, kusursuz (0 ceza).
Süre: cumartesi + pazar, pazartesi sabah yola çıkış.
Bu belge plan ve mantık taslağıdır; gerçek kod içermez.

---

## 1. Kısa sonuç

- **20 saniyenin altı ancak iki şey birlikte olursa mümkün: dişli (1,29x ile 1,4x arası) VE yay tarzı köşe dönüşü.**
  - Dişlisiz (kuzeyking): ideal hesapta bile ~20,3-20,6 sn. Gerçekte 23,5 sn yapıyoruz.
  - Dişli + fren ve yerinde dönüş (pivot, Kazak tarzı): ideal hesapta ~22,5 sn. Dişli tek başına yetmiyor.
  - Dişli + yay tarzı: ideal hesapta ~15-16 sn. Gerçekçi beklenti **~18-19 sn**.
- **Teker aralığını açmak yay tarzında zararlı** (~1,5 sn yavaşlatıyor). Mevcut aralıkta kalın, hatta biraz dar daha iyi.
- **Sensör kolunu uzatmak az ama gerçek fayda sağlıyor.** Asıl katkısı geometri değil, fren için zaman ve mesafe kazandırması. 150 mm yeterli.
- **Sensör barı genişlemeli:** dış sensörler ±48'den ±56 mm'ye.
- **Ana robot olarak PYB2 doğru seçim** (uzun kol, 1,4x dişli, ağırlık arkada, arka bilye). Senin kusursuz çalışan yumuşak 90 derece dönüş testin bu planın çekirdeği.
- **kuzeyking'e dokunulmuyor.** Yarışmada güvence o.

**Unutulmaması gereken (Şartname 5.8):** kusursuz tur **5 saniye bonus** alıyor. kuzeyking'in 23,5 sn'lik kusursuz turu puan olarak **~18,5 sn** ediyor. Hataya mal olan her hızlanma denemesi 10 saniyelik fark yaratır: bonus kaybı + 5 sn ceza. Güvenilirlik hızdan değerli.

---

## 2. Fizik bütçesi: hangi fikir ne kazandırır

### 2.1 Model

Pistin gerçek eleman listesi kullanıldı (`saha_olcu.json`: 34 eleman; 13 keskin 90°, 2 adet 45°, 2 adet 60°, 12 yuvarlak R≈112 mm köşe, 4 kavşak, 1 GAP; düzlük uzunlukları 64-1072 mm).
Her noktada hız şunlarla sınırlı:
- Tepe hız: dolu pil ve 1:1'de 0,84 m/s (sahada ölçülen 826-844 mm/s), dişliyle k katı.
- Köşede dış teker sınırı: robot merkezinin hızı = tepe hız / (1 + iz / (2 × yay yarıçapı)).
- Tutunma: merkez hızı ≤ √(μ·g·R), μ = 0,6 (0,4 ve 0,9 da denendi).
- Hızlanma ~4 m/s² / k, fren ~6 m/s² / k.

Keskin köşede yay yarıçapı sensör kolu uzunluğu kadar; komşu düzlükler kısaysa daha küçük.
Model **sıralama aracıdır, süre tahmini değildir.** kuzeyking ile kalibre edildi: model 20,6 sn, gerçek 23,8 sn, yani gerçek ≈ model × 1,15.

### 2.2 Sonuçlar (ideal kontrol, saniye)

| Dişli | Kol | İz 120 | İz 136 | İz 143 | İz 200 |
|---|---|---|---|---|---|
| 1:1 | 130 | 19,9 | 20,4 | 20,6 | 22,3 |
| 1:1 | 150 | 19,8 | 20,3 | 20,5 | 22,2 |
| 1,20x | 150 | 16,8 | 17,2 | 17,4 | 18,9 |
| 1,29x | 150 | 15,7 | 16,1 | 16,3 | 17,8 |
| 1,40x | 150 | 14,6 | 15,0 | 15,2 | 16,6 |
| 1,40x | 180 | 14,5 | 14,9 | 15,1 | 16,5 |

Pivot tarzı (keskin köşede fren + yerinde dönüş):

| Dişli | İz | Pivot hızı | Tur |
|---|---|---|---|
| 1:1 | 143 | 286°/s | 26,9 |
| 1:1 | 143 | 401°/s | 25,5 |
| 1,40x | 143 | 401°/s | 22,5 |
| 1,40x | 200 | 516°/s | 22,4 |

Gerçekçi beklenti (× 1,15-1,25 kontrol kaybı):

| Yapı | Gerçekçi |
|---|---|
| kuzeyking (1:1) | 23-24 sn (zaten bu) |
| 1,20x + yay | 19,8-21,5 sn |
| 1,29x + yay | 18,6-20,2 sn |
| **1,40x + yay** | **17,3-18,8 sn** |

### 2.3 Fikir fikir değerlendirme

**Dişli (en büyük kazanç).** 1,4x tepe hızı ~1,18 m/s'ye çıkarıyor. Yay tarzında köşe hızı da aynı oranda artıyor, çünkü sınır dış teker hızı.
Bedeli:
- Hızlanma ve fren 1,4 kat zayıf; köşe çıkışında savrulma artar (pyb-3'te +20..31° görüldü).
- 1,4x'te köşe hızı tutunma sınırına yaklaşıyor. 150 mm yayda yanal ivme ~4,4 m/s², μ en az ~0,45 olmalı. **Lastik temizliği 1,4x'te kritik.** μ = 0,4'te model 1,4x'i ~0,8 sn yavaşlatıyor; 1,29x'i neredeyse hiç etkilemiyor.
- Not: dişli yalnızca tavanı belirliyor. 1,4x robot %72 güçte kuzeyking hızında gider. Başta güç düşük tutulup kademeli artırılabilir.

**Yay tarzı dönüş (zorunlu).** Pivotta robot her keskin köşede ~0,15 m/s'ye kadar duruyor. 17 köşe × ~0,4 sn kayıp, hiçbir dişli bunu kurtarmıyor.
Yayda robot köşeyi ~0,8 m/s ile alıyor. 150 mm yarıçaplı yayda iç tekerin hızı dış tekerin **~%38'i**. Yuvarlak köşede (R≈112) **~%24'ü**. İç teker ileri dönüyor, durmuyor, geri gitmiyor. Senin "iç tekeri azıcık hareket ettirerek yumuşak dönüş" fikrin tam olarak bu.

**Sensör kolu uzunluğu.**
- Geometri kazancı küçük (130 → 180 mm: ~0,2 sn).
- **Asıl katkısı fren mesafesi.** Robot köşeyi kol uzunluğu kadar önceden görüyor. 1,4x'te 1,18 m/s'den 0,81 m/s'ye inmek için ~85 mm fren + ~25 mm tepki gerekiyor. 150 mm kol bunu karşılıyor, 130 mm sınırda.
- Daha uzunu (180+): art arda köşelerde (aralarında 64-120 mm olan yerler var) sensörler bir sonraki köşeyi aks bir öncekini bitirmeden görüyor ve kod karmaşıklaşıyor. Antigravity'nin simülatöründe uzun kol GAP'ı da bozmuş.
- **Öneri: 150 mm'de kalın.**

**Teker aralığı (iz).** Yay tarzında **zararlı.** Aynı yarıçapı dönerken dış teker daha hızlı dönmek zorunda kalıyor: 136 → 200 mm, ~1,5 sn kayıp. Geniş iz yalnızca pivot tarzında (Kazak robotu) işe yarıyor, çünkü orada sınır patinaj.
**Öneri: 120-136 mm. PYB2'nin 136 mm'si iyi.**

**Sensör barı genişliği.** Yayın ortasında yeni çizgi barın dışına çıkıyor; ancak dönüşün son ~30 derecesinde barın altına geri giriyor. Bar ne kadar genişse çizgi o kadar erken görülür.
**Öneri: dış sensörler ±56 mm (birer stud dışarı). İç sensörler ±16 mm kalsın.**

**Pil ve lastik.** Hız doğrudan pil voltajına bağlı (`dc()`). Her koşuda dolu pil (≥ 8300 mV). Lastik silmek dönüş hızını %29 artırmış (kuzeyking ölçümü).

**Küçük ya da orta motor.** Yaramaz. Orta motor yüksüz ~%5 hızlı ama torku düşük; köşe frenlemesi ve hızlanması kötüleşir.

---

## 3. Kurallar (eski şartname, Ocak 2026)

| Madde | Ne diyor | Planda anlamı |
|---|---|---|
| 4.1 | 25×25×25 cm, en fazla 1000 g, yalnız orijinal LEGO parçaları | Dişli serbest; SPIKE dışı LEGO tekerler de serbest |
| 5.5 | Hakem her turda yönü değiştirebilir | **Her sürüm iki yönde de kanıtlanmalı** |
| 5.6 | Robotun tamamı çizgiyle teması kaybederse +5 sn | Sensörler hep çizgi üstünde kalmalı |
| 5.6.1 | Köşe kesmek, çizginin içinden dönmek, kavşakta kestirme = tur geçersiz | Yay yarıçapı kol uzunluğunu geçmemeli; sensör barı çizgiyi bırakmamalı |
| 5.8 | Kusursuz tur = 5 sn bonus | Güvenilirlik hızdan değerli |
| 5.10 | 3 tur, en iyisi sayılır | 1. turda garanti, 2. ve 3. turda risk |

**Organizasyona sorulacak:** turlar arasında robot ya da program değiştirilebilir mi? Değiştirilemiyorsa yarışmaya tek robotla girilir; karar kuralı (bölüm 6) buna göre.

---

## 4. Robot: "Yay Roketi" (PYB2 tabanlı)

| Özellik | Değer | Gerekçe |
|---|---|---|
| Motor | 2 × büyük motor, `dc()` ile | En yüksek tork ve hız |
| Dişli | **1,40x (28T → 20T)**; yedek olarak 1,29x (36T → 28T) | 20 altının anahtarı. 1,4x tutunmada zorlanırsa 1,29x'e geçilir |
| Teker | 88 mm, temiz | |
| İz | 120-136 mm (PYB2: 136) | Yay tarzında dar iz hızlı |
| Sensör kolu | **150 mm** (aks → sensör ışığı) | Fren mesafesi yeterli, art arda köşeler yönetilebilir |
| Sensör barı | İç ±16, **dış ±56 mm** (şu an ±48) | Yayda çizgi daha erken görünür |
| Sensör yüksekliği | ~8 mm, 4 sensör aynı hizada, kol esnemiyor | Kalibrasyon sabit kalsın |
| Ağırlık | Hub ve motorlar aksın arkasında, arka bilye; tekerlerde ~%75 | Tutunma. PYB2'deki "forklift" düzeni doğru |
| Toplam ağırlık | Mümkün olduğunca hafif (< 650 g) | Daha iyi fren ve hızlanma |

**Abdullah için değişiklik listesi:**
1. Dış iki sensörü birer stud dışarı al (±48 → ±56 mm).
2. Kolun esnemediğini kontrol et: sensör ucuna parmakla bastırınca oynamamalı.
3. Dişli boşluğunu kontrol et; çift yataklama sağlam olsun.
4. **Hiçbir ölçüyü tahmin etme, cetvelle ölç ve yaz:** aks → sensör ışığı mesafesi, iki tekerin orta çizgileri arası, sensörlerin yanal konumları. Kod bu sayılarla çalışacak.
5. Yedek: 1,29x dişli kutusunu hazır tut (gerekirse hızla takılır).

---

## 5. Kod mantığı (taslak, gerçek kod değil)

Temel: kuzeyking'in sahada kanıtlanmış iskeleti (Pybricks, `dc()`, 2 ms döngü, jiroskop, KZD kaydı, analiz araçları) ve senin PYB2 dönüş testi. Değişen asıl şey **köşe**.

### 5.1 Durumlar

```
TAKİP  ->  KÖŞE_ADAYI  ->  YAY  ->  ÇIKIŞ  ->  TAKİP
              |                \
              v                 -> KURTAR (açı sınırı aşıldı)
           KAVŞAK
TAKİP  ->  BOŞLUK (GAP)  ->  TAKİP
her durumda: SAHA_DIŞI / HAVADA / SÜRE  ->  DUR (kaydı dök)
```

### 5.2 Her döngüde (2 ms)

```
dört sensörü oku, kalibre et (0 = siyah, 100 = beyaz)
jiroskoptan yön ve dönüş hızını al
pil voltajını başta bir kez oku, güç ölçeği = referans_voltaj / pil (sınırlı)
kaydet (her 5 döngüde bir: zaman, durum, 4 sensör, 2 güç, 2 teker hızı, yön, yol)
güvenlik: bir sensör 150 ms yüzey görmüyorsa -> DUR; dördü birden -> HAVADA
```

### 5.3 TAKİP (düzlük)

```
çizgi konumu = iç sensörlerin farkı + dış sensörlerin gri bölgesinin katkısı (yalnızca yön için)
dönüş komutu = P × konum + D × konumun değişimi - jiroskop_kazancı × dönüş hızı
eğer iki iç sensör de beyaz ve çizgi en son bir taraftaysa:
    en fazla 60 mm boyunca o tarafa hafif dön (iç sensör hafızası)
    sonra: çizginin en son görüldüğü yönü jiroskopla tut (yön kilidi)
hız: düzlükte tepe hıza doğru rampa
eğer bir dış sensör koyu siyah (eşik ~30) -> KÖŞE_ADAYI
```

### 5.4 KÖŞE_ADAYI ve KAVŞAK (gecikmesiz)

```
köşe tarafı = siyah gören dış sensörün tarafı
YAY'a HEMEN başla (bekleme yok: 18-25 ms bekleme kuzeyking'de ve 4 sensörlü robotta köşeyi kaçırttı)
ilk ~35-40 ms içinde karşı dış sensör de siyah görürse:
    bu bir kavşak -> yayı iptal et, yönü düzelt, düz geç
    sonraki 40-50 mm boyunca dış sensör tetiklerini yok say (kavşak körlüğü)
```

### 5.5 YAY (çekirdek: senin yumuşak dönüş testin)

```
hedef yay yarıçapı R = kol uzunluğu (150 mm). Ölçülmüş iz b ile:
    iç/dış teker oranı = (R - b/2) / (R + b/2)   (~0,38; yuvarlak köşede ~0,24)
köşe hızı hedefi = tepe hız / (1 + b / 2R)       (~tepe hızın %69'u)

giriş:
    eğer şu anki hız > köşe hızı hedefi: kısa aktif fren (iki teker ters güç ~30-45 ms)
    sonra: dış teker tam güç, iç teker ileri (oran kadar)

yay boyunca (her döngü):
    hedef dönüş hızı = robot hızı / R
    iç teker gücünü JİROSKOP ölçümüne göre ayarla:
        jiroskop hedeften yavaş dönüyor -> iç tekeri biraz kıs
        hızlı dönüyor -> iç tekeri biraz aç
    (motor.speed() 20-30 ms gecikmeli; jiroskop anlık. Yayı jiroskopla yönet.)
    hangi sensörün çizgiyi ne zaman gördüğünü kaydet

bitiş (hangisi önce gelirse):
    a) dönülen açı >= 30° VE yakın iç sensör çizgiyi gördü (siyah ya da gri)
         -> 45/60 derecelik köşe ya da çizgi erken döndü: ÇIKIŞ
    b) dönülen açı >= (90° - motor gecikmesi payı ~10-15°) VE çizgi barın altında (herhangi bir sensör gri/siyah)
         -> 90 derecelik köşe tamam: ÇIKIŞ
    c) karşı dış sensör siyah gördü (çizgi iç boşluktan geçip öbür tarafa vardı) -> ÇIKIŞ, hafıza o tarafa
    d) dönülen açı >= 95° ve hiçbir sensör çizgiyi görmüyor (GAP köşesi)
         -> YÖN_KİLİDİ: yay başı + 90° yönünü tut, düz git (kesikli çizgiyi bulacak)
    e) dönülen açı >= 135° -> KURTAR
```

### 5.6 ÇIKIŞ (savrulmayı önle)

```
dış tekeri iç teker hızına indir, iç tekeri yükselt (pre-flare'in güvenli hali)
dönüş hızı (jiroskop) < 25°/s olunca TAKİP'e geç
TAKİP'te ilk 45-50 mm aynı taraf dış sensör tetiklerini yok say (yay sonrası körlük; en fazla 50 mm, yoksa kavşak kaçar)
eğer bu 50 mm içinde KARŞI taraf dış sensör koyu siyah görürse: zikzak -> hemen yeni YAY
```

### 5.7 BOŞLUK (GAP) ve YÖN_KİLİDİ

```
dört sensör beyaz ve iç sensör hafızası bitti:
    çizginin en son görüldüğü yönü (ya da GAP köşesinde yay başı + 90°) jiroskopla tut
    düz git, hızı biraz düşür
    bir sensör çizgiyi görünce -> TAKİP
    400 mm içinde görmezse -> DUR (çizgi kayıp)
```

### 5.8 KURTAR

```
açı sınırı aşıldı: sensörler yeni çizginin dış tarafında kaldı (geometrik olarak bilinen durum)
yerinde ters yöne dön (iki teker ters, ~%40 güç), en fazla 60°
iç sensör çizgiyi görünce -> köşenin hedef yönünü (yay başı ± 90°) 30 cm tut, TAKİP
bulamazsa -> DUR
```

### 5.9 Ayar sırası (sahada)

```
1. Güç tavanı %60: robot kuzeyking hızında. Mantık iki yönde doğru mu?
2. Tavanı %70, %80, %90, %100'e kademeli çıkar. Her basamakta iki yönde 2'şer tur.
3. Bir basamakta hata çıkarsa bir öncekine dön, hatayı kayıttan bul, tek değişiklikle düzelt.
4. Köşe hızı hedefi ayrı ayarlanır: köşe çıkışında savrulma varsa köşe hızını düşür.
```

---

## 6. 2 günlük plan

İki paralel hat: **ana hat kuzeyking** (dokunulmaz, garanti), **hızlı hat Yay Roketi** (PYB2).

### Cuma gece (bugün)
- [ ] PYB2 kodunun taslağı (bölüm 5) gerçek koda dökülür. Temel: kuzeyking kodu + PYB2 dönüş testi. Simülatörde iki yönde kontrol.
- [ ] Analiz aracı PYB2 ölçülerine göre ayarlanır.

### Cumartesi
| Saat | kuzeyking | Yay Roketi |
|---|---|---|
| Sabah | `aday_kuzeyking_hiz.py` ile **saat yönünde 3 tur** (bu sürüm sahada hiç ters yönde koşmadı) | Abdullah: bar ±56, ölçüm, dişli kontrolü |
| Öğle | Gerekirse ters yön düzeltmesi | Port ve kalibrasyon testi (motor dönmeden), 2 sn'lik yön testi, tek dönüş testi |
| Öğleden sonra | Pist boşken bekler | %60 tavan: iki yönde tam tur |
| Akşam | | %70, %80 basamakları; her basamak iki yönde 2 tur |

Cumartesi akşamı karar: Yay Roketi %80 tavanda iki yönde temiz değilse **pazar günü yalnızca kuzeyking'e odaklanılır.**

### Pazar
| Saat | İş |
|---|---|
| Sabah | Yay Roketi %90 ve %100 basamakları (yalnızca cumartesi temiz geldiyse) |
| Öğle | **Sınav:** iki robotla da yönleri değiştirerek 10'ar tur, temiz tur sayısı ve süreler |
| Öğleden sonra | Karar (aşağıda), son sürüm etiketlenir, robotun belleğine yüklenir, bilgisayarsız çalıştığı denenir |
| Akşam | Pil tam şarj, lastik silme bezi, yedek parça, yol listesi |

### Karar kuralı (pazar öğleden sonra, önceden kararlaştırılmış)
- **Yay Roketi seçilir, eğer:** 10 turun en az 8'i temiz, **iki yönde de**, ve ortalaması kuzeyking'den en az 2 sn hızlı.
- **Turlar arasında robot değiştirilebiliyorsa:** 1. tur kuzeyking (garanti kusursuz tur, ~18,5 sn puan), 2. ve 3. tur Yay Roketi.
- **Değiştirilemiyorsa:** 8/10 kuralı tutmuyorsa kuzeyking ile girilir.
- Son dakika içgüdüsüyle değişiklik yok.

---

## 7. Riskler ve B planları

| Risk | Belirti | B planı |
|---|---|---|
| 1,4x'te tutunma yetmiyor | Köşe çıkışında savrulma, patinaj | Lastik temizliği; köşe hızı hedefini düşür; olmazsa 1,29x dişli |
| Yayda çizgi kaçıyor | Açı sınırı, KURTAR sık devreye giriyor | Yay yarıçapını küçült (150 → 120 mm) |
| Kavşakta yanlış dönüş | Kavşakta yay başlıyor | İptal penceresini 35 → 45 ms |
| GAP köşesi | Kesikli bölümde kayıp | Yön kilidi açısını kayıttan ayarla |
| Pil düşük | Süreler 1-2 sn uzuyor | Her koşu öncesi voltaj; ≥ 8000 mV kuralı |
| Pazar akşamına yetişmiyor | | Yarışmaya kuzeyking ile girilir; plan zaten bunu varsayıyor |

---

## 8. Kaynaklar

İnternet:
- [Fast line-following robots (a1k0n)](https://a1k0n.net/2018/11/13/fast-line-following.html): hız sınırı, önden görülen eğriliğe göre konmalı; sabit hız köşede savruluyor.
- [Regulated Pure Pursuit (arXiv 2305.20026)](https://arxiv.org/pdf/2305.20026.pdf): eğrilik arttıkça hızı düşürmek; yüksek eğrilikte aşma riski.
- [ROS 2 algoritma derlemesi (arXiv 2307.15236)](https://arxiv.org/pdf/2307.15236): eğriliğe göre hız düzenleme.
- [Adaptive speed control for line-following robots (patent)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12287650): köşede kaymama sınırı v = √(μ·g·R).
- [Trajectory tracking notları](https://vishalkumarr2.github.io/Learning_from_building_systems/robotics/learn/control-systems/08-trajectory-tracking.html): köşe öncesi yavaşlama, look-ahead kısaysa salınım.
- [Pololu forumu: Fast Line Follower Build](https://forum.pololu.com/t/fast-line-follower-build/11956): hızlı robotlarda sensörü öne uzatmak motor gecikmesini telafi ediyor.
- [Pololu forumu: keskin köşeler](https://forum.pololu.com/t/how-to-take-acute-angles-using-qtr-8a-rc-for-a-line-follower/17271): keskin 90° köşeler ayrı bir köşe rutiniyle ele alınıyor.
- [Tips for Line Follow](https://fshsrobotics.github.io/line/robot-design): teker sensörlere yakın ve arkalarında.
- [LEGO SPIKE Large Angular Motor teknik sayfası](https://cdn.shopify.com/s/files/1/0539/2056/3365/files/SPIKE_Prime_Tech_fact_sheet_Large_Angular_Motor_45602.pdf): yüksüz 175 dev/dk ±%15, kilit torku 25 Ncm (7,2 V).
- [Pybricks motor belgeleri](https://docs.pybricks.com/en/stable/pupdevices/motor.html): `dc()` hız kontrolünü atlayıp doğrudan güç veriyor.

Yerel:
- `fast-lego-follower/AGENTS.md`, `docs/yarin-plan.md`: kuzeyking sonuçları, motor ölçümleri (`dc(100)` ~1170 °/s), lastik ve pil etkileri.
- `Masaüstü/robotlar/pyb-2/`: PYB2 ölçüleri (kol 150 mm, iz 136, bar ±16/±48, 1,4x), yumuşak dönüş testi.
- `line-follower-4sensor/docs/LEGO_Line_Following_Rules_EN_eski-2026-01.pdf`: şartname.
- Model: `scripts/tur_modeli.py` (yalnızca seçenekleri karşılaştırmak için; `python3 scripts/tur_modeli.py`).

---

## Ek: kuzeyking'de teker aralığını açmak (simülasyon, 27 Kasım gece)

Kuzey'in sorusu: kuzeyking her köşede pivot yapıyor; geniş iz patinajı azaltıp hızlandırmaz mı?
`scripts/iz_tarama.py`: `aday_kuzeyking_hiz.py` kopyasında yalnızca `IZ_MM` ve keskin köşe iç teker geri gücü değişti. Dolu pil (8325 mV), iki yön.
Simülatörün tutunma tavanı iz'den bağımsız olduğu için tavan iz ile ölçeklendi: p = 0 (yardım etmez), 0,5 (gerçekçi), 1 (iyimser).

Temiz zemin (tavan 320 °/s), saniye (CCW / CW):

| İç teker (keskin) | Varsayım | İz 143 | İz 160 | İz 180 | İz 200 |
|---|---|---|---|---|---|
| -30% (şimdiki) | p=0,5 | **21,64 / 21,46** | 22,11 / 21,70 | 22,60 / 22,70 | 24,20 / 23,94 |
| -80% (tam pivot) | p=0,5 | 21,84 / 22,26 | 22,15 / 22,72 | 22,61 / 22,73 | 23,29 / 23,62 |
| -30% (şimdiki) | p=1 (iyimser) | **21,64 / 21,46** | 22,06 / 21,69 | 22,35 / 22,22 | KOPTU / 23,20 |
| -60% | p=1 (iyimser) | 21,90 / 21,63 | KOPTU / 22,30 | 22,26 / 22,75 | 22,78 / 23,47 |

Tozlu zeminde (280 °/s) sonuç aynı yönde.

**Sonuç:** 3 varsayımın hepsinde, iç teker geri gücü artırılsa bile, en hızlısı mevcut 143 mm iz. Geniş iz her adımda yavaşlıyor (+0,4 ile +2 sn) ve kopmalar artıyor.
Neden: iz büyüdükçe aynı teker hız farkı robotu daha yavaş döndürüyor (dönüş hızı = hız farkı / iz). En iyimser varsayımda bile patinaj kazancı bu kaybı ancak eşitliyor. Yuvarlak köşelerde iç teker durduğu için kayıp tamamen kalıyor.
**Uyarılar:** kod 143 mm'ye göre ayarlı (geniş izde ayarsız). Simülatörün lastik modeli basit. Gerçek fizik farklı olabilir.
**Karar önerisi:** kuzeyking kopyasında iz açma deneyine pist zamanı harcanmasın. Denenecekse yalnızca 160 mm ve 3 tur.

---

## Ek 2: simülatör gerçek loga göre düzeltildi (27 Kasım gece) — ÖNCEKİ RAKAMLARI GÜNCELLER

Kuzey'in itirazı ("virajlarda yavaşlama çok iyimser"): **doğru çıktı.**
Rekor koşusu (`2026-11-27-kuzeyking-hiz-ccw-kosu2-dolu`, 23,80 sn) aynı kodla simülasyonda tekrarlandı, iki taraf aynı analiz aracından geçirilip 33 bölüm tek tek karşılaştırıldı.

**Bulunanlar:**
- Eski simülatör (Antigravity ayarı): 21,88 sn, yani **2 sn (%9) iyimser**. 33 bölümün 28'inde gerçek robot daha yavaş.
- Gerçek robotun tekerleri bir turda **14,67 m** dönüyor, simülasyondakiler 12,95 m. Robot aynı yolu gidiyor; demek ki teker zeminde **%13 fazla** dönüyor.
- Fazla dönüşün büyük kısmı (1,5 m) köşe sonrası hızlanmalarda ve düzlüklerde. Sebep: tekerin etkin çapı küçük (lastik ezilmesi) ve/veya hızlanırken patinaj.
- **Sonuç: enkoderden okunan "830 mm/s" düzlük hızının gerçek karşılığı ~760 mm/s.**
- Köşede en düşük hız gerçekte 343 mm/s, simülasyonda 400 mm/s.

**Kalibre simülatör** (`scripts/pybricks_sim_kalibre.py`, orijinaline dokunulmadı): tepe hız × 0,91, dönüş tutunması 280°/s, ileri tutunma sınırı 2500 mm/s².
Rekor koşusunu **23,47-23,63 sn** veriyor (gerçek 23,80); bölüm başına ortalama hata 13-17 ms.

**Tur modeli de düzeltildi:** tepe hız 0,76 m/s; kuzeyking'in gerçek dönüş biçimi (iç teker duruyor = tekerin etrafında, R = iz/2 yayı). Model 23,33 sn, gerçek 23,80 (fark %2).

### Düzeltilmiş tahminler (bölüm 2'deki tabloların yerine geçer)

| Yapı | Model | kuzeyking kontrol kalitesiyle |
|---|---|---|
| kuzeyking (1:1, iç teker duran dönüş) | 23,33 | 23,8 (gerçek) |
| 1:1, 150 mm yay | 22,33 | ~22,8 |
| 1,20x, 150 mm yay | 18,87 | ~19,3 |
| 1,29x, 150 mm yay | 17,69 | ~18,0 |
| **1,40x, 150 mm yay (PYB2)** | **16,46** | **~16,8** (dişli kontrolü zorlaştırırsa 18-20) |

**Değişen ve değişmeyen:**
- Dişlisiz robotun gerçekçi sınırı ~22,5-23 sn. 20'nin altına dişlisiz inilmez (öncekinden daha kesin).
- Yay yarıçapının kendi katkısı küçük (~1 sn). **20'nin altının asıl anahtarı dişli** (1,2x ile 1,4x arası). Yay tarzı, dişliyle gelen hızı köşelerde kaybetmemek için gerekli.
- 1,4x'te köşede yanal ivme ~3,6 m/s², tutunma sınırının altında.

### kuzeyking teker aralığı, kalibre simülatörle (tozlu zemin, saniye CCW/CW)

| İç teker | Varsayım | 143 | 160 | 180 | 200 |
|---|---|---|---|---|---|
| -30% (şimdiki) | p=0,5 | **23,52 / 23,58** | 24,00 / 24,09 | 25,10 / 25,37 | 26,38 / 26,38 |
| -80% (tam pivot) | p=0,5 | 23,93 / 24,12 | 24,22 / 24,16 | KOPTU / 24,69 | 25,43 / 25,53 |
| -60% | p=1 (iyimser) | KOPTU / 23,70 | 23,75 / 23,78 | 24,45 / 24,29 | 25,56 / KOPTU |

Kalibre simülatörde geniş izin kaybı daha da büyük (+0,3 ile +3 sn). 143 mm en hızlısı. (`scripts/iz_tarama_kalibre.py`)

---

## Ek 3: Kazak robotu yeniden ölçüldü (27 Kasım gece)

Video: `~/Masaüstü/6dc61928-...mp4`. Her kare sahaya hizalandı (benzerlik 0,90-0,95). Araçlar: `line-follower-4sensor/scripts/video_olcum/`, teker ölçümü `scripts/rakip_teker_olc.py`.

- **Teker aralığı: ~202 mm** (491 karede iki teker birlikte görüldü, çeyrekler arası 199-207 mm). Bizimkinin 1,4 katı; Kuzey'in gözlemi doğru.
- **Dönüş biçimi: iç teker DURUYOR**, gövde onun etrafında dönüyor (1,585-1,718 sn arası yakın teker birkaç mm içinde sabit). kuzeyking ile aynı. Önceki "tam yerinde, iç teker geri" yorumu YANLIŞTI.
- **90° köşe süresi, aynı yöntemle:** Kazak 0,52 sn ortanca (178°/s), kuzeyking 0,53 sn (171°/s). Köşede eşitler. Önceki "0,17-0,25 sn" ölçümü yanlıştı; teker aralığı 202 mm iken fiziksel olarak da mümkün değil (dış teker ~1,5 m/s gerekir).
- **Ortalama hız (video zamanı): 543 mm/s, 12,6 m / 23,2 sn.** Bu hızla bir tur ~26 sn eder.
- Kapı (başlangıç/bitiş) ile video başı arasında rotada ~1,13 m var. Robot kapıdan videonun 22,45. sn'sinde geçiyor. Tahmini ham tur **~24,5-25,5 sn** (video gerçek zamanlıysa).
- **Tabela 21,55 gösteriyor.** Şartname 5.8 ve 5.9: kusursuz tura 5 sn bonus, ve bonus tabeladaki süreye yansıtılıyor. Yani 21,55 büyük ihtimalle **bonuslu puan**, ham süre ~25-26,5 sn. (Diğer ihtimal video ~%15 yavaş oynuyor; ama 59,94 fps normal video, ağır çekim belirtisi yok.)
- **Sonuç:** kuzeyking'in ham 23,8 sn'si büyük ihtimalle Kazak robotundan **hızlı**. Kusursuz turla puanı ~18,8 sn. Bonus kuralı doğrulanmalı (Kuzey'e soruldu).
- **[Güncelleme, Kuzey]: tabela bonusu düşülmüş süreyi GÖSTERMİYORDU; 21,55 ham süre.** Öyleyse video gerçek zamandan ~%16 yavaş oynuyor (önceki raporda da aynı %15'lik uyumsuzluk vardı). Düzeltilmiş rakip değerleri: düzlük ~930-1080 mm/s, 90° köşe ~0,45 sn (~206°/s), ortalama ~630 mm/s.
- Bu durumda Kazak robotu köşede kuzeyking'den ~%15 hızlı. Dış tekeri dönüşte ~0,73 m/s'de (206°/s × 0,202 m); kuzeyking'inki ~0,43 m/s (171°/s × 0,143 m). Yani **kuzeyking'in dönüşü teker hızıyla değil, patinaj ve savrulma kontrolüyle sınırlı.** Geniş izin bunu çözme ihtimali var. Simülatörün tutunma modeli bunu yakalayamıyor (dönüş hızına sabit tavan koyuyor). **Teker aralığı sorusu ancak gerçek robotta cevaplanır:** kopya robotta tek değişiklikle (iz ~200 mm, kodda IZ_MM) 3 tur, köşe süreleri karşılaştırılır.

---

## Ek 4: Kuzey kararı (27 Kasım gece): iki paralel deney

**Pist sırası (cumartesi):** 1) kuzeyking ters yön 3 tur (güvence) → 2) PYB2 → 3) geniş izli kopya. Pist boşken sıradakine geçilir.

### Deney A: PYB2 (dişli + yay, 20 altı hedefi)
- Donanım: dış sensörler ±48 → **±64 mm** (2 stud dışarı). Kol, iz, dişli aynı. Ölçüler cetvelle yazılır.
- Kod: kuzeyking iskeleti + PYB2 yay dönüşü (bölüm 5). Güç tavanı %60'tan başlar, %70 / %80 / %90 / %100; her basamakta iki yönde 2'şer tur.

### Deney B: geniş izli kuzeyking kopyası (Kuzey'in hipotezi)
- Hipotez: geniş iz dönüşte patinajı ve savrulmayı azaltır; dış teker köşede tam hıza yaklaşır (Kazak: ~0,73 m/s, kuzeyking ~0,43 m/s).
- **Tek değişiklik:** teker aralığı ~143 → **~200 mm** (Kazak gibi). Sensör kolu, bar, teker, ağırlık aynı kalmalı.
- **Kod:** `aday_kuzeyking_hiz.py` kopyası, yalnızca `IZ_MM = 200` (ölçülen değer). Başka ayar yok.
- **Ölçüm:**
  1. Önce kopya robot **143 mm ile** 2 tur (kopyanın kendisi kuzeyking kadar iyi mi? Taban.)
  2. Sonra **200 mm ile** 3 tur, iki yönde.
  3. Analiz kartı + köşe raporu: 90° köşe süresi ortancası, köşede dış teker hızı, tur süresi, kopma sayısı.
- **Karar:** 200 mm köşe ortancasını en az %10 kısaltıyorsa ve tur süresi tabandan kısaysa → ayar turu (iç teker gücü, fren süresi) yapmaya değer. Değilse deney kapanır, pist PYB2'ye döner.
- Not: kalibre simülatör bunun tersini söylüyor (+1,5 sn), ama tutunma modeli bu etkiyi göremiyor. Karar gerçek robotta.

---

## Ek 5: Onaylanan takvim (27 Kasım gece, Kuzey onayladı)

Üç iş paralel; tek darboğaz pist. **Pist önceliği: kuzeyking > geniş izli kopya > PYB2.**

**Cumartesi**
| Zaman | Pist | Pist dışında |
|---|---|---|
| Sabah 1 | kuzeyking: ters yön 3 tur + normal yön 2 tur | Abdullah: kopyayı ~200 mm ize aç, PYB2 dış sensörleri 2 stud dışarı, ölçüler cetvelle |
| Sabah 2 | Kopya: 143 mm 2 tur (taban), 200 mm 3 tur | Claude: kuzeyking ters yön analizi |
| Öğleden sonra | PYB2: yön testi, güç %60'tan basamaklar | Claude: kopya sonucu raporu |
| Akşam | sonuca göre | **kuzeyking dondurulur** |

**Pazar:** sabah en umut veren aday üzerinde çalışma, öğlen sınav (10'ar tur, yönler değişerek), öğleden sonra karar + son sürüm + bilgisayarsız çalıştırma denemesi, akşam şarj ve çanta.

**Kurallar:** cumartesi akşamından sonra kuzeyking'e dokunulmaz. Aday robot ancak 10 turun en az 8'ini iki yönde temiz bitirip kuzeyking'den belirgin hızlıysa yarışmaya girer. Her koşu dolu pil, silinmiş lastik, robot kaldırılarak durdurulur. Her robot için ayrı bağlantı hazır.

## Ek 6: PYB2 kodu, 27 Kas gece (Claude Code)

İki dosya yazıldı, ikisi de `pyb2/` altında (kopyası `~/Masaüstü/robotlar/pyb-2/`). Tek ayar dosyanın başındaki `HIZ_KADEME`.

| Dosya | Mantık | Kalibre sim (dolu pil, 150 mm kol, dış ±64, iz 136) |
|---|---|---|
| `pyb2/pyb2_pivot.py` | aday_kuzeyking_hiz.py BİREBİR; yalnız donanım (motor A CW / B CCW, sensör C E F D, PYB2 kalibrasyonu, 1,40x dişli, iz 136) ve güç kademesi | 0.70: 22,9 / 22,8 sn, 0.80: 21,5 / 21,4, 0.90: 20,3 / 20,0, 1.00: 19,4 / 19,4 (CCW / CW), hepsi tam tur |
| `pyb2/pyb2_yay.py` | kuzeyking iskeleti + Kuzey'in pyb2_donus_test.py yay dönüşü (iç teker ileri 28/72, ön hızlanma, fren çıkışı), iki yöne simetrik | Hiçbir kademede tur bitmedi. 110° açı sınırıyla U dönüşünde SAG_ACI; sınır kapalıyken 2-12 m arasında saha dışına çıkıyor |

Aynı simde kuzeyking (143 mm, 1:1) 23,6 sn. Sim gerçek değildir; bunlar yalnız sıralama için.

**Neden yay kopuyor (simde görülen):** 150 mm yay, sahanın R≈112 mm yuvarlak köşelerinden ve iki sağ dönüşün 200 mm arayla geldiği U'dan daha geniş. İlk yuvarlak köşede 106°'ye taşıyor. Hemen gelen ikinci köşede sensörler yeni çizginin dışında kalıyor. İç teker oranını 18/72 ve 8/72'ye indirmek de yetmedi. Yay dönüşünün çalışması için açık döngü (sabit oran) yerine yay boyunca çizgiye bakan bir kontrol gerekiyor. Bu ayrı bir iş.

**Cumartesi PYB2 sırası (öneri):**
1. Robot elde, tekerler havada: `pyb2_pivot.py` HIZ_KADEME 0.70 ile başlat, iki teker de ileri dönüyor mu bak (A CW / B CCW; ters ise Direction değiştir).
2. Sensör kalibrasyonu (Abdullah dış sensörleri açtıysa CAL yeniden ölçülür).
3. Pistte 0.70 CCW 1 tur, CW 1 tur (canlı izleme, KZD dökümü alınır).
4. Temizse 0.80, 0.90, 1.00. Her kademede iki yön. Kopan ilk kademede dur, log analizi.
5. Pivot 0.90+ temiz ve kuzeyking'den hızlıysa PYB2 = yarış adayı. Yay sürümü ancak pivot tıkanırsa denenir.

**Gerçekte simden farklı çıkabilecekler:** 1,40x dişli tekerdeki torku %29 düşürür. Pivotta durdurulan iç teker ve frenler zayıflar, kalkış ivmesi düşer. Sim bunu tam modellemiyor. Efektif iz 120 ise dönüşler simdekinden hızlı, ama savrulma riski de artar.

Sim tarama: `PYB2_KOD=pyb2/pyb2_pivot.py python scripts/pyb2_sim_tara.py 0.7 0.8 0.9 1.0` (scripts/pybricks_sim_kalibre.py ile).

## Ek 7: Yayı köşelere uydurma denemesi, 27 Kas gece (Claude Code)

Kuzey'in isteği: iç/dış teker oranını köşelere uygun ayarla. Sonuç dosyası `pyb2/pyb2_yay_v2.py` (yama: `scripts/yama_yay2.py`).

**Geometri:** dış sensör yeni çizgiyi gördüğünde aks köşeye ~140-170 mm uzakta (kol 150 mm). 90° köşede aksın yeni çizgiye oturması için yay yarıçapı bu mesafe kadar olmalı. Bu sharp (90S) ve yuvarlak (R90C, R≈116) köşede aynı çıkıyor. Oran = (R − iz/2) / (R + iz/2); R 140, iz 136 için 0,35. Kuzey'in 28/72 = 0,39 oranı zaten buna çok yakın.

**Asıl sorun oran değildi:**
1. Motor gecikmesi: iç teker hedef hıza ~200 ms'de iniyor. Bu sürede robot ~120 mm dönmeden gidiyor, yay fiilen ~220 mm oluyor ve çizgiyi 68 mm aşıyor. Çözüm: girişte iç tekere kısa ters güç darbesi (-70, hedef hıza inene kadar) ve yay boyunca iç teker hızını ölçüp oranı kapalı döngüyle tutmak. Bundan sonra ilk köşe 106° yerine 79°'de temiz bitti.
2. Çizgi iki iç sensörün arasında kalıyor (sensörler ±16 mm, çizgi 18 mm). Robot 90°'de çizginin tam üstünde ama hiçbir sensör siyah görmüyor, kod dönmeye devam ediyor. Çözüm: ön hızlanmadan sonra dış sensör tekrar beyaza dönerse çık.
3. Hız artınca (0.80) yay tutunma sınırını aşıyor ve genişliyor, robot çizgiye 38 mm uzakta, iç ve dış sensörün arasındaki 48 mm boşlukta kalıyor. Düzlük PD'si çizgiyi göremiyor.
4. Art arda köşeler (U dönüşü, 64-92 mm arayla) ve sensörün 150 mm önde olması: dönüş biterken sonraki köşe çoktan sensörün altında.

**Sonuç:** v2 ilk birkaç köşeyi v1'den çok daha temiz alıyor ama hiçbir ayarda (R 120 / 140 / 160, kademe 0.60-1.00, iki yön) turu bitirmedi. Pivot sürümü aynı simde her kademede iki yönde bitiriyor. Videolar: `~/Masaüstü/robotlar/pyb-2/pyb2_sim_ccw.mp4` ve `pyb2_sim_cw.mp4` (`scripts/pyb2_video.py`).

**Yay için gerçek çözüm (yarış sonrası iş):** sensör düzeni. İç sensörler ±16 yerine ±10-12 (çizgi her zaman bir sensörün altında), dış sensörlerle arası daha dar ya da 5-6 sensörlü bar. Açık döngü yay yerine yay boyunca çizgiye kilitli kontrol.

**Ek 7 düzeltmesi (aynı gece):** Kuzey'e göre `pyb2_donus_test.py` v3 gerçek pistte çok iyi döndü. Aynı kodu simde aynı hız ve pille koştum: sim 110-112°'ye taşıdığını söylüyor (gerçek v2 bile 96° çıkış / 101,8° pik yapmıştı). Yani sim PYB2'nin yayında gerçekten kötümser, simdeki "yay turu bitirmedi" sonucu zayıf bir kanıt. Ayrıca gerçek PYB2 motoru %53 PWM'de ~390 derece/sn dönüyor; sim kabaca %25 daha hızlı varsayıyor (dişli sürtünmesi). Karar: `pyb2/pyb2_yay.py` (dönüş testinin köşe mantığı birebir) HIZ_KADEME 0.56 ve REF_PIL 7200 ile dönüş testinin hızına eşitlendi. Cumartesi ilk tam tur denemesi bu dosyayla, bu hızla.

## Ek 8: Sim neden dönüş testini kötü gösteriyordu, 27 Kas gece (Claude Code)

**Sebep:** Sim kuzeyking'e kalibreydi, PYB2'ye iki yerde uymuyordu:
1. Motor ölü bölgesi: gerçek PYB2 logunda hız ≈ 9,9 × (PWM − 9,6) derece/sn (dişli sürtünmesi). Sim ölü bölge bilmiyordu, iç tekeri (%28) ~250 yerine gerçekteki ~150-170 derece/sn yerine hızlı döndürüyordu.
2. Dönüş verimi: kuzeyking pivotta kaydığı için sim yaw'ı %90'a kırpıp 280 derece/sn'de doyuruyordu. PYB2 yayda kaymıyor (gerçek logda yaw ≈ teker kinematiği, iz 136).
Sonuç: sim PYB2 yayını ~%45 geniş çiziyordu. `scripts/pybricks_sim_kalibre.py`'e `olu_dc`, `don_verim` eklendi; `scripts/pyb2_sim_tara.py` artık PYB2 modelini kullanıyor (olu 9,6, verim 1,0, 953 derece/sn, tavan 600; `ESKI_SIM=1` eskisi).
Doğrulama (dönüş testi, aynı pil): yeni sim pre-flare 73° (gerçek 68°), çıkış 87° (gerçek ~85°), düzlük 400 derece/sn (gerçek 390). Eski sim 100° / 112°.

**Düzeltilmiş simde bulunan gerçek sorun: pre-flare U dönüşünde yanlış tetikleniyor.** Tek köşede dış sensör çıkış çizgisini ~70°'de görür. U'da (iki aynı yön köşe 64-116 mm arayla) ~35°'de ikinci köşenin çizgisini görür, yay ~260 mm'ye açılır, robot U'nun 200 mm dışına savrulur. `pyb2_yay.py`'de PRE_MIN_ACI = 999 (kapalı).

**Düzeltilmiş sim sonuçları (dış ±48):**
- `pyb2_yay.py` pre-flare kapalı: 0.56 → 31,6 sn CCW, 31,6 sn CW, ikisi de geçerli tam tur. 0.75 → kopuyor (köşeden 10-15° yamuk çıkıp kavşağı köşe sanıyor, karede tur atıyor).
- `pyb2_pivot.py`: 0.70 → 22,5 / 23,1 sn; 1.00 → 18,1 CCW, CW kopuyor. Yeni sim pivottaki kaymayı modellemiyor, pivot için iyimser olabilir.
- Video: `~/Masaüstü/robotlar/pyb-2/pyb2_preflare_ccw.mp4`.

## Ek 9: Yayı hızlandırmak, 28 Kas gece (Claude Code)

0.75'te iki sebeple kopuyordu (PYB2'ye kalibre simde dökümle):
1. Motor gecikmesi sabit SÜRE (~150 ms). Hız artınca robot bu sürede daha çok yol alıyor ve yay ~36 mm geniş çıkıyor. Gecikmeyi tamamen kaldırmak (giriş darbesi + hız geri beslemesi) bu sefer yayı daraltıp köşenin içine düşürdü: senin 28/72 geometrin gecikmeyi zaten içeriyor.
2. Çıkışta çizgi iki iç sensörün arasında kalıyor (32 mm aralık, 20 mm çizgi). Çıkış ancak taşınca geliyor, dönme ivmesi de +10-15° ekliyor. 150 mm kolda 12° yamukluk dış sensörü düz çizginin üstüne koyuyor, robot bunu köşe sanıyor (kavşakta karede tur, kesikli bölümde saha dışı).

Denenip bırakılanlar: orta çıkış (dış sensör çizgiyi bırakınca çık) 0.56'yı bozdu; v2'nin tüm değişiklikleri birlikte daha kötü.

**Çözüm (pist ezberi değil, yalnız HIZ_KADEME'ye bağlı):** 0.56'nın üstünde her +0.10'da iç oran 0,03 daralır (0.75: 0,33), çıkışta dış tekere ters fren (0.75: -45, 75 ms, |ω| < 40'ta biter). 0.56'da kod dönüş testiyle birebir aynı kalır.

**Sonuç (`pyb2/pyb2_yay.py`, dış ±48, PYB2 sim):**

| Kademe | CCW | CW |
|---|---|---|
| 0.56 | 31,6 | 31,6 |
| 0.65 | 27,6 | 27,7 |
| 0.75 | 24,5 | 24,5 |
| 0.85 | kopuyor (U bölgesi) | 22,8 |
| 0.90+ | kopuyor | kopuyor |

Aynı simde pivot 0.75'te 21,5 sn (pivottaki kayma modellenmediği için iyimser olabilir). Video: `~/Masaüstü/robotlar/pyb-2/pyb2_075_ccw.mp4`.
Cumartesi: 0.56 → 0.65 → 0.75, her kademede iki yön. Gerçek robotta 0.65'te çıkış yamukluğu görülürse fren ayarına (CIKIS_DIS_DC) bakılır.

## Ek 10: Cumartesi 28 Kas pist günlüğü, kuzeyking (Claude Code)

Kod: `aday_kuzeyking_hiz.py` (dünkü sınav kodu, snapshot ile birebir). Robot dört koşuda da saat yönü tersinde (CCW) gitti. Analiz: `scripts/kazak_analiz.py` + yeni `scripts/kosu_detay.py` (pil, düzlük hızı, dönüş süresi, iç teker geri kaçma, jiroskop/enkoder tutunma, çıkış taşması).

| Koşu | Pil | Sonuç | Not |
|---|---|---|---|
| 1 | 8012 | 26,29 sn DTW, temiz | tutunma 0,75 (tozlu lastik), dönüşler 11,2 sn |
| 2 | 8337 | 23,76 sn DTW, **köşe kesti (geçersiz)** | zikzak girişi 90°+45° çifti: dönüş 72°'de erken bitti (l1=57 < 58), 45° kaçtı, bir diş atlandı. Hub tuşu log dökümünü kesti |
| 3 | 8319 | **23,80 kronometre / 24,08 DTW, temiz** | lastik silindi, tutunma 0,81, dönüşler 9,4 sn |
| 4 | 8302 | **12,5 sn'de koptu** | 3 R60S çıkışı 14° taştı, L2 düz çizgiyi köşe sandı (SOL +20°), hemen gelen 2 R90S bu sol dönüş sırasında kaçtı |

**Pil deseni (son kod):** ~8000 mV'ta 4/4 temiz (dün sınav 3 + bugün koşu 1, ~25-26 sn). ≥8300 mV'ta 1/3 temiz. Hatalar hızın artmasıyla köşe çiftlerinde (90+45 zikzak girişi, R60→R90 216 mm) çıkıyor.

**Pil sınırlı sürüm `aday_kuzeyking_pil.py`** (yarış kodu + yalnız PIL_SINIR_MV 8150: pil üstündeyse güç bu seviyeye kısılır, 8,3 V'ta ~%98,3). CCW, dolu pil:

| Koşu | Pil | Süre | Not |
|---|---|---|---|
| pil 1 | 8286 | 24,84 DTW (seyrek), ~24 kronometre, temiz | hub tuşu yoğun logu %78'de kesti; zikzak ve R60→R90 temiz |
| pil 2 | 8272 | 25,16 DTW, 25 kronometre, temiz | tutunma 0,79 (lastik tozlanıyor) |
| pil 3 | 8259 | 26,02 DTW, 25 kronometre, temiz | 26-25-24 L90C üçlüsünde 4 fazla küçük düzeltme (SAG -20 ×2), 23 X'e kadar ~0,7 sn kayıp; kritik olay yok |

Sonuç: pil sınırlı 3/3 temiz (eski kod dolu pilde 1/3). Bedeli ~1 sn. Henüz CW koşusu YOK (bugünkü tüm koşular CCW).

**ÖNEMLİ BULGU (saat yönü / CW):** Dünden beri bu kod ailesinin (aday_kuzeyking_hiz ve pil sürümü) bütün tam turları CCW (bitişte yaw +1060..+1097). CW'de bu kodla hiç tam tur yok.
- pil cw 1 (8244 mV): **12,6 m'de koptu.** 4 R60S'de 97° döndü (37° fazla, SAG -1002 → -1099), 5 R90C'yi kaçırıp 580 mm tüm sensörler beyaz düz gitti, kesikli bölümde L2 ile yanlış SOL +131°, saha dışı. Ayrıca 12 R90S (2,9 sn) ve 31 R90S (15,9 sn) sonrasında taşma kaynaklı ters yön düzeltmeleri (SOL +30°, +60°) var: kopmadı ama sınırda.
- pil cw 2 (8232): 5,7 sn'de hub tuşuyla durduruldu; öncesinde 14 R90S'den 20° taşarak çıkıp L2 ile yanlış SOL +25° yapmıştı (kopacaktı).
- pil cw 3 (8226): **6,3 sn'de koptu, aynı yer**: 14 R90S (101°, çıkış -281 → -293), 134 mm sonra L2=26 ile yanlış SOL +236°, 15 R90S kaçtı.
- Taşma sol/sağ simetrik (ortalama 12-15°), sağ dönüşe özgü değil. Ters yöne yanlış tetik ile gerçek ters köşe, mesafe (100-150 vs 150-250 mm) ve kayma ile temiz ayrılmıyor (yeni sim kural ile çözülmesi riskli).
- Eski r3 (v25) kodu dün CW'de 7,7 V'ta 26,4 / 26,9 sn tam tur atmıştı.
- Sıradaki deneme: `aday_kuzeyking_pil8000.py` (sınır 8000 mV, 8,2 V'ta güç %97,5): CCW'de ~8,0 V 4/4 temizdi; amaç taşmayı hızla birlikte azaltmak.

## Ek 11: Devir özeti ve sıradaki adımlar (28 Kas 12:10) [Antigravity, 2026-11-28]

Yeni sekmeden devam etmek üzere güncel durum:

1. **kuzeyking (yarış güvencesi, öncelik 1):**
   - `aday_kuzeyking_pil.py` (`PIL_SINIR_MV = 8150`) CCW'de 3/3 temiz (~24-25 sn), CW'de 3/3 köşe taşması kaynaklı koptu (`4 R60S` ve `14 R90S`).
   - **Sıradaki adım:** `aday_kuzeyking_pil8000.py` (`PIL_SINIR_MV = 8000`) henüz pistte denenmedi; CW'de test edilecek.
2. **PYB2 (1,40x dişli + 150 mm kol, öncelik 2):**
   - Tek dönüş çalışması (`~/Masaüstü/robotlar/pyb-2/pyb2_donus_test.py`): `donus2` gerçek pistte temiz döndü, çıkış taşmasını azaltan `v4` (`P2_FAST`) simde doğrulandı (600 ms, pik 90,0°, son 87,8°), robot BLE kapalı olduğu için henüz yüklenmedi.
   - Tam tur yay kodu (`pyb2/pyb2_yay.py`, `PRE_MIN_ACI = 999` kapalı, hıza göre iç oran ve çıkış freni): PYB2'ye kalibre simde `0.56` (31,6 sn), `0.65` (27,6 sn) ve `0.75` (24,5 sn) iki yönde temiz. Gerçek pistte henüz koşulmadı.
   - Tam tur pivot kodu (`pyb2/pyb2_pivot.py`): `0.70`, `0.80`, `0.90` kademeleri gerçek pistte denenecek.
   - **Sıradaki adım:** Yön testi ve sensör kalibrasyonu sonrası `pyb2_yay.py` (`0.56 -> 0.65 -> 0.75`) ve `pyb2_pivot.py` (`0.70 -> 0.80 -> 0.90`) iki yönde test edilecek.
3. **Geniş izli kopya deneyi (~200 mm iz):**
   - Cumartesi takviminde sırada: önce 143 mm taban (2 tur), sonra 200 mm (3 tur, iki yön).

