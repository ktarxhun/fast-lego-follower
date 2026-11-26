# PYB-2 Gelistirme Brifingi (Claude Code Icin CLAUDE.md)

Bu klasorde **Onur** ile birlikte **PYB-2** (`Halil` Hub, `Bogazici 3 v3`, `1,40x` disli roket) robotunu Fibonacci Robot Olimpiyatlari Line Follower (LLF) pisti icin gelistiriyorsun. Kuzey baska bir laptoptan `pyb-3` uzerinde calisiyor; bu klasor tamamen bagimsizdir.

---

## 1. Gorev, Hedef ve Baglayici Kurallar

- **Hedef:** `14,096 m` Fibonacci LLF pistinde **<= 20-21 sn** kusursuz tam tur (`0` kritik olay, `4/4` kavsak duz, `0` patinaj, `0` pist disi).
- **Dil:** Onur ile iletisim tamamen **Turkce**, sade ve teknik jargona bogmadan olmali.
- **Guvenlik (TAVIZSIZ):** Onur acikca **"hazir"** demeden ASLA motor calistiran veya robotu hareket ettiren bir komut gonderme. Yalnizca motorlari hic dondurmeyen port/sensor okuma testleri onayla calistirilabilir.
- **Rota Hafizasi YASAK:** Kodda sabit donus sirasi, mesafe bazli ezber veya pist haritasi ezberi KESINLIKLE kullanilmaz. Tum kurallar genel ve iki yonde (**CCW ve CW**) tam simetrik olmalidir.
- **Yarisma Kurallari (Fibonacci LLF):**
  - Madde 4.1: Max `250 x 250 x 250 mm`, max `1000 g`, yalniz orijinal SPIKE Prime parcalari.
  - Madde 5.6: Robotun tum govdesi cizgiden koparsa +5 sn ceza.
  - Madde 5.6.1 (COK KATI): Kose kesmek veya kavsakta kestirme yapmak **hile sayilir ve turu gecersiz kilar**.
  - Madde 5.5: Robot pistte hem normal (CCW) hem ters (CW) yonde kosabilmelidir.
- **Kayit ve Yedek Disiplini:**
  - Her gercek pist kosusunun tam ciktisini `loglar/YYYY-MM-DD-pyb2-testN.txt` olarak kaydet.
  - Basarili tam tur atan her surumu degistirmeden once `surum/` altina yedekle.

---

## 2. PYB-2 Donanim ve Fiziksel Geometri (Fotograflardan + `PYB2_model.mpd` Dogrulandi)

- **Bellenim:** Pybricks v4.1.3 (`pybricksdev run ble --name <hub_adi> ...`), dogrudan PWM (`dc()`), `2 ms` kontrol dongusu, donanim jiroskopu (`hub.imu.heading()` ve `hub.imu.angular_velocity(Axis.Z)`).
- **Motor ve Disli Kutusu (`1,40x`):**
  - 2x Buyuk SPIKE Aci Motoru (`54675`) + yatay tek kademe **`28T` (koyu gri, motor) -> `20T` (krem, teker)** cift yatakli disli kutusu (cift pembe `5x7` cerceve, cok rijit).
  - 2x `88 mm` SPIKE tekerlek.
  - `DISLI_ORAN = 28.0 / 20.0 = 1.40`
  - `MM_DERECE = (3.14159265 * 88.0 / 360.0) * 1.40 = 1.0751 mm/deg_motor`
  - **KRITIK #1 (Ters Motor Yonu):** Tek kademe disli cifti teker donus yonunu 1:1'e gore **TERSINE CEVIRIR**. Bu yuzden ilk hareketli testte mutlaka 2 sn dusuk PWM (`%25`) ile ileri/donus yonu dogrulanmalidir!
- **KRITIK #2 (Hub 180 Derece Ters Monte):**
  - Fotograflarda goruldugu uzere `pyb-2` uzerindeki `Halil` Hub'i **180 derece ters** duruyor (guc tusu on tarafta sensorlere bakiyor; sol tarafta `F, D, B`, sag tarafta `E, C, A` portlari kaliyor).
  - Kablo sirasi kesin degil; ilk adimda mutlaka motorlari hic dondurmeyen `tests/pyb2_port_tani.py` ile hangi portun `L2, L1, R1, R2` (soldan saga) ve hangi portlarin sol/sag motor oldugu tespit edilmelidir.
  - Hub yatay durdugu icin `Axis.Z` dikeydir, ancak jiroskopun sola/saga donus isareti (`angular_velocity(Axis.Z)` ve `heading()`) ilk 2 saniyelik yon testinde dogrulanmalidir.
