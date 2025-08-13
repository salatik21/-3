#ООП
'''class Dog:
    # АТТРИБУТЫ КЛАССА (ПОЛЯ КЛАССА)
    name = None
    age = None
    type = None

    # конструктор класса
    def __init__(self, n="Кличка", a=0, t="Неизвестно"):
        self.name=n
        self.age=a
        self.type=t
    # Функция (метод) доступа для обьекта данного класса
    def getdata(self):
        print(f"Кличка: {self.name}\nВозраст: {self.age}\nПорода: {self.type}")
    def incrementage(self):
        self.age = self.age + 1
    class Cat:
        name = None
        age = None

        def __init__(self, n="Имя", a=0):
            self.name=n
            self.age=a
        def printData(self):
            print(f"Имя: {self.name}\nВозраст: {self.age}")

    cat1 = Cat("Снежок", 2)
    cat1.printData()'''




'''dog1 = Dog(a=4)
dog1.name = 'Рекс'
dog1.age = 5
dog1.type = 'Хаски'''
'''dog2 = Dog('', 6, '')
dog2.name = 'Барсик'
dog2.age = 2
dog2.type = 'Корги'
dog3 = Dog('Мухтар', 3, 'Ротвейлер')
dog3.getdata()
dog3.incrementage()
dog3.getdata()'''
'''print(dog1.age)
print(dog1.name)
print(dog1.type)'''

class Animals:
    name = None
    sound = None
    type = None
    def __init__(self, n="Кличка", s="звук", t="Корова"
                                               ""):
        self.name=n
        self.sound=s
        self.type=t

    def g(self):
        print(f"Имя: {self.name}, Издает звук: {self.sound},  значит это: {self.type}")


animal1 = Animals("иеау","муу")
animal1.g()
animal2 = Animals("Шарик", "ысв", "собака")
animal2.g()
animal3 = Animals("Снежок", "три", "кошка")
animal3.g()