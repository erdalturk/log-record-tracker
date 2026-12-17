import tkinter as tk
from pandastable import Table
import pandas as pd

# CSV dosyasını okutma
gunluk = pd.read_csv("günlük.csv", sep=";", encoding="utf-8")

# print(gunluk.head()) csv dosyasının ilk 5 satırını terminalde gösterir.
# kontrol etmek için kullanıldı.

# Ana GUI ekranı
ekran = tk.Tk()
ekran.title("Log Kayıt Takip Sistemi")
ekran.geometry("900x750")
ekran.configure(bg="black")

# Başlık
baslik1 = tk.Label(ekran, text="Oyun - Bahis - Kumar sitelerine giriş yapan IP adresleri",
                    font=("Aptos", 20, "bold"), bg="black", fg="white")
baslik1.pack(pady=20)

# Kategori seçimi
kategori_var = tk.StringVar()
kategori_var.set("Seçiniz")
secenekler = ["Oyun", "Bahis", "Kumar","boş kontrol", "Gaming"]


kategori_menu = tk.OptionMenu(ekran, kategori_var, *secenekler)
kategori_menu.pack(pady=10)

# Web sitesi sayısı
site_sayisi_label = tk.Label(ekran, text="Seçilen kategoriye ait web sitesi sayısı: 0",
                              font=("Aptos", 14, "bold"), bg= "black", fg="white")
site_sayisi_label.pack(pady=10, padx=10)

# Listbox
listbox = tk.Listbox(ekran, width=80, height=20)
listbox.pack(pady=10)
listbox.config(bg="gray", fg="black", font=("Aptos", 12))

# Filtreleme işlevi
def filtre_uygula():
    secilen_kategori = kategori_var.get()
    filtrem = gunluk[gunluk["Kategori"].str.contains(secilen_kategori, case=False)]

    site_sayisi = gunluk[gunluk["Kategori"] == secilen_kategori]["Web Sitesi"].count()
    site_sayisi_label.config(text=f"Seçilen kategoriye ait web sitesi sayısı: {site_sayisi}", bg="navyblue" )

    listbox.delete(0, tk.END)
    listbox.config(bg="white", fg="black")
    #listbox.insert(tk.END, " "*65 + "IP Adresi - Web Sitesi" + " "*65)
    listbox.insert(tk.END, f"{'IP Adresi':<45}" + f"{'-':<30}" + "" + f"{'Web Sitesi':<50}")
    listbox.insert(tk.END, "-"*90)

    
    if filtrem.empty:  # Eğer filtrelenmiş veri yoksa, kullanıcıya bilgi göster
        listbox.config(bg="white", fg="red")
        listbox.insert(tk.END, "Bu kategoriye ait veri bulunamadı.")
    else:
        for _, row in filtrem.iterrows():
            #listbox.insert(tk.END, f"{row['IP Adresi']} - {row['Web Sitesi']}")
            listbox.insert(tk.END, f"{row['IP Adresi']:<30}{row['Web Sitesi']:>50}")


# Filtre butonu
filtre_buton = tk.Button(ekran, text="Filtreyi Uygula", command=filtre_uygula, font= ("Aptos", 10, "bold"), bg="black", fg="white")
filtre_buton.pack(pady=10)

# Yeni pencere açarak log kayıtlarını gösterme
def log_kayitlarini_goster():
    yeni_pencere = tk.Toplevel(ekran)
    yeni_pencere.title("Tüm Log Kayıtları (Pandastable)")
    yeni_pencere.geometry("1000x600")

    tablo = tk.Frame(yeni_pencere)
    tablo.pack(fill=tk.BOTH, expand=True)

    pt = Table(tablo, dataframe=gunluk, showtoolbar=True, showstatusbar=True)
    pt.show()

# Log kayıtlarını gösteren buton
log_buton = tk.Button(ekran, text="Log Kayıtlarını Göster", command=log_kayitlarini_goster, font=("aptos", 10, "bold"), bg="darkblue", fg="white")
log_buton.pack(pady=10)

# Uygulamayı başlat
ekran.mainloop()