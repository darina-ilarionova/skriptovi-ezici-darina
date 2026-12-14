suma = 0
broi = 0
otlichni = 0

ocenka = int(input("Vuvedi ocenka: "))

if ocenka == 0:
    print("Няма оценки")
else:
    while ocenka != 0:
        if ocenka < 2 or ocenka > 6:
            print("Невалидна оценка")
        else:
            suma += ocenka
            broi += 1

            if ocenka == 6:
                otlichni += 1

        ocenka = int(input("Vuvedi ocenka: "))

    if broi > 0:
        sredno = suma / broi
        print(f"Среден успех: {sredno:.2f}")
        print(f"Отлични: {otlichni}")
    else:
        print("Няма валидни оценки")