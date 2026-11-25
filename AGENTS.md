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
  - Görsel kuralı: Her saha koşusu (başarısızlar dahil) için `scripts/kazak_analiz.py` ile özet, numaralı pist haritası ve dış sensör tetik tablosu tek `_kart.png` olarak üretilip sohbete gömülür; önceki koşu varsa `--karsilastir` ile karşılaştırma PNG'si de üretilir.

## Donanım ve Bağlantı [Antigravity, 2026-11-25]
- **Hub:** `kuzeyking` (eski Boğaziçi 2 şasisi, Pybricks `fw 4.1.3`, `sw 1.7.0`, BLE MAC `D0:CF:AD:EA:2D:4F`, USB `0694:0009`).
- **Yükleme aracı:** `/home/kuzey/.local/bin/pybricksdev` (`pybricksdev run ble --name kuzeyking ...`, yükleme < 1 sn, flash'ta saklanır).
- **Portlar:**
  - Sol motor: `Port.E` (`Direction.COUNTERCLOCKWISE`)
  - Sağ motor: `Port.F` (`Direction.CLOCKWISE`)
  - Sensörler (soldan sağa): `Port.C` (Sol Dış, 1 stud önde), `Port.A` (Sol İç), `Port.B` (Sağ İç), `Port.D` (Sağ Dış, 1 stud önde).
- **Fiziksel ölçüler:** 88 mm tekerlek (1:1 doğrudan tahrik, 0,768 mm/deg), ~143 mm iz genişliği. Orijinal bellenimde %100 PWM ile boşta 1175 deg/s (`902 mm/s`) ölçülmüştü; Pybricks'te `dc()` ve `hub.imu.angular_velocity()` ile gerçek pist hızı ve dönüş tepkisi ölçülecek.

## Güncel Durum ve Sıradaki Adım [Antigravity, 2026-11-25]
- Repo ilk kurulumu tamamlandı, analiz araçları (`scripts/kazak_analiz.py`, `saha_olcu.json`, `saha-fibonacci-klasik.pdf`) taşındı.
- İlk test: `tests/kalibre_sensor.py` (motorlar kapalı) ile Pybricks `ColorSensor.reflection()` ölçeğinde 4 sensörün gerçek beyaz, siyah ve havada değerleri ölçülecek. Ardından `main.py` yazılıp ilk pist koşuları alınacak.
