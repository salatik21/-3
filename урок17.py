


class Car:
    def __init__(self, name, fuel):
        self.name = name
        self.fuel = fuel

    def drive(self):
        print(f"Машина: {self.name} проездила 1 км")
        print(f"Потеряла 10 л масла {self.fuel - 10}")

    def fuel_consuption(self):
        self.fuel += amount
        print(f"Машина {self.name} проездила 1 км и потратила {self.fuel}, после подзарядилась на {amount}")

    def turn_right(self):
        print("Машина повернула направо")
    def turn_left(self):
        print("Машина повернула налево")


car = Car("Tesla", 100)
print(car.name)
print(car.fuel)
print(car.drive())
print(car.turn_left())
print(car.fuel_consuption())



'''class Robot:
    def __init__(self, name, battery):
        self.name = name
        self.battery = battery

    def step(self):
        print(f"Робот по имени {self.name} сделал 10 шагов")

robot = Robot("Поко", 100)
print(robot.name)
print(robot.battery)
print(robot.step())

robot = Robot("Chappi", 100)
print(robot.name)

robot = "Chappy"
battery = 100
print(f"Имя робота: {robot} батарея: {battery}%")'''