- **Olculer ve Denge:**
  - Iz genisligi: **`IZ_MM = 136.0 mm`** (gerekirse cetvelle teyit et).
  - Arka destek: Ortada tek arka beyaz top, agirligin **~%75'i tahrik tekerlerinde** (eski on toplu robota gore cok daha yuksek tutunma ve cok daha az patinaj!).
  - On 4 renk sensoru: **Tek duz hizada** (`dis_one = 0 mm`), teker aksina `~104 mm` onde, yerden `~8 mm` yuksekte, **aralarinda 1'er stud (8 mm) mavi pin boslugu var** -> yaklasik `ic_y = +-16 mm`, `dis_y = +-48 mm` (toplam `96 mm` genislik).
  - **Sensor araligi notu (`ic_y = +-16 mm`):** Pist cizgisi `20 mm` genisligindedir. Iki ic sensor (`L1`, `R1`) birbirinden `32 mm` uzak oldugu icin robot tam cizginin ortasindayken iki ic sensor siyahin kenarina/beyaza yakin okur. Kalibrasyon sonrasi `SIYAH_ESIK`, `KP_DC` ve `OLU_BANT` buna gore gozlenmelidir.

---

## 3. Pist ve Onceki 2 Gunluk Gercek Testlerden Altin Dersler (AYNI HATALARI YAPMA!)

Pist ozeti (`14,096 m`, `20 mm` siyah bant): `4` adet `+` kavsagi, `1` adet beyaz `GAP` boslugu, `12` adet `R=100 mm` yuvarlak viraj (`90C`), `17` adet sivri `90° / 45° / 60°` kose (`90S/45S/60S`).

Mevcut 1:1 `kuzeyking` robotunda `26,69 sn` (0 olay, 4/4 kavsak duz, 0 patinaj) rekoruna ulasirken gercek pistte kanitlanan **7 kritik ders**:

1. **Duzlukte (`T` modu) ASLA sert `-100%` ters darbe vurma:**
   - Agresif `KP_DIS=3.15 + KD_DIS=1.40` (saniyede `15,9` ani komut) gercek LEGO sasisinde kose cikislarinda `25-50°` ping-pong ve pist disi uretti.
   - `v2.5` (`referans/v25_temiz_26sn.py`) ve `pyb2_main.py`'nin kullandigi **yumusak PD + jiroskop** mimarisi (`4,4/sn` ani komut) gercek pistte ray gibi duz gitti.
2. **`KAVSAK_BEKLE_MS = 0` olmali:**
   - Kose tetigini `18 ms` bekletmek dis sensor cizgiyi astigi icin `5 L90C` kosesini kacirtti. Aninda koseye girip `38 ms` icinde karsi dis sensor siyah gorurse `K_IPTAL` ile iptal etmek 4/4 kavsagi `0-2°` sapmayla duz geciyor.
3. **`YAY_SONRASI_KOR_MM` en fazla `45-50 mm` olmali:**
   - `18 R90S` cikisi ile `17 X` kavsagi arasi sadece `~72 mm`. Bu degeri `90 mm` yapmak kavsakta karsi sensoru korleyip yasadisi kestirme yaptirdi!
