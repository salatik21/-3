'''lst = [1, 2, 2, 3, 4, 5, 5]
c = set(lst)
print(c)'''
'''dist = {'id': 1}
set = {1, 2, 3, 4, 5}'''
'''buy_list = {"яблоко", "груша"}
print(buy_list)
buy_list.add("молоко")
print(buy_list)
buy_list.remove("груша")
print(buy_list)'''
'''lst = [1, 2, 2, 3, 4, 5, 5]
list = {1, 2, 2, 3, 4, 5, 5}
print(lst)
print(list)'''
f = ["asan", "martin", "alex", "skipper"]
s = {"asa", "garry", "alex", "skipper"}

result = set(f) & s
print(result)'''
'''w = "кот кот собака пес кот собака слон слон".split()
print(w)
u = set(w)
print(u)'''
d = [1, 2, 3, 2, 5, 6, 6, 8, 1]
n= []
u = set()
for num in d:
    if num not in u:
        n.append(num)
        u.add(num)

    print(n)'''