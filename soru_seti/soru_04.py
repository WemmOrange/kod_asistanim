ortalama = float(input("Ortalama: "))
devamsizlik = int(input("Özürsüz devamsızlık: "))
if devamsizlik > 5:
    print("Belge verilmez")
elif ortalama >= 85:
    print("Takdir Belgesi")
elif ortalama >= 70:
    print("Teşekkür Belgesi")
else:
    print("Belge verilmez")
