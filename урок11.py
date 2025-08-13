'''file = open('notes.txt', 'r')
content = file.read()
print(content)
file.close()'''

'''with open('notes.txt', 'r') as file:
    for line in file:
        print(line.strip())'''

'''with open('notes.txt', 'r') as file:
    lines = file.readlines()
    print(lines[:5])'''

'''file = open('pt-02.txt', 'w')
file.write('Hello hjkbl')
file = open('pt-02.txt', 'r')
content = file.read()
print(content)
file.close()'''

with open('pt-02.txt', 'a', encoding="utf-8") as file:
    file.write('\nДобавил новый текст')
l = ["Здесь моя биогрфия!\n Меня зовут ьлвкпмл\n Я изучаю пайтон"]
with open('notes.txt', 'a') as file:
    file.writelines(l)







