# Fast LEGO Follower (Pybricks)

LEGO SPIKE Prime (Pybricks v4.1.3) üzerinde çalışan, 4 renk sensörlü yüksek hızlı çizgi izleyen robot projesi.
Hedef turnuva: **Fibonacci International Robot Olympiad: LEGO Line Following (LLF)** (pist `14,1 m`, 29 dönüş, 4 kavşak, 1 kesikli bölüm).

## Yarışma Final Kodları

Resmi **Fibonacci International Robot Olympiad: LEGO Line Following (LLF)** yarışmasında **`26,04 sn`** tam tur süresiyle başarıyla tamamlanan final kodları:

- `kuzeyking_yarisma_final.py`: `kuzeyking` (1:1 doğrudan tahrik) için saha kalibrasyonlu, kenar/kavşak, GAP ve havada durma korumalı kesin yarışma finali (`26,04 sn` resmi yarışma koşusu).
- `kuzeyking_hiz_final.py`: `kuzeyking` (1:1) için düzlük/kavşak hızı artırılmış (`DUZ_MAX=100`, `KAVSAK=100`) hızlı yarışma sürümü.
- `pyb3_yarisma_final.py`: `pyb-3` (`1,40x` dişli, dar sensör barı) için uyarlanmış yarışma finali.

## Donanım (Boğaziçi 2 Şasisi / Pybricks Hub: `kuzeyking`)

- **Hub:** LEGO SPIKE Prime (`kuzeyking`, Pybricks `v4.1.3`)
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
./run.sh kuzeyking_yarisma_final.py

# Sadece yükle, başlatma (yarışma için hub'a kaydet)
pybricksdev run ble --name kuzeyking --no-start kuzeyking_yarisma_final.py

# Koşu logundan haritalı kart üret
python3 scripts/kazak_analiz.py docs/loglar/<log>.txt
```

## Dizin Yapısı

- `kuzeyking_yarisma_final.py`, `kuzeyking_hiz_final.py`, `pyb3_yarisma_final.py`: Nihai yarışma kodları.
- `main.py`: `kuzeyking` (1:1) iki yönde kanıtlı güvenli geliştirme tabanı (`24,93 sn` CCW / `26,72 sn` CW).
- `aday_*.py`: Çeşitli pist bölümleri ve hız profilleri için test edilmiş aday sürümler.
- `surum/`: Arşiv sürümleri (`r2_29sn.py`, `v22_temiz_27sn.py`, `v24_tamtur_28sn.py`, `v25_temiz_26sn.py`, `v25_ccw_cw_25sn.py`, `hiz_23sn_3of3.py`).
- `docs/KOD_REHBERI.md`: Tüm kodların detaylı özellikleri, hızları ve altyapı seçim rehberi.
- `tests/`: Sensör kalibrasyonu ve motor tepki testleri.
- `scripts/`: Pist haritası, BLE köprüsü, simülatör (`pybricks_sim.py`) ve yoğun log (`KZD`) analiz araçları (`kazak_analiz.py`).
- `docs/`: Pist PDF'i, saha logları, analiz kartları ve 3D CAD tasarımları.
- `AGENTS.md`: Çoklu AI ortak karar ve deney günlüğü.
