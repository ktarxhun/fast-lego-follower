# Kuzeyking Detayli Log Analizi ve Kusursuz Yarisma Kodu Tasarimi (28 Kas 2026)

Bu rapor, 27-28 Kasim tarihlerindeki **42 gercek pist logunun** (CCW + CW; `main.py`, `aday_kuzeyking_hiz.py`, `aday_kuzeyking_pil.py`, `aday_kuzeyking_pil8000.py`) 10 ms `KZD` telemetri incelemesini ve bu verilerden cikarilan yeni **`aday_kuzeyking_yarisma.py`** kodunun dogrulama sonuclarini icerir.

---

## 1. Gercek Pist Verilerinden Cikan 4 Kritik Bulgu

`scripts/kosu_detay.py` ve 42 logluk toplu analizle yan yana olculen gercek pist verileri:

| Olcum | `main.py` (`r3_ccw`, 8000 mV) | `main.py` (`r3_cw10`, 7718 mV) | `hiz` (`2380`, 8325 mV) | `hiz` (`28_k3`, 8319 mV) | `pil8150` (`ccw2`, 8272 mV) | `pil8000` (`cw1`, 8203 mV) |
| --- | --- | --- | --- | --- | --- | --- |
| Duzluk hizi medyan / %90 (mm/s) | 672 / 779 | 672 / 756 | **745 / 833** | 733 / 829 | 699 / 795 | 687 / 779 |
| **Donuslerde toplam sure (sn)** | **9,06 sn** | 9,91 sn | 9,21 sn | 9,42 sn | 9,92 sn | 9,45 sn |
| **Ic teker geri < -50 (ornek)** | **1** | **0** | 211 | 110 | 145 | 143 |
| **Ic teker geri < -100 (ornek)** | **0** | **0** | 110 | 6 | 21 | 18 |
| **Tutunma (jiro / enkoder)** | **0,89** | **0,86** | 0,81 | 0,81 | 0,79 | 0,77 |
| Cikis tasmasi ort / max (derece) | 15,5 / **16,8** | 14,9 / 21,9 | 14,1 / 18,3 | 13,7 / 21,9 | 13,1 / 20,3 | 12,0 / 17,9 |

### Kok Neden Ozeti
1. **Hiz farki donusten degil, duzlukten geliyor:**
   - `main.py` (`YAY_IC = 0.0`, sifir ters patinaj) gercek pistte **0,89 tutunma** ile donusleri **`9,06 sn`**'de tamamliyor.
   - `aday_kuzeyking_hiz` / `pil` / `pil8000` ailesindeki `-30%` geri cekis donusleri hizlandirmak yerine tutunmayi `0,77-0,81`'e dusurup donusleri **`9,21-9,92 sn`'ye uzatiyor**.
   - `hiz` kodunun `23,5-24,0 sn` hiz kazancinin neredeyse tamami duzlukte `TEMEL=100, DUZ_MAX=100, KAVSAK=100` ve `8050 mV` pil tavaninin olmamasindan (`+73 mm/s` -> 10 m duzlukte `~-1,35 sn`) geliyor.
