'''try:
    num = int(input("Введите число: "))
    print(num)
except ValueError:
    print("Вводите только числа")'''

'''try:
    n1 = int(input("Введите первое число: "))
    n2 = int(input("Введите второе число: "))
    print(n1 / n2)
except ZeroDivisionError:
    print("На ноль делить нельзя")'''

'''try:
    n1 = int(input("Введите первое число: "))
    n2 = int(input("Введите второе число: "))
    print(n1 / n2)
except ZeroDivisionError:
    print("На ноль делить нельзя")
except ValueError:
    print("Вводите только числа")'''

'''try:
    n1 = int(input("Введите первое число: "))
    n2 = int(input("Введите второе число: "))
    print(n1 / n2)
except ZeroDivisionError:
    print("На ноль делить нельзя")
except ValueError:
    print("Вводите только числа")
else:
    print("Деление прошло успешно")
finally:
    print("Будь внимательней в следующий раз")'''

'''try:
    f = open("doc.txt", "r")
    file = f.read()
except FileNotFoundError:
    print("Такой файл не найден")
finally:
    f.close()
    print("Файл закрыт")'''

'''age = int(input("Введите ваш возраст "))
if age < 0:
    raise ValueError("Возраст не может быть отрицательным")
print(f"Вам {age} лет?")'''
