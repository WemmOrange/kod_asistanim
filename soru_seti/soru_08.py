abone = input("Abone türü (M/T): ")
tuketim = float(input("Tüketim (kWh): "))
if (abone != "M" and abone != "T") or tuketim < 0:
    print("Hatalı giriş")
else:
    if abone == "M":
        if tuketim <= 240:
            tutar = tuketim * 2
        else:
            tutar = 240 * 2 + (tuketim - 240) * 3
    else:
        tutar = tuketim * 4
    print("Fatura:", tutar, "TL")
    if tutar > 1000:
        print("Tasarruf önerilerimizi inceleyiniz.")
