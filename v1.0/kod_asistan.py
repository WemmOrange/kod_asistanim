print("Kod-Asistan v1.0")
print("1 - Selamla")
print("2 - Yaş hesapla")
print("3 - Sıcaklığı kontrol et")
secim = input("Seçiminiz: ")

if secim == "1":
    isim = input("Adınız: ")
    print("Hoş geldiniz", isim)
elif secim == "2":
    dogum_yili = int(input("Doğum yılınız: "))
    yas = 2026 - dogum_yili
    print("Yaşınız:", yas)
elif secim == "3":
    sicaklik = float(input("Sıcaklık: "))
    if sicaklik < 20:
        print("Isıtıcıyı çalıştır.")
    else:
        print("Isıtıcı beklemede.")
else:
    print("Geçersiz seçim.")
