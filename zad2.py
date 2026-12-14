N = int(input("Enter N: "))

if N < 1:
    print("Невалидно число")
else:
    suma = 0
    chetni = 0
    proizvedenie = 1

    for i in range(1, N + 1):
        suma += i
        proizvedenie *= i

        if i % 2 == 0:
            chetni += i

    print("Сума:", suma)
    print("Сума на четните:", chetni)
    print("Произведение:", proizvedenie)