class Aespa:
    def __init__(self, name, age, position_in_the_group, phone_number, home):
        self.name = name
        self.age = age
        self.position_in_the_group = position_in_the_group
        self._phone_number = phone_number
        self.__home = home



    def show_display(self):
        print("Участница группы")



class Member1(Aespa):
    def __init__(self, name, age, position_in_the_group, phone_number, home, color):
        super().__init__(name, age, position_in_the_group, phone_number, home)
        self.color = color







    def say_hi(self):
        print(f"Привет! Я {self.name}, а мой любимый цвет это {self.color}\n===========")

    def l(self, target):
        print(f"{self.name} обняла  {target.name}\n-----------------")

    def show_display(self):
        print(f"Возраст:{self.age}\nПозиция в группе:{self.position_in_the_group}\n------------------")

class Member2(Aespa):
    def __init__(self, name, age, position_in_the_group, phone_number, home, animal):
        super().__init__(name, age, position_in_the_group, phone_number, home)
        self.animal = animal

    def say_hi(self):
        print(f"Привет! Я {self.name}, а мое любимое животное это {self.animal}\n===========")

    def l(self, target):
        print(f"{self.name} посмотрела на {target.name}\n-----------------")

    def show_display(self):
        print(f"Возраст:{self.age}\nПозиция в группе:{self.position_in_the_group}\n------------------")

class Member3(Aespa):
    def __init__(self, name, age, position_in_the_group, phone_number, home, simbol):
        super().__init__(name, age, position_in_the_group, phone_number, home)
        self.s = simbol

    def say_hi(self):
        print(f"Привет! Я {self.name}, а мой символ это {self.s}\n===========")

    def l(self, target):
        print(f"{self.name} прикольнулась над  {target.name}\n-----------------")

    def show_display(self):
        print(f"Возраст:{self.age}\nПозиция в группе:{self.position_in_the_group}\n------------------")

class Member4(Aespa):
    def __init__(self, name, age, position_in_the_group, phone_number, home,  food):
        super().__init__(name, age, position_in_the_group, phone_number, home)
        self.f = food

    def say_hi(self):
        print(f"Привет! Я {self.name}, а моя любимиая еда это {self.f}\n===========")

    def l(self, target):
        print(f"{self.name} помогла  {target.name}\n-----------------")

    def show_display(self):
        print(f"Возраст:{self.age}\nПозиция в группе:{self.position_in_the_group}\n------------------")






d = Member1("Karina", 25, "main dancer", 3545, "babvrf", "white")
d.say_hi()
u = Member1("Winter", 24, "lead dancer", 3456, "vtbtv", "rabbit")
d.l(u)
d.show_display()
f = Member2("Winter", 24, "lead dancer", 3456, "vtbtv", "rabbit")
f.say_hi()
g = Member2("Карина", 25, "main dancer", 3545, "babvrf", "white")
f.l(g)
f.show_display()
h = Member3("Giselle", 23, "visual", 1234, "vbtgr5", "moon")
h.say_hi()
z = Member3("NingNing", 22, "maknae", 23456, "gvgrt4", "плов\n-----------------")
h.l(z)
h.show_display()
w = Member4("NingNing", 22, "maknae", 23456, "gvgrt4", "плов\n-----------------")
w.say_hi()
t = Member4("Giselle", 23, "visual", 1234, "vbtgr5", "moon")
w.l(t)
w.show_display()


