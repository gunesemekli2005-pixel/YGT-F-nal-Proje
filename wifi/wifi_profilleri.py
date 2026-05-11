import os
import json
import tkinter as tk

sonuc_dosya = "wifi_aglari.json"

wifi_listesi = []

def wifi_aglarini_al():
    liste = []

    cikti = os.popen("netsh wlan show networks").read()
    satirlar = cikti.split("\n")

    for satir in satirlar:
        satir = satir.strip()

        if satir.startswith("SSID"):
            parcalar = satir.split(":")

            if len(parcalar) > 1:
                wifi_adi = parcalar[1].strip()

                if wifi_adi != "":
                    if wifi_adi not in liste:
                        liste.append(wifi_adi)

    return liste

def listeyi_guncelle():
    global wifi_listesi

    wifi_listesi = wifi_aglarini_al()

    liste_kutusu.delete(0, tk.END)

    sira = 1

    for wifi in wifi_listesi:
        liste_kutusu.insert(tk.END, str(sira) + ". " + wifi)
        sira = sira + 1

    toplam_yazi.config(text="Wi-Fi sayısı: " + str(len(wifi_listesi)))
    durum_yazi.config(text="Liste güncellendi.")

def json_kaydet():
    veri = {
        "wifi_sayisi": len(wifi_listesi),
        "wifi_aglari": wifi_listesi
    }

    dosya = open(sonuc_dosya, "w", encoding="utf-8")
    json.dump(veri, dosya, ensure_ascii=False, indent=4)
    dosya.close()

    durum_yazi.config(text="Wi-Fi ağları JSON dosyasına kaydedildi.P")

pencere = tk.Tk()
pencere.title("Görünen Wi-Fi Ağları")
pencere.geometry("450x390")
pencere.resizable(False, False)

baslik = tk.Label(pencere, text="Görünen Wi-Fi Ağları", font=("Arial", 16, "bold"))
baslik.pack(pady=10)

aciklama = tk.Label(pencere, text="Wi-Fi ağlarını listeler.")
aciklama.pack(pady=5)

liste_kutusu = tk.Listbox(pencere, width=45, height=12)
liste_kutusu.pack(pady=10)

toplam_yazi = tk.Label(pencere, text="Wi-Fi sayısı: 0")
toplam_yazi.pack(pady=5)

yenile_buton = tk.Button(pencere, text="Wi-Fi Ağlarını Yenile", width=25, command=listeyi_guncelle)
yenile_buton.pack(pady=5)

kaydet_buton = tk.Button(pencere, text="JSON'a Kaydet", width=25, command=json_kaydet)
kaydet_buton.pack(pady=5)

durum_yazi = tk.Label(pencere, text="")
durum_yazi.pack(pady=5)

listeyi_guncelle()

pencere.mainloop()