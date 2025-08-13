# def

#def say_hello():
    #print("Говори привет!")


#say_hello()


#def hello(name):
    #print(f"Привет {name}")


#hello("Алия")
#hello("ребята")
#hello("Рабига")

#def calc(x, y):
    #print(x * y)

#calc(x:5, y:6)

def calc(x, y):
    result = x + y
    return result

#calc = calc(x:4, y:3)
#print(ca
# c)



task = []
def add_task(x):
    task.append(x)
    print(f"Задача добавлена в список '{x}'")

def del_task(y):
    del(y)
    print(f"Задача '{y}' удалена из вашего списка")

def update_task(a):
    print(task)


add_task("Пойти гулять")
print(task)