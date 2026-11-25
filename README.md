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

- `main.py`: Aktif Pybricks sürüş kodu
- `tests/`: Sensör kalibrasyonu ve motor tepki testleri
- `scripts/`: Pist haritası ve yoğun log (`KZD`) analiz araçları (`kazak_analiz.py`)
- `docs/`: Pist PDF'i, saha logları ve analiz kartları
- `AGENTS.md`: Çoklu AI ortak karar ve deney günlüğü
