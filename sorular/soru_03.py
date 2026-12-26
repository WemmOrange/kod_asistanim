yas = int(input("Yaşınız: "))
ogrenci = input("Öğrenci kartınız var mı? (E/H): ")
if yas < 6 or yas >= 65:
    ucret = 0
elif ogrenci == "E":
    ucret = 9
else:
    ucret = 20
print("Biniş ücreti:", ucret, "TL")