4. **`cift_ic_yakala` erken kilit duzeltmesini KORU (`pyb2_main.py`'de hazir):**
   - Kose cikisinda hafif tasma sonrasi dis sensor duz cizgiye degip donus baslattiginda, iki ic sensor birden siyaha (`l1 < 32 and r1 < 32`, `dt >= 65 ms`, `dyaw >= 5°`) oturursa `YAY_MIN_ACI = 15°` kilidine takilmadan cikis yapilmalidir; yoksa robot duz cizgiyi ezip `-99°` ters doner.
5. **Ic teker ters freni (`-100%`) gecikmesine dikkat:**
   - `motor.speed()` ~`20-30 ms` gecikmeli gelir. Freni `v_ic <= 40 deg/s` olana kadar tutmak ic tekeri `-390 deg/s` geri kacirip patinaj ve `+18°` cikis savrulmasi yaratir. Freni `v_ic <= 420-450 deg/s` veya en fazla `42-48 ms` sonra kesip `brake()` (`0%`) uygula.
6. **Pre-Flare'i ilk tam tura kadar KAPALI (`YAY_PRE_MIN_ACI = 0.0`) tut:**
   - Erken `+100%` gazlama (`Pre-Flare`) yanlis acida acilirsa robotu `6 GAP` veya `19 L90S`'de pistten cikarir. Once `Pre-Flare` kapali sekilde 0 olayli tam turu garantiye al, hizi kademeli artir.
7. **Pybricks otomatik uyku (~5 dk):**
   - Bellenimde bunu kapatan bir API yok; test aralarinda Hub'a USB-C kablosunu takili tutmak hem sarj eder hem uyanik tutar.

---

## 4. Adim Adim Calisma Plani

### Adim 1: Hub Baglantisi + Sifir Hareketli Port ve Kalibrasyon Testi
1. Onur `pyb-2` Hub'ini acinca Bluetooth adini bul (`pybricksdev` veya `bluetoothctl` taramasi; genelde `pyb-2` veya `Halil`).
2. **Motorlari hic calistirmayan** `tests/pyb2_port_tani.py` scriptini calistir:
   ```bash
   pybricksdev run ble --name <HUB_ADI> tests/pyb2_port_tani.py
   ```
3. Onur 6 sn icinde robotu **elle** siyah cizginin ustunden sagdan sola (once en soldaki `L2` sensoru siyahi gorecek sekilde) gecirsin.
4. Ciktidan kesin olarak kaydet:
   - `L2, L1, R1, R2` port harfleri (soldan saga),
   - Sol ve sag motor port harfleri,
   - Her sensorun `SIYAH` (`CAL_MIN`) ve `BEYAZ` (`CAL_MAX`) degerleri,
   - `pil_mV` voltaji.

### Adim 2: 2 Saniyelik Guvenli Motor ve Jiroskop Yon Kontrolu (Yalniz Onur `"hazir"` Deyince!)
- `pyb2_main.py` icindeki motor portlarini ve yonlerini (`CLOCKWISE` / `COUNTERCLOCKWISE`) guncelle.
- Cok dusuk gucle (`dc(25)`, `300 ms` ileri + `300 ms` sola donus) kisa bir yon testiyle:
  1. Iki tekerin de gercekten **ILERI** gittigini,
  2. Sol/sag motorun ters baglanmadigini,
  3. Sola donuste `hub.imu.heading()`'in **NEGATIF** (veya pozitifse `YAW_ISARET`) ve `angular_velocity(Axis.Z)`'nin **POZITIF** (sola donus = pozitif `om_imu` olacak sekilde!) oldugunu dogrula.

### Adim 3: Ilk Guvenli Tam Tur (`pyb2_main.py`)
- `pyb2_main.py` baslangic hizlari `1,40x` disli icin kasitli olarak **guvenli orta tempo** ayarlandi (`TEMEL_DC=68`, `DUZ_MAX_DC=82`, `YAY_DIS_DC=78` -> 1,40x ile zaten `~750-850 mm/s`, yani `~21-22 sn` tam tur temposu!).
- Kodu flash'a yukleyip calistir ve tam logu kaydet:
  ```bash
  mkdir -p loglar surum
  pybricksdev run ble --name <HUB_ADI> pyb2_main.py | tee loglar/2026-11-26-pyb2-test1.txt
  ```
- Kosu bitince (robot bitis cizgisini `30-40 cm` gecince havaya kaldir veya ok tusuna bas; tum `KZD` yogun logu otomatik dokulur) analiz aracini calistir:
  ```bash
  python3 scripts/kazak_analiz.py loglar/2026-11-26-pyb2-test1.txt
  ```

### Adim 4: Veriye Dayali Hizlandirma (`<= 20 sn` Hedefi)
- Analiz karti (`*_kart.png`) ve donus listesi (`*_donusler.png`) ile:
  - Duzluk salinimi fazlaysa `K_GYRO` (`0.18 -> 0.24`) veya `KP_DC` ince ayarla.
  - Kose cikisinda tasma varsa `CIKIS_MAX_MS` (`55 -> 65`) ve `CIKIS_DIS_DC` (`0.0`) kontrol et.
  - Ilk tam tur 0 olayli gelince surumu `surum/` altina yedekle ve gaz tavanini kademeli yukselt (`68/82 -> 76/90 -> 84/98 -> 88/100`), son olarak hem **CCW** hem **CW** 2/2 temiz tam tur dogrula!

---

## 5. Sanal Pist Simulatoru Kullanimi (Opsiyonel, Pist Disi Hizli Test)

Yeni ayar yuklemeden once saniyeler icinde `pyb-2` geometrisiyle test edebilirsin:
```bash
python3 -c "
import sys; sys.path.insert(0, 'scripts')
from pybricks_sim import run_sim
for yon in ('ccw', 'cw'):
    txt, w = run_sim('pyb2_main.py', yon=yon, pil_mv=8300, grip_omega=380.0,
                     sensor_ileri=104.0, dis_one=0.0, ic_y=16.0, dis_y=48.0,
                     iz_mm=136.0, vmax_ref_deg=1095.0*1.40)
    son = [l for l in txt.splitlines() if 'BITIS_ADAY' in l or 'DUR_' in l][-2:]
    print(yon, round(w.t_ms/1000, 2), 'sn |', ' // '.join(son))
"
```
*(Not: `pybricks_sim.py` varsayilan olarak `Port.E/F` ve `C,A,B,D` portlarini simule eder; `pyb2_main.py`'de gercek `pyb-2` portlari farkliysa sim testi icin gecici port eslemesi gerekebilir.)*
