#1
x = input("Введите имена: ").split()
z = set(x)
print(f"Уникальные имена: {z}")
#2
x = "python", "1234"
z = set(x)
print(f"Запрещенные пароли:{z}")
y  = input("Ваш пароль: ")
if y in z:
    print("Ваш пароль запрещен")
else:
    print("Разрешен")
#3
x = input("Введите предметы: ").split()
z = set(x)
print(z)
