#1
x = input("Введите числа: ").split()
s = set(x)
print(f"Уникальные числа: {s}")
#2
x = input("Введите имена: ").split()
s = set(x)
z = input("Кого ищем? ")
if z in x:
    print(f"{z} есть в списке!")
elif z not in x:
    print(f"{z} нет в списке!")
#3
f = ["алгебра", "геометря", "физика", "биология"]
s = {"истроия", "физра", "физика", "чио"}

result = set(f) & s
print(result)
#4
x = input("Ожидались: ").split()
z = set(x)
y = input("Пришли: ").split()
d = set(y)
m = z ^ d
print(f"Не пришли {m}")
#5
x = input("введите текст: ").split()
t = set(x)
print(f"Уникальные слова: {t}")