sicaklik = int(input("Nozül sıcaklığı (°C): "))
if sicaklik < 190:
    print("Isıtılıyor, bekleyiniz.")
elif sicaklik <= 220:
    print("Baskı başlatıldı.")
else:
    print("Aşırı ısınma! Yazıcı durduruldu.")
print("Kontrol tamamlandı.")
