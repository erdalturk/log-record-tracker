# Log Kayıt Takip ve Filtreleme Sistemi (`log-record-tracker`)

CSV formatındaki ağ/erişim loglarını **Pandas** ile okuyup **Tkinter** ve **Pandastable** arayüzü üzerinden kategori bazlı filtreleme ve tablo inceleme imkânı sunan masaüstü aracı.

---

## 1. Proje Amacı

Kurumsal ağ loglarında belirli kategorilerdeki (ör. *Oyun*, *Bahis*, *Kumar*, *Gaming*) web sitesi erişimlerini hızlıca süzmek, kategoriye ait toplam kayıt sayısını görmek ve tüm log veri setini ayrı bir tablo penceresinde incelemek için geliştirilmiştir.

---

## 2. Kullanılan Teknolojiler

- **Dil:** Python 3
- **Veri İşleme:** Pandas
- **Masaüstü Arayüzü:** Tkinter, Pandastable

---

## 3. Özellikler

- **Kategori Bazlı Filtreleme:** Açılır menüden seçilen kategoriye göre IP adresi ve web sitesi eşleşmelerini listeler, boş sonuçlarda kullanıcıyı uyarır.
- **Kayıt Sayacı:** Seçili kategoriye ait toplam web sitesi sayısını dinamik olarak gösterir.
- **Tam Tablo Görünümü:** `Log Kayıtlarını Göster` butonuyla tüm `günlük.csv` verisini araç çubuklu `pandastable` penceresinde açar.

---

## 4. Kurulum ve Çalıştırma

```bash
# 1. Repoyu klonlayın
git clone https://github.com/erdalturk/log-record-tracker.git
cd log-record-tracker

# 2. Sanal ortam oluşturup bağımlılıkları yükleyin
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # macOS / Linux

pip install -r requirements.txt

# 3. Uygulamayı başlatın
python main.py
```
