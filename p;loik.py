'''for a in x:
    if a == z:
        print(f"{a} есть в списке!")
    elif a != x:
        print(f"{a} нет в списке!")'''

x = input("Введите имена: ").split()
s = set(x)
z = input("Кого ищем? ")
if z in x:
    print(f"{z} есть в списке!")
elif z not in x:
    print(f"{z} нет в списке!")