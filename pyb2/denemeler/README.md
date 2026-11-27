# PYB2 deneme kodları (27-28 Kas 2026 gecesi, Claude Code)

Bu gece yazılan ve simde denenen tüm PYB2 kodları. Hiçbiri silinmedi, içerikleri değiştirilmedi, yalnızca anlaşılır adlar verildi.
Hepsi PYB2 donanımı için (motor A/B, sensör C E F D, 1,40x dişli). Hızı değiştirmek için dosyanın başındaki `HIZ_KADEME` satırı.
Hiçbiri gerçek robotta denenmedi.

Ana dosyalar bir üst klasörde:
- `../pyb2_yay.py`: SON yay kodu (12 numarayla aynı). Senin dönüş testinin tam tur hali, hıza göre ayarlı.
- `../pyb2_pivot.py`: kuzeyking mantığı birebir, PYB2 donanımına uyarlı.
- `../pyb2_yay_v2.py`: 18 numarayla birebir aynı.

## Sim sonuçları

"Yeni sim" = PYB2'nin gerçek dönüş loguna kalibre (güvenilir olan). "Eski sim" = kuzeyking'e kalibre, PYB2 yayını %45 geniş çiziyordu (güvenme).
Süreler saniye, "CCW / CW". Dış sensör ±48 mm, kol 150 mm.

| No | Dosya | Ne farklı | Yeni sim sonucu |
|---|---|---|---|
| 01 | donus_testi_aynen_preflare_acik | Dönüş testinin köşesi aynen, pre-flare açık (35°) | 0.56: kopuyor (U dönüşünde savruluyor) |
| 02 | preflare_kapali | 01 + pre-flare kapalı | 0.56: **31,6 / 31,6** ✅; 0.75: kopuyor |
| 03 | preflare_60_derece | pre-flare 60°'den sonra | 0.56 ve 0.75: kopuyor |
| 04 | ic_oran_0.33 | 02 + iç oran 0,33 (28/72 = 0,39 yerine) | 0.75: CW **23,6** ✅, CCW kopuyor; 0.90 kopuyor |
| 05 | ic_oran_0.29 | iç oran 0,29 | 0.75: CW **23,5** ✅, CCW kopuyor; 0.90 kopuyor |
| 06 | ic_oran_0.25 | iç oran 0,25 | hepsi kopuyor |
| 07 | cikis_freni_oran_0.389 | 02 + çıkışta dış tekere ters fren | 0.56 / 0.75 / 0.90 kopuyor |
| 08 | cikis_freni_oran_0.33 | iç oran 0,33 + çıkış freni | 0.56 kopuyor; 0.75 **24,4 / 24,5** ✅; 0.90 CCW **22,4** ✅, CW geçersiz |
| 09 | orta_cikis_oran_0.389 | dış sensör çizgiyi bırakınca çık | hepsi kopuyor |
| 10 | orta_cikis_oran_0.33 | orta çıkış + iç oran 0,33 | 0.75 CW **23,5** ✅, diğerleri kopuyor |
| 11 | giris_darbesi_hiz_geribesleme | girişte iç tekere ters darbe + hız geri beslemesi | hepsi kopuyor (yay fazla daralıyor) |
| 12 | hiza_gore_ayarli_SON | iç oran ve çıkış freni HIZ_KADEME'ye göre | 0.56 **31,6 / 31,6**, 0.65 **27,6 / 27,7**, 0.75 **24,5 / 24,5** ✅; 0.85 CW **22,8**, CCW kopuyor; 0.90+ kopuyor |
| 13 | v1_ilk_surum | ilk tam tur denemesi (REF_PIL 8000, kademe 0.60) | eski simde kopuyor |
| 14-15 | v1_aci_siniri_kapali_ic28 / ic12 | açı sınırı kapalı, iç 28 / 12 | eski simde kopuyor |
| 16-17 | v1_ic18 / ic8 | iç 18 / 8 | eski simde kopuyor |
| 18 | v2_yaricap140 | oran yarıçaptan (R 140), giriş darbesi, kuzeyking düzlük ayarları | eski simde kopuyor |
| 19-20 | v2_yaricap120 / 160 | R 120 / 160 | eski simde kopuyor |
| 21-23 | v2_korleme0 / 20 / 45 | dönüş sonrası körleme 0 / 20 / 45 mm | eski simde kopuyor (0: CW geçersiz tur) |
| 24 | v2_debug_ciktili | 18 + hata ayıklama print'leri (t 8060-8180) | yalnız teşhis için |
| 25 | ara_dosya_ic_oran_0.33 | 04 ile birebir aynı (ara dosya) | 04 ile aynı |
| - | ../pyb2_pivot.py | kuzeyking pivot | yeni sim 0.70 **22,5 / 23,1**, 1.00 CCW **18,1** (CW kopuyor); pivottaki kayma modellenmedi, iyimser olabilir |

## Yarınki test sırası (her satır 2'şer kere)

Önce: tekerler havada yön testi, sensör kalibrasyonu, Abdullah dış sensörleri açtıysa haber ver (sim ±48 ile yapıldı).

**Öncelik 1**
1. `pyb2_yay.py` HIZ_KADEME 0.56: CCW, CW (dönüş testinin tam tur hali)
2. `denemeler/01` 0.56: CCW (pre-flare açık; simde U'da savruluyor, gerçekte de öyle mi?)
3. `pyb2_yay.py` 0.65: CCW, CW
4. `pyb2_yay.py` 0.75: CCW, CW
5. `pyb2_pivot.py` HIZ_KADEME 0.70: CCW, CW
6. `pyb2_pivot.py` 0.80 ve 0.90: CCW, CW
7. `pyb2_yay.py` 0.85: CCW, CW

**Öncelik 2** (zaman kalırsa): 08 (0.75 ve 0.90), 04 / 05 (0.75 CW), 02 (0.75), sonra diğerleri.

Öncelik 1 = 15 ayar × 2 = ~30 koşu. Koşu başı yerleştirme + tur + log dökümüyle ~1 dk, yani ~30-40 dk.

## Araçlar
- Sim tarama: `PYB2_KOD=pyb2/pyb2_yay.py python scripts/pyb2_sim_tara.py 0.56 0.75` (yeni sim; `ESKI_SIM=1` eskisi, `DIS_Y=64` dış sensör).
- Video: `scripts/pyb2_video.py`. Bu gecenin tüm yardımcı betikleri `scripts/sim_araclari/` (bazıları geçici klasör yolları içerir).
- Sim çıktıları: `docs/analiz/sim-ciktilari/`. Videolar: `~/Masaüstü/robotlar/sim-videolar/`.
