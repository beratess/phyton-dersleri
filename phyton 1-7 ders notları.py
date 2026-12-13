# 1-2. Bolum: Degiskenler, Veri Tipleri ve Stringler
ad = "Ali"
soyad = "Yilmaz"
ad_soyad = ad + " " + soyad
yas = 2026 - 1998

pi = 3.14
r = float(input("Yaricap: "))
alan = pi * (r ** 2)
cevre = 2 * pi * r
print("Alan:", alan, "Cevre:", cevre)

kurs_adi = "Python Kursu: Bastan Sona Python Programlama Rehberiniz (40 saat)"
print(len(kurs_adi))
print(kurs_adi[0:12])
print(kurs_adi[::-1])
print(f"Egitim: {kurs_adi}")

metin = "  Hello There. My name is Sadik Turan  "
metin = metin.strip().lower()
kelimeler = metin.split()
metin = metin.replace("sadik", "cinar")


# 3. Bolum: List, Tuple, Dictionary, Set
arabalar = ["Bmw", "Mercedes", "Opel", "Mazda"]
arabalar[-1] = "Toyota"
arabalar.append("Audi")
arabalar.insert(2, "Renault")
arabalar.pop()
arabalar.sort()

demet = (1, "iki", 3)

ogrenciler = {
    "120": {"ad": "Ali", "soyad": "Yilmaz", "telefon": "532 000 00 01"},
    "125": {"ad": "Can", "soyad": "Korkmaz", "telefon": "532 000 00 02"}
}
print(ogrenciler["120"]["ad"])

meyveler = {"elma", "portakal", "muz"}
meyveler.add("cilek")
meyveler.update(["mango", "uzum", "elma"])


# 4. Bolum: Operatorler
x, y, z = 2, 5, 10
sayilar_tuple = 1, 5, 7, 10, 6

a, *b, c = sayilar_tuple

sayi = int(input("Sayi giriniz: "))
cift_pozitif = (sayi > 0) and (sayi % 2 == 0)

liste1 = [1, 2, 3]
liste2 = [1, 2, 3]
print(liste1 == liste2)
print(liste1 is liste2)
print(2 in liste1)


# 5. Bolum: Kosullu Ifadeler
isim = input("Isminiz: ")
yas = int(input("Yasiniz: "))
egitim = input("Egitim durumu (lise/universite): ").lower()

if yas >= 18:
    if egitim in ("lise", "universite"):
        print(f"{isim}, ehliyet alabilirsin.")
    else:
        print(f"{isim}, egitim durumun yetersiz.")
else:
    print(f"{isim}, yasin tutmuyor.")


# 6. Bolum: Donguler
sayilar = [1, 3, 5, 7, 9, 12, 19, 21]
for s in sayilar:
    if s % 2 == 1:
        print(s ** 2)

i = 0
tek_toplam = 0
while i < 100:
    i += 1
    if i % 2 == 0:
        continue
    tek_toplam += i
print("Tek sayilarin toplami:", tek_toplam)

girilen = int(input("Sayi: "))
asal_mi = girilen > 1

for bolen in range(2, girilen):
    if girilen % bolen == 0:
        asal_mi = False
        break

if asal_mi:
    print("Sayi asaldir.")
else:
    print("Sayi asal degildir.")

kareler = [n ** 2 for n in range(10) if n % 2 == 0]


# 7. Bolum: Fonksiyonlar
def asal_sayilari_bul(sayi1, sayi2):
    for s in range(sayi1, sayi2 + 1):
        if s > 1:
            for i in range(2, s):
                if s % i == 0:
                    break
            else:
                print(s)

asal_sayilari_bul(10, 30)

def tam_bolenleri_bul(n):
    bolenler = []
    for i in range(2, n):
        if n % i == 0:
            bolenler.append(i)
    return bolenler

print(tam_bolenleri_bul(20))

def bilgi_goster(*args, **kwargs):
    print("Args:", args)
    print("Kwargs:", kwargs)

bilgi_goster(10, 20, 30, ad="Cinar", sehir="Kocaeli")

liste = [1, 3, 5, 9, 10, 4]
kare_listesi = list(map(lambda num: num ** 2, liste))
cift_listesi = list(filter(lambda num: num % 2 == 0, liste))

x_global = 50
def deger_degistir():
    global x_global
    x_global = 100
    print("Fonksiyon ici:", x_global)

deger_degistir()
print("Global:", x_global)