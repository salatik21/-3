#1
try:
    x = int(input("Введите первое число: "))
    y = int(input("Введите второе число: "))
    print(x / y)
except ZeroDivisionError:
    print("На ноль делить нельзя!")
except ValueError:
    print("Вводите только числа")
#2
try:
    x = input("Введите имя файла: ")
    with open(x, 'r') as file:
        lines = file.readlines()
        print(lines)
except FileNotFoundError:
    print("Файл не найден")
else:
    print(file)
#3
while True:
    try:
        x = int(input("Введите первое число: "))
        y = int(input("Введите первое число: "))
        c = int(input("Введите операцию: "))
        if c == "+":
            print(x + y)
        elif c == "-":
            print(x - y)
        elif c == "*":
            print(x * y)
        elif c == "/":
            print(x / y)
            if y == 0:
                print("На ноль делить нельзя")
            elif x == 0:
                print("На ноль делить нельзя")
        else:
            print("Неизвестная ошибка")
    except ValueError:


        print("Вводите только числа")
#4
try:
    lines = ['Джей\n', 'джейк\n']
    with open ("p.txt",  "w", encoding="utf-8") as f:
        f.writelines(lines)
finally:
    print("Работа завершена")
#5
age = int(input("Введите ваш возраст: "))
if age < 0:
    raise ValueError("Ошибка: Возраст не может быть отрицательным")


