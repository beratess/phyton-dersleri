import json
import numpy as np
import pandas as pd

# ==============================================================================
# 19. BOLUM: NUMPY - DIZI YONETIMI, INDEKSLEME, BROADCASTING VE LINEER CEBIR
# ==============================================================================

# Farkli tiplerde ve boyutlarda array olusturma
zeros_matris = np.zeros((3, 4), dtype=np.int32)
ones_matris = np.ones((2, 3))
aralik_dizi = np.arange(0, 50, 5)
esit_aralik = np.linspace(0, 1, 6)
rastgele_notlar = np.random.randint(35, 100, size=(5, 4))

print("Zeros:\n", zeros_matris)
print("Aralik:", aralik_dizi)
print("Linspace:", esit_aralik)
print("5 Ogrenci x 4 Sinav Not Matrisi:\n", rastgele_notlar)

# Eksene gore (axis=0 satir/sutun bazli) istatistikler
ogrenci_ortalamalari = np.mean(rastgele_notlar, axis=1)
sinav_ortalamalari = np.mean(rastgele_notlar, axis=0)
sinav_en_yuksek = np.max(rastgele_notlar, axis=0)
sinav_en_dusuk = np.min(rastgele_notlar, axis=0)

print("Ogrenci ortalamalari:", ogrenci_ortalamalari)
print("Sinav ortalamalari:", sinav_ortalamalari)
print("Sinav max/min:", sinav_en_yuksek, "/", sinav_en_dusuk)

# Dilimleme (Slicing) ve kosullu maskeleme (Boolean Indexing)
ilk_uc_ogrenci_ilk_iki_sinav = rastgele_notlar[:3, :2]
basarili_notlar = rastgele_notlar[rastgele_notlar >= 70]
print("Alt matris:\n", ilk_uc_ogrenci_ilk_iki_sinav)
print("70 ve uzeri tum notlar:", basarili_notlar)

# Broadcasting: (5, 4) matrise (4,) boyutlu bonus dizisi ekleme
bonus_puanlar = np.array([5, 0, 3, 2])
guncel_notlar = np.clip(rastgele_notlar + bonus_puanlar, 0, 100)
print("Bonus eklenmis notlar (max 100):\n", guncel_notlar)

# Sekil degistirme (reshape / ravel) ve matris carpimi
matris_a = np.array([[1, 2, 3], [4, 5, 6]])
matris_b = np.array([[7, 8], [9, 10], [11, 12]])
matris_carpimi = matris_a @ matris_b
duz_liste = matris_carpimi.ravel()
print("Matris carpimi (2x2):\n", matris_carpimi)
print("Tek boyuta indirilmis:", duz_liste)


# ==============================================================================
# 20. BOLUM: PANDAS - VERI TEMIZLEME, FILTRELEME, GRUPLAMA VE BIRLESTIRME
# ==============================================================================

siparis_verisi = {
    "SiparisID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008],
    "Musteri": ["Ali", "Ayse", "Mehmet", "Zeynep", "Can", "Elif", "Burak", "Selin"],
    "Sehir": ["Sakarya", "Duzce", "Istanbul", "Sakarya", "Ankara", "Duzce", "Izmir", "Sakarya"],
    "Kategori": ["Elektronik", "Kitap", "Elektronik", "Ev", "Spor", "Elektronik", "Kitap", "Spor"],
    "Adet": [1, 3, 2, 1, 2, 1, 4, None],
    "BirimFiyat": [18500.0, 220.0, 4200.0, 3100.0, 1450.0, 9800.0, 180.0, 2300.0],
    "Durum": ["Tamamlandi", "Tamamlandi", "Iptal", "Tamamlandi", "Tamamlandi", "Tamamlandi", "Kargoda", "Tamamlandi"],
}

df = pd.DataFrame(siparis_verisi)

# Eksik veri kontrolu ve doldurma
print("\nEksik veri sayilari:\n", df.isna().sum())
df["Adet"] = df["Adet"].fillna(1).astype(int)

# Yeni hesaplanan sutunlar
df["ToplamTutar"] = df["Adet"] * df["BirimFiyat"]
df["KDVDahilTutar"] = (df["ToplamTutar"] * 1.20).round(2)

# Cok kosullu filtreleme (sadece tamamlanan ve 1000 TL uzeri siparisler)
gecerli_satislar = df[(df["Durum"] == "Tamamlandi") & (df["ToplamTutar"] >= 1000)].copy()
gecerli_satislar = gecerli_satislar.sort_values(by="ToplamTutar", ascending=False)
print("\nGecerli Yuksek Tutarli Satislar:\n", gecerli_satislar[["SiparisID", "Musteri", "Sehir", "ToplamTutar"]])

# Groupby + agg ile coklu metrik hesaplama
kategori_ozeti = (
    df[df["Durum"] != "Iptal"]
    .groupby("Kategori", as_index=False)
    .agg(
        SiparisSayisi=("SiparisID", "count"),
        ToplamAdet=("Adet", "sum"),
        Ciro=("ToplamTutar", "sum"),
        OrtalamaSepet=("ToplamTutar", "mean"),
    )
)
print("\nKategori Bazli Satis Ozeti:\n", kategori_ozeti)

# Sehir ve kategori kiriliminda pivot tablo
pivot_ciro = pd.pivot_table(
    df[df["Durum"] != "Iptal"],
    values="ToplamTutar",
    index="Sehir",
    columns="Kategori",
    aggfunc="sum",
    fill_value=0,
)
print("\nSehir x Kategori Ciro Pivot Tablosu:\n", pivot_ciro)

# Ilave tablo ile merge islemi
sehir_bolge_df = pd.DataFrame({
    "Sehir": ["Sakarya", "Duzce", "Istanbul", "Ankara", "Izmir"],
    "Bolge": ["Marmara", "Karadeniz", "Marmara", "Ic Anadolu", "Ege"],
})
birlesik_df = pd.merge(df, sehir_bolge_df, on="Sehir", how="left")
print("\nBolge bilgisi eklenmis ilk 3 satir:\n", birlesik_df[["SiparisID", "Sehir", "Bolge", "ToplamTutar"]].head(3))


# ==============================================================================
# 21. BOLUM: VERI GORSELLESTIRME (MATPLOTLIB - COKLU GRAFIK VE OZELLESTIRME)
# ==============================================================================

def grafik_raporu_olustur(df_satis, kategori_df):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nmatplotlib yuklu degil; 'pip install matplotlib' ile kurabilirsiniz.")
        return

    fig, eksenler = plt.subplots(1, 2, figsize=(12, 4.5))

    # Sol grafik: Siparislere gore toplam tutar dagilimi
    eksenler[0].bar(df_satis["Musteri"], df_satis["ToplamTutar"], color="#2b6cb0")
    eksenler[0].set_title("Musteri Bazli Siparis Tutari")
    eksenler[0].set_xlabel("Musteri")
    eksenler[0].set_ylabel("Tutar (TL)")
    eksenler[0].tick_params(axis="x", rotation=30)
    eksenler[0].grid(axis="y", linestyle="--", alpha=0.5)

    # Sag grafik: Kategori bazli toplam ciro
    eksenler[1].barh(kategori_df["Kategori"], kategori_df["Ciro"], color="#2f855a")
    eksenler[1].set_title("Kategori Bazli Toplam Ciro")
    eksenler[1].set_xlabel("Ciro (TL)")
    eksenler[1].set_ylabel("Kategori")
    eksenler[1].grid(axis="x", linestyle="--", alpha=0.5)

    plt.suptitle("Satis ve Ciro Analiz Paneli", fontsize=13)
    plt.tight_layout()
    # plt.savefig("satis_analizi.png", dpi=150)
    # plt.show()
    plt.close(fig)


grafik_raporu_olustur(df, kategori_ozeti)


# ==============================================================================
# 24. BOLUM: VERI ISLEME, JSON KAYIT, LOGLAMA VE OTOMASYON AKIŞI
# ==============================================================================

ham_telemetri_json = """
{
    "istasyon_id": "IST-04",
    "konum": "Merkez Kampus",
    "kayit_tarihi": "2026-12-13",
    "okumalar": [
        {"zaman": "08:00", "sicaklik_c": 18.2, "nem_yuzde": 58, "batarya_v": 4.12},
        {"zaman": "09:00", "sicaklik_c": 20.6, "nem_yuzde": 54, "batarya_v": 4.09},
        {"zaman": "10:00", "sicaklik_c": 24.4, "nem_yuzde": 49, "batarya_v": 4.05},
        {"zaman": "11:00", "sicaklik_c": 27.1, "nem_yuzde": 44, "batarya_v": 4.01},
        {"zaman": "12:00", "sicaklik_c": 29.5, "nem_yuzde": 39, "batarya_v": 3.96}
    ]
}
"""


def telemetri_analiz_et(json_metni, sicaklik_esigi=26.0, dusuk_batarya_esigi=4.00):
    paket = json.loads(json_metni)
    okumalar = paket.get("okumalar", [])

    if not okumalar:
        return {"durum": "bos_veri", "uyarilar": []}

    sicakliklar = [item["sicaklik_c"] for item in okumalar]
    nemler = [item["nem_yuzde"] for item in okumalar]
    voltajlar = [item["batarya_v"] for item in okumalar]

    uyarilar = []
    for kayit in okumalar:
        if kayit["sicaklik_c"] >= sicaklik_esigi:
            uyarilar.append({
                "zaman": kayit["zaman"],
                "tip": "YUKSEK_SICAKLIK",
                "deger": kayit["sicaklik_c"],
            })
        if kayit["batarya_v"] <= dusuk_batarya_esigi:
            uyarilar.append({
                "zaman": kayit["zaman"],
                "tip": "DUSUK_BATARYA",
                "deger": kayit["batarya_v"],
            })

    ozet = {
        "istasyon_id": paket["istasyon_id"],
        "konum": paket["konum"],
        "kayit_tarihi": paket["kayit_tarihi"],
        "kayit_sayisi": len(okumalar),
        "sicaklik": {
            "min": min(sicakliklar),
            "max": max(sicakliklar),
            "ortalama": round(sum(sicakliklar) / len(sicakliklar), 2),
        },
        "nem_ortalama": round(sum(nemler) / len(nemler), 2),
        "batarya_son_voltaj": voltajlar[-1],
        "uyari_sayisi": len(uyarilar),
        "uyarilar": uyarilar,
    }
    return ozet


rapor_sonucu = telemetri_analiz_et(ham_telemetri_json)
print("\nTelemetri Analiz Ozeti:\n", json.dumps(rapor_sonucu, ensure_ascii=False, indent=2))

with open("telemetri_raporu.json", "w", encoding="utf-8") as cikti_dosyasi:
    json.dump(rapor_sonucu, cikti_dosyasi, ensure_ascii=False, indent=4)


# Birden fazla islem adimini sirayla calistiran basit otomasyon fonksiyonu
def gorev_hatti_calistir(adimlar):
    log_kayitlari = []
    for adim_adi, islem in adimlar:
        try:
            mesaj = islem()
            log_kayitlari.append(f"[OK] {adim_adi}: {mesaj}")
        except Exception as hata:
            log_kayitlari.append(f"[HATA] {adim_adi}: {hata}")
    return log_kayitlari


hat_loglari = gorev_hatti_calistir([
    ("Veri Dogrulama", lambda: f"{len(df)} siparis satiri islendi"),
    ("Rapor Dosyasi Yazma", lambda: "telemetri_raporu.json olusturuldu"),
    ("Uyari Kontrolu", lambda: f"{rapor_sonucu['uyari_sayisi']} uyari tespit edildi"),
])

print("\nOtomasyon Loglari:")
for satir in hat_loglari:
    print(satir)