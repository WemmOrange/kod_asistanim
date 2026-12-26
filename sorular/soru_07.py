s = int(input("Sıcaklık: "))
if s >= 30:
    print("Bol su için.")
elif s >= 20:
    print("Tişört yeterli.")
elif s >= 10:
    print("Ceket alın.")
else:
    print("Mont giyin.")
