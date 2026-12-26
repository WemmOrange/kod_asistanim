gun = int(input("Kitap kaç gündür sizde? "))
if gun <= 15:
    print("Teşekkürler, zamanında iade ettiniz.")
elif gun <= 30:
    bekleme = (gun - 15) * 2
    print(bekleme, "gün boyunca yeni kitap alamazsınız.")
else:
    print("Kütüphane sorumlusu ile görüşünüz.")
