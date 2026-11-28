# Fast LEGO Follower (Pybricks)

LEGO SPIKE Prime (Pybricks v4.1.3) üzerinde çalışan, 4 renk sensörlü yüksek hızlı çizgi izleyen robot projesi.
Hedef turnuva: **Fibonacci International Robot Olympiad: LEGO Line Following (LLF)**, hedef ham tur süresi **<= 21 sn** (pist `14,1 m`, 29 dönüş, 4 kavşak, 1 kesikli bölüm).

## Donanım (Boğaziçi 2 Şasisi / Pybricks Hub: `kuzeyking`)

- **Hub:** LEGO SPIKE Prime (`kuzeyking`, Pybricks `v4.1.3`, BLE MAC `D0:CF:AD:EA:2D:4F`)
- **Sol Motor:** `Port E` (`Direction.COUNTERCLOCKWISE`)
- **Sağ Motor:** `Port F` (`Direction.CLOCKWISE`)
- **Renk Sensörleri (soldan sağa):**
  - `Port C`: Sol Dış (1 stud önde)
  - `Port A`: Sol İç
  - `Port B`: Sağ İç
  - `Port D`: Sağ Dış (1 stud önde)
- **Tekerlekler:** 88 mm çap (`276,46 mm/tur`, `0,768 mm/derece`), doğrudan tahrik (dişli yok).

## Kullanım

```bash
# Sensör beyaz/siyah/hava kalibrasyonu (motorlar kapalı)
./run.sh tests/kalibre_sensor.py

# Ana sürüş kodunu BLE ile yükle ve başlat (log kaydederek)
./run.sh main.py

# Sadece yükle, başlatma (yarışma için hub'a kaydet)
pybricksdev run ble --name kuzeyking --no-start main.py

# Koşu logundan haritalı kart üret
python3 scripts/kazak_analiz.py docs/loglar/<log>.txt
```

## Dizin Yapısı

- `main.py`: `kuzeyking` (1:1) iki yönde kanıtlı güvenli yarışma sigortası (`24,93 sn` CCW / `26,72 sn` CW)
- `aday_kuzeyking_hiz.py`: `kuzeyking` (1:1) en hızlı aday (`23,46 sn` rekor, 3/3 sınav geçti, sim 10/10)
- `aday_disli_20sn.py`: `1,40x` dişli + geniş sensör barı (`+-16 / +-48 mm`) için `<= 20 sn` adayı (`19,82 / 19,92 sn` sim)
- `pyb3_main.py`: `pyb-3` / Boğaziçi 4 (`1,40x`, dar bar `+-12 / +-36 mm`) geliştirme kodu (`v5.2`)
- `surum/`: Dokunulmaz arşiv sürümleri (`r2_29sn.py`, `v22_temiz_27sn.py`, `v24_tamtur_28sn.py`, `v25_temiz_26sn.py`, `v25_ccw_cw_25sn.py`, `hiz_23sn_3of3.py`)
- `docs/KOD_REHBERI.md`: Tüm kodların detaylı özellikleri, hızları ve altyapı seçim rehberi
- `tests/`: Sensör kalibrasyonu ve motor tepki testleri
- `scripts/`: Pist haritası, BLE köprüsü, simülatör (`pybricks_sim.py`) ve yoğun log (`KZD`) analiz araçları (`kazak_analiz.py`)
- `docs/`: Pist PDF'i, saha logları, analiz kartları ve 3D CAD tasarımları
- `AGENTS.md`: Çoklu AI ortak karar ve deney günlüğü
