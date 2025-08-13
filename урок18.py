'''class Figures:
    def __init__(self, name, radius):
        self.name = name
        self.radius = radius
    def show_display(self):
        print(f"Это фигура {self.name}")

class Rectangle(Figures):
    pass


class Cubes(Figures):
    pass


class Circle(Figures):
    pass

c = Cubes("cub", 90)
c.show_display()'''




'''class Animal:
    def __init__(self, name, age, eye_color):
        self.name = name
        self.age = age
        self.eye_color = eye_color

    def show_display(self):
        print("Это животное")

class Dog(Animal):
    def __init__(self, name, age, eye_color, price):
        super().__init__(name, age, eye_color)
        self.price = price

    def show_display(self):
        print(f"Имя:{self.name}\nВозраст:{self.age}\nЦвет глаз:{self.eye_color}\nЦена:{self.price}")

class Cat(Animal):
    pass

d = Dog("Rex", 4, "зеленый", 40000)
d.show_display()'''




'''class Fruits:


    def __init__(self, title, taste, color):
        self.title = title
        self.taste = taste
        self.color = color

    def eaten(self):
        print("Пока не тронутое")

    def ripe(self):
        print("Пока растет")

class Apple(Fruits):
    def __init__(self, title, taste, color, country):
        super().__init__(title, taste, color)
        self.country = country

    def info(self):
        print(f"Страна производства: {self.country}")


apple = Apple("яблоко", "сладкое", "красное", "Узбекистан")
apple.info()
apple.eaten()
apple.ripe()'''



class InstAccount:



    def __init__(self, name, password):
        self.name = name
        self.__password = password


    def info(self):
        print(self.name, self.__password)

    '''def get_password(self):
        return self.__password'''

account = InstAccount("Alex", 12)
print(account.info())


'''class Food:
    def __init__(self,name, price):
        self.name = name
        self.price = price



    def __str__(self):
        return f"{self.name}, {self.price}"'''

'''obj = Food()'''