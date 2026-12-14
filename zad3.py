k = int(input("Enter k: "))

if k < 1 or k > 10:
    print("Невалидно число")
else:
    chetni = 0
    suma = 0

    for i in range(1, 11):
        rezultat = k * i

        print(k, "x", i, "=", rezultat)

        suma += rezultat

        if rezultat % 2 == 0:
            chetni += 1

    print("Четни резултати:", chetni)
    print("Сума:", suma)