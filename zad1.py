n = int(input("Enter n: "))

if n <= 0:
    print("Невалиден брой")
else:
    positive = 0
    negative = 0
    zero = 0

    for i in range(n):
        x = int(input("Enter x:"))

        if x > 0:
            positive += 1
        elif x < 0:
            negative += 1
        else:
            zero += 1

    print("Положителни:", positive)
    print("Отрицателни:", negative)
    print("Нули:", zero)