ay = int(input("Ay numarası: "))
yil = int(input("Yıl: "))
if ay < 1 or ay > 12:
    print("Geçersiz ay")
elif ay == 2:
    if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
        print("29 gün")
    else:
        print("28 gün")
elif ay == 4 or ay == 6 or ay == 9 or ay == 11:
    print("30 gün")
else:
    print("31 gün")