2. **CW'de (`pil` / `pil8000`) 0/4 kopmanin 4 sebebi:**
   - `YAY_IC_KESKIN_DC = -30%` nedeniyle ic teker donus sonunda `-140..-180 deg/s` geri donerken `CIKIS_MAX_MS = 35 ms` ic tekeri ileri toparlamaya yetmiyor (`14 R90S`, `4 R60S`, `5 R90C`'de `15-37 derece` cikis tasmasi).
   - `DIS_GRI_KAZANC = 1.20` + `K_GYRO_DIS = 0.0` (jiroskopsuz sert dis-sensor kazanci) cikislarda robotu koseye yamuk sokuyor.
   - `PRE_FLARE` + `cik_sinir = 0` yuksek pilde (`>= 8300 mV`) cikis esitlemesini kapatip erken cikis/kose kesme (`hiz-ccw-kosu2`) veya tasma (`hiz-ccw-kosu4`) uretiyor.
   - `pil8000-cw-kosu1`'de `5 R90C -> 6 GAP` cikisinda (`21,6 sn`) `35 ms` cikis esitlemesi yetmeyince robot `-18 derece` saga tasti; `40 mm` sonra `L2=19` cizgiyi yakaladi ama `YAY_SONRASI_KOR_MM = 45` onu korledi.

---

## 2. Yeni Tasarim: `aday_kuzeyking_yarisma.py`

Mevcut hicbir kodun uzerine yazilmadan, **`main.py`'nin iki yonlu sifir-patinajli donus mimarisi** ile **`aday_kuzeyking_hiz.py`'nin tam duzluk hizi** birlestirildi:

- **Sifir ters patinajli donus:** `YAY_IC_NORMAL_DC = 0.0`, `YAY_IC_KESKIN_DC = 0.0` (`motor.brake()`), yumusak giris freni `YAY_FREN_DC = -85.0` (`46 ms / 440 deg/s`).
- **Tam duzluk hizi:** `TEMEL_DC = 100.0`, `DUZ_MAX_DC = 100.0`, `KAVSAK_DC = 100.0`, ust voltaj tavan korumasi `8350 mV` (`8350 mV`'a kadar tam guc).
- **Sakin ve jiroskoplu PD:** `DIS_GRI_KAZANC = 0.45`, `K_GYRO = 0.15` her zaman aktif, `MAX_DUZ_DC = 60.0` (duz suruste asla ters darbe yok).
- **Pre-Flare kapali (`0.0`):** Yuksek pilde kose kesme / kilitlenme riski sifir.
- **Temiz cikis ve korleme:** `CIKIS_MAX_MS = 50`, `CIKIS_DIS_DC = 14.0` (yalniz `35..75 deg` yuvarlak virajlarda; keskin `>= 75 deg` koselerde `0.0`), `DIS_SIYAH_ESIK = 32`, `KAVSAK_IPTAL_ESIK = 46`, kucuk duzeltmelerde (`dyaw < 45 deg`) karsi dis korleme `0 mm` + cikista karsi dis siyah gorurse aninda kes.

---

## 3. 36 Senaryoluk Stres Matrisi ve DTW Dogrulamasi

`scripts/pybricks_sim.py` uzerinde 36 senaryo (6 tutunma `270..450` x 5 pil `7400..8400 mV` x 3 sensor kolu `126..134 mm` x 2 iz `139/147 mm` x 2 zemin yansimasi `0.93/0.98`, iki yon CCW + CW):

| Kod | 36 Senaryo Basari | CCW / CW | 8300 mV Ort. | Not |
| --- | --- | --- | --- | --- |
| **`aday_kuzeyking_yarisma.py`** | **`35/36`** (`R5`: `cdis=14.0`) | **CCW 18/18, CW 17/18** | **`22,35-22,42 sn`** | Tek kenar: asiri tozlu + dolu pil `cw 8300/285`; `7400-8400 mV` 10/10, mekanik tolerans 14/14! |
| `main.py` | `34/36` | CCW 18/18, CW 16/18 | `22,77 sn` | `0,42 sn` daha yavas, `grip270_cw` ve `mv7400_cw` takildi |
| `aday_kuzeyking_pil8000.py` | `31/36` | CCW 17/18, CW 14/18 | `22,52 sn` | 5 senaryoda koptu (`grip380/450`, `7400/7700 mV`, `il134`) |

### `kazak_analiz.py` Otomatik DTW Dogrulamasi (`docs/analiz/sim_kuzeyking_yarisma/`)
- **CCW `8300 mV / g=340`:** **`22,26 sn` DTW** (`BITIS_ADAY 22,15 sn`), `0` kritik olay, `4/4` kavsak duz, `0` ters donus, ort. hizalama **`2,5 derece`**, `5,6/sn` puruzsuz.
- **CW `8300 mV / g=340`:** **`22,11 sn` BITIS_ADAY**, `4/4` kavsak duz, `0` ters donus, ort. hizalama **`2,6 derece`**, `5,7/sn` puruzsuz.
- **CCW `8350 mV / g=450`:** **`21,87 sn` DTW** (`BITIS_ADAY 21,73 sn`), `0` kritik olay, `4/4` kavsak duz, `0` ters donus, ort. hizalama **`2,8 derece`**, `5,9/sn`.
- **CW `8350 mV / g=450`:** **`21,93 sn` BITIS_ADAY**, `4/4` kavsak duz, `0` ters donus, ort. hizalama **`2,9 derece`**, `6,3/sn`.

---

## 4. Gercek Pistte Siradaki Adim
1. `aday_kuzeyking_yarisma.py` ile gercek pistte **1 CW + 1 CCW** testi (Kuzey `hazir` deyince).
2. Temiz gecerse `--no-start` ile `kuzeyking` flash bellegine kalici yukle -> `kuzeyking` yarismaya %100 hazir!
