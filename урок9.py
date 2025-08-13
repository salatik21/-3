
#def bio(*args):
    #print(f"Ваши данные: {args}" )

#bio("Flix", 15, "juuhy")
#ЗАДАЧА1
#def x(*a):
        #print(f"Список покупок: - {a}")

#x("хлеб","молоко","сыр")
#ЗАДАЧА2
#def x(**kwargs):
    #print("Настройки: ")
    #for key, value in kwargs.items():
        #print(f"{key}: {value}")


#x(тема="темная",
  #уведомления="включены",
  #язык="русский")


#ЗАДАЧА3
def x(*args):
    y = input("Введите числа: ").split()
    args = map(int, y)
    for arg in args:
        result = arg + arg
        return result
        print(sum(arg, arg))

x(*args
  )