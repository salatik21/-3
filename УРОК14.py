'''num = range(1, 999)
for i in num:
    if i % 2 ==0:
        print("четное")


num = [x for x in range(999) if x % 2 == 0].append()
print(num)'''

'''num = [i**2 for i in range (1,11) if i % 2 == 0]
print(num)'''

'''words = ['python', '1234']
long = [w for w in words if len(w) > 5]
print(long)'''

'''text = "hello"
letters = {ch for ch in text}
print(letters)'''


with open('z.txt') as f:
    possitives = [int(line) for line in f if int(line) > 0]
print(possitives)
