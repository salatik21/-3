from ctypes import HRESULT


def name():
    print("Маша")
name()

x = int(input("Введите первое число: "))
y = int(input("Введите второе число: "))
def sum(x, y):
    result = x + y
    return result
print(sum(x, y))


x = int(input("Введите число: "))
def k(x):
    result = x ** 2
    return result
print(f"Квадрат числа: {k(x)}")

def name(x):
    x = input("имя: ", "Возраст: ")
    result = x

    return result
print(name(x))