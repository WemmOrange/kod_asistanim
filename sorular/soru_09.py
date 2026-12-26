ortalama = float(input("Ortalama: "))
ceza = input("Disiplin cezası var mı? (E/H): ")
devamsizlik = int(input("Özürsüz devamsızlık: "))
if ceza == "E" or devamsizlik > 10:
    print("Burs verilemez.")
elif ortalama >= 85:
    print("Tam burs")
elif ortalama >= 70:
    print("Yarım burs")
else:
    print("Burs verilemez.")
