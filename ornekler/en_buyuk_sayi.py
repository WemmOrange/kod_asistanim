a = int(input("A: "))
b = int(input("B: "))
c = int(input("C: "))
if a >= b and a >= c:
    print("En büyük:", a)
elif b >= c:
    print("En büyük:", b)
else:
    print("En büyük:", c)
