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
- [Antigravity, 2026-11-25] GitHub private repo oluşturuldu ve bağlandı: `https://github.com/ktarxhun/fast-lego-follower`.
- [Antigravity, 2026-11-25] Otomatik yerinde kalibrasyon (`tests/oto_kalibre.py`, pil `8266 mV`) başarıyla tamamlandı:
  - Sensör ham değerleri (siyah / beyaz / aralık): `L2(C)` `7.2 / 56.2` (`49.0`), `L1(A)` `7.1 / 61.3` (`54.2`), `R1(B)` `8.0 / 66.0` (`58.0`), `R2(D)` `7.0 / 57.7` (`50.7`).
  - Motor ve IMU yönü doğrulandı: `Port.E` (`CCW`) sol, `Port.F` (`CW`) sağ; sola komut `(-35, +35)` -> `heading` negatif (`-13.3°`), `angular_velocity(Axis.Z)` pozitif (`+158.4 deg/s`); sağa komut `(+35, -35)` -> `angular_velocity(Axis.Z)` negatif (`-161.7 deg/s`).
- [Antigravity, 2026-11-25] İlk Pybricks sürüş kodu `main.py` yazıldı ve `--no-start` ile `kuzeyking` flash belleğine derlenip yüklendi (`7.44 KB`): sensör başına `0-100` normalizasyon, `dc()` doğrudan PWM (`TEMEL_DC=62`, `DUZ_MAX_DC=76`, `YAY_DIS_DC=88`), 2 ms kontrol döngüsü, donanım gyro sönümlemesi (`K_GYRO=0.10`), dönüş başında 45 ms aktif ters fren (`-38%`), 35 ms kavşak iptali (`K_IPTAL`), ok tuşuyla (`DUR_DUGME`) ve havada (`DUR_HAVADA`) tam `KZD` kayıt dökümü (`kazak_analiz.py` uyumlu). İlk pist koşusu için Kuzey'in hazır onayı bekleniyor.
