nem = float(input("Toprak nemi (%): "))
sicaklik = float(input("Hava sıcaklığı (°C): "))
yagmur = input("Yağmur bekleniyor mu? (E/H): ")
saat = int(input("Saat (0-23): "))
if nem >= 30:
    print("Sulama gerekmiyor.")
elif nem < 10:
    if sicaklik >= 30:
        print("Sulama başladı: 20 dakika")
    else:
        print("Sulama başladı: 10 dakika")
elif yagmur == "E":
    print("Yağmur bekleniyor, sulama iptal.")
elif saat >= 11 and saat < 16:
    print("Sulama ertelendi.")
else:
    if sicaklik >= 30:
        print("Sulama başladı: 20 dakika")
    else:
        print("Sulama başladı: 10 dakika")
