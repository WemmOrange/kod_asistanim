plaka_kayitli = input("Plaka kayıtlı mı? (E/H): ")
saat = int(input("Saat (0-23): "))
bos_yer = int(input("Boş yer sayısı: "))
if plaka_kayitli != "E" and not (saat >= 17 and saat < 19 and bos_yer > 0):
    print("Giriş izniniz yok.")
elif saat < 7 or saat >= 19:
    print("Otopark kapalı.")
elif bos_yer <= 0:
    print("Otopark dolu.")
else:
    print("Bariyer açıldı.")
