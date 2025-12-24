#№1
# lst = [23, 'hello', 90, True, 1.4, 12]
# for i in lst:
#     if i == str and bool:
#         lst.remove(i)
#
# a = sum(lst)
# print(a, lst)



#№2
# lst = [23, 'hello', 90, True, 1.4, 12]
# for i in lst:
#     if isinstance(i, (str)):
#         lst.remove(i)

# a = sum(lst)
# print(a, lst)



#№3
# lst = [23, 'hello', 90, True, 1.4, 12]
# for i in lst:
#     if isinstance(i, (str, bool)):
#         lst.remove(i)
# a = sum(lst)
# print(a, lst)


# list00 = [45, 56, 85, 23, 16, 80, 67, 46, 37, 54, 82, 94, 58, 64, 11, 23, 19, 75, 36, 47]
# list1 = []
# list2 = []
# a = len(list00)
# for i in list00:
#     if i <= 50:
#         list1.append(i)
#     else:
#         list2.append(i)
# print(list1)
# print(list2)
# print(a)



# list1 = [21, 25, 85, 95, 75, 64, 28, 91, 54, 76, 35, 28, 54, 16, 70, 8, 5, 65, 73]
# list2 = [41, 6, 81, 70, 16, 33, 77, 48, 64, 2, 64, 78, 86, 64, 14, 8, 4, 72, 37, 60, 41, 44]
# list3 = [22, 41, 41, 97, 12, 25, 76, 84, 46, 34, 85, 49, 72, 69, 5, 87, 64, 39, 41, 11]
# print(sum(list1) // len(list1))
# print(sum(list2) // len(list2))
# print(sum(list3) // len(list3))
#
# products = [
#     ("яблоки", 3, 20),
#     ("бананы", 2, 25),
#     ("груши", 5, 30),
#     ("апельсины", 2, 30),
#     ("яблоки", 1, 20),
#     ("бананы", 3, 25),
# ]
# result = []
# for i in products:
#     name = i[0]
#     gty = i[1]
#     price = i[2]
#
#     f = False
#
# for r in result:
#     if r[0] == name and r[2] == price:
#         r[1] +=




# nums = [1,2,3,4,5]
# gg = []
#
# for i in nums:
#     i *= 2
#     gg.append(i)
# print(gg)


# найти самый частовстречающийся элемент
numbers = [1, 3, 6, 0, 1, 7, 5,5,5,5,  3, 7, 1, 9, 5]
a = {}
for i in numbers:
    if i in a:
        a[i] += 1
    else:
        a[i] = 1

b = max(a, key=a.get)
print(b)


# разделить слова которые встречаются 1 раз и несколько раз в разные списки
words = ["кот", "собака", "кошка", "попугай", "собака"]
v = {}
for i in words:
    if i in v:
        v[i] += 1
    else:
        v[i] = 1

abc = []
cba = []
for d,c in v.items():
    if c == 1:
        abc.append(d)
    else:
        cba.append(d)

print(abc)
print(cba)
# фильтр по количеству слов
# words = ["яблоко", "банан", "слива", "апельсин", "киви"]
# a = {}
# for i in words:

