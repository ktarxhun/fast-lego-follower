# Onur Icin PYB-2 Hizli Baslangic Rehberi

Bu klasor (`pyb-2`), **PYB-2** (`Halil` Hub, `1,40x` disli roket) robotunu baska bir laptoptan **Claude Code** ile hizli ve sorunsuz gelistirmen icin tek parca hazir paket olarak olusturuldu. Kuzey kendi laptopundan `pyb-3` uzerinde calisirken sen buradan bagimsiz olarak `pyb-2`'yi 20 sn altina cekebilirsin.

---

## 1. Bu Klasorde Neler Var?

- **`CLAUDE.md`**: Claude Code'un acilir acilmaz otomatik okuyacagi tum teknik brifing (robot olculeri, 1,40x disli uyarilari, yarisma kurallari, 2 gunde pistten cikan tum dersler).
- **`pyb2_main.py`**: `pyb-2` icin hazir baslangic surus kodu (`kuzeyking`'de `26,69 sn` 0 olay atan `v2.5` + `K2` tabanli, `1,40x` disliye ve `136 mm` ize uyarlanmis guvenli baslangic hiziyla).
- **`tests/pyb2_port_tani.py`**: Motorlari HIC calistirmadan 6 saniyede hangi portun hangi sensor oldugunu ve siyah/beyaz kalibrasyonunu olcen arac.
- **`referans/v25_temiz_26sn.py`**: Mevcut `kuzeyking` robotunda gercek pist rekoru (`26,69 sn`, 0 olay) atan referans kod.
- **`scripts/kazak_analiz.py` ve `scripts/pybricks_sim.py`**: Kosu loglarindan otomatik pist haritasi/donus tablosu cikaran analizci ve sanal pist simulatoru.
- **`PYB2_model.mpd` + fotograflar**: `pyb-2`'nin 3B tasarimi ve gercek fotolari.

---

## 2. Kurulum (Ilk Seferde 2 Dakika)

Bilgisayarinda terminal (komut satiri) ac ve su komutu calistir:

```bash
pip install pybricksdev numpy matplotlib
```

*(Eger Linux'ta `pip` sistem korumasi verirse `pipx install pybricksdev` veya `pip install --user --break-system-packages pybricksdev numpy matplotlib` kullan. Analiz ve simulator icin `numpy matplotlib` gerekir; sadece robota kod yuklemek icin `pybricksdev` yeterlidir.)*

> **Alternatif (Bluetooth CLI sorun cikarirsa):** Hicbir sey kurmadan Chrome tarayicisinda `https://code.pybricks.com` acip Bluetooth'la `pyb-2`'ye baglanabilir ve `pyb2_main.py` kodunu dogrudan yapistirip calistirabilirsin.

---

## 3. Claude Code'u Baslatma (Tek Satir!)

1. Terminali bu **`pyb-2`** klasorunun icinde ac (`cd pyb-2`).
2. Claude Code'u baslat (`claude`).
3. Ilk mesaj olarak su satiri aynen yapistir:

```text
CLAUDE.md dosyasini oku. pyb-2 ile once sifir hareketli port ve kalibrasyon testini yapalim, sonra ilk guvenli tam tura cikalim.
```

Claude Code `CLAUDE.md` dosyasini okuyunca her seyi bilecek ve seni adim adim yonlendirecek.

---

## 4. Pistte Unutmaman Gereken 5 Altin Kural

1. **Guvenlik:** Claude Code'a sen acikca **`"hazir"`** demeden robot hareket ettirilmez. Ilk motor yon testinde robotu mutlaka pistte bos alanda (veya elinde havada) tut.
2. **Lastik temizligi ve pil:** Her 2-3 kosuda iki mavi lastigi nemli bez veya bantla sil (tutunmayi ciddi artirir). Molalarda Hub'a USB-C kablosunu takili birak; hem sarj olur hem de Pybricks'in 5 dakikalik otomatik uykusuna girmez.
3. **1,40x disli + ters Hub uyarisi:** `pyb-2`'de `28T -> 20T` disli teker yonunu ters cevirir ve Hub 180 derece ters takilidir (guc tusu onde). O yuzden direkt tam gaz vermeden once mutlaka Claude Code'un yaptiracagi port tanima ve 2 saniyelik yavas yon kontrolunu gec.
4. **Rota hafizasi YASAK:** Yarisma kurallari geregi kod pisti ezberlemez; ayni kod hem normal yonde (CCW) hem ters yonde (CW) tam tur atabilmelidir.
5. **Kuzey'le paylasim:** Temiz ve hizli tam tur atan her surumu (`pyb2_main.py` + `loglar/` altindaki son logu) Kuzey'e at; Kuzey `pyb-3` ile karsilastirip en iyi ayarlari ortak kullanacak.
