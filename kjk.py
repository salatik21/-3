#w = "Python"                                                    1
#for w in range(5):
    #print("Python")

#n = int(input("Введите число: "))                               2
#for i  in range(n + 1):
    #print(i)

#n = [12, 1, 9, 13]
#for i in n:
    #if i > 10:
        #print(i)

#r = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#for n in range(r):
    #if n == 7:
        #print(n * r)

#word = input("Введите слово: ")
#for w in word:
    #print(w)

words = input("Введите "
              ""
              "строку: ")
n = 0
for word in words:
    if word == "а,у,o,ы,э,я,ю,ё,и,е":
        n += word
        print(f"всего гласных:{n}")