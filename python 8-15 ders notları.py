# 8-9. Bolum: Nesne Yonelimli Programlama (OOP) - Class, Inheritance, Special Methods
class Arac:
    kdv_orani = 0.20

    def __init__(self, marka, model, fiyat):
        self.marka = marka
        self.model = model
        self.fiyat = fiyat

    def kdv_dahil_fiyat(self):
        return self.fiyat * (1 + self.kdv_orani)

    def __str__(self):
        return f"{self.marka} {self.model} - {self.fiyat} TL"


class ElektrikliArac(Arac):
    def __init__(self, marka, model, fiyat, menzil_km):
        super().__init__(marka, model, fiyat)
        self.menzil_km = menzil_km

    def ozet(self):
        return f"{self.marka} {self.model} | Menzil: {self.menzil_km} km | KDV Dahil: {self.kdv_dahil_fiyat():.2f} TL"


arac1 = Arac("Toyota", "Corolla", 1250000)
ev1 = ElektrikliArac("Togg", "T10X", 1650000, 523)
print(arac1)
print(ev1.ozet())


# Quiz / Soru-Cevap Uygulamasi Mantigi (OOP ile)
class Soru:
    def __init__(self, metin, secenekler, dogru_cevap):
        self.metin = metin
        self.secenekler = secenekler
        self.dogru_cevap = dogru_cevap

    def cevabi_kontrol_et(self, cevap):
        return self.dogru_cevap.lower() == cevap.lower()


sorular = [
    Soru("En iyi programlama dili hangisidir?", ["C#", "Python", "Java", "C++"], "Python"),
    Soru("En populer programlama dili hangisidir?", ["Python", "Java", "C#", "JavaScript"], "Python"),
]

puan = 0
for index, soru in enumerate(sorular, start=1):
    print(f"\nSoru {index}: {soru.metin}")
    for sec in soru.secenekler:
        print("-", sec)
    # Test icin ornek yanit
    yanit = "Python"
    if soru.cevabi_kontrol_et(yanit):
        puan += 1


# 10. Bolum: Moduller ve Hazir Kutuphaneler (math, random, datetime, os)
import math
import random
from datetime import datetime, timedelta

print("Karakok:", math.sqrt(64))
print("Yukari yuvarla:", math.ceil(4.2))
print("Rastgele sayi:", random.randint(1, 100))
print("Rastgele secim:", random.choice(["Python", "C++", "SQL", "TypeScript"]))

simdi = datetime.now()
yarin = simdi + timedelta(days=1)
print("Tarih:", simdi.strftime("%d.%m.%Y %H:%M"))
print("Yarin:", yarin.strftime("%d.%m.%Y"))


# 11. Bolum: Hata ve Istisna Yonetimi (try, except, else, finally, raise)
def sayi_al_ve_bol(bolunen, bolen):
    try:
        sonuc = int(bolunen) / int(bolen)
    except ZeroDivisionError:
        print("Hata: Bir sayi sifira bolunemez.")
        return None
    except ValueError:
        print("Hata: Gecerli bir sayisal deger girilmelidir.")
        return None
    else:
        print("Islem basariyla tamamlandi.")
        return sonuc
    finally:
        print("Bolme kontrol blogu sonlandi.")


print(sayi_al_ve_bol("10", "2"))
print(sayi_al_ve_bol("10", "0"))

parola = "abcd"
try:
    if len(parola) < 6:
        raise ValueError("Parola en az 6 karakter olmali.")
except ValueError as err:
    print("Parola hatasi:", err)


# 12. Bolum: Dosya Yonetimi (open, read, write, append, with bloklari)
dosya_adi = "notlar_test.txt"

# 'w' modu varsa uzerine yazar, yoksa olusturur
with open(dosya_adi, "w", encoding="utf-8") as f:
    f.write("1. Satir: Python dosya islemleri\n")
    f.write("2. Satir: with blogu dosyayi otomatik kapatir\n")

# 'a' modu mevcut icerigin sonuna ekleme yapar
with open(dosya_adi, "a", encoding="utf-8") as f:
    f.write("3. Satir: Yeni satir eklendi\n")

with open(dosya_adi, "r", encoding="utf-8") as f:
    icerik = f.read()
    print("\nDosya Icerigi:\n" + icerik)


# 13-14. Bolum: Ileri Seviye Fonksiyonlar (Ic Ice Fonksiyon, Decorator, Return Func)
def yetki_kontrol(rol):
    def decorator(func):
        def wrapper(*args, **kwargs):
            if rol != "admin":
                print("Erisim reddedildi: Yetkiniz yok.")
                return None
            return func(*args, **kwargs)
        return wrapper
    return decorator


@yetki_kontrol("admin")
def veritabani_yedekle(hedef):
    print(f"Yedekleme baslatildi -> {hedef}")


veritabani_yedekle("backup_2026.sql")


# 15. Bolum: Iterators ve Generators (iter, next, yield)
class SayacIterator:
    def __init__(self, baslangic, bitis):
        self.current = baslangic
        self.bitis = bitis

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.bitis:
            raise StopIteration
        deger = self.current
        self.current += 1
        return deger


for s in SayacIterator(1, 5):
    print("Iterator:", s, end=" ")
print()


# Generator: Buyuk verilerde bellekte tek seferde tum listeyi tutmadan uretim yapar
def fibonacci_uret(limit):
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b


fib_listesi = list(fibonacci_uret(50))
print("Fibonacci:", fib_listesi)