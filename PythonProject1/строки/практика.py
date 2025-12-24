# lst = ['aple', 'banana', 'python', 'Akdil', 'Java', 'Aslan', 'psefsefsefn']
# a = input("Введите первую букву вашего слова: ")
# b = input("Введите последнюю букву вашего слова: ")
# for i in lst:
#     if i[0] == a and i[-1] == b:
#        print("Ваше слово", i)
from itertools import count
from os.path import split
from turtledemo.paint import switchupdown

p = "п р и в е т"
splt = p.split()
result = "".join(splt)
print(result)

# 'Python Is Cool'
# 'l*o*o*c*s*i*n*o*h*t*y*p'

# 'PyThOn Is CoOl'
# 'pYtHoN iS cOoL'

#Д/З
# a = 'Python Is Cool'
# b = a.replace(" ", "")
# c = "*".join(b[::-1]).lower()
# print(c)

#Тоже Д/З
# a = 'PyThOn Is CoOl'

# if a.islower():
#     print(a.upper())
# elif a.isupper():
#     print(a.lower())
# else:
#     print(a)
#
# #1
# n = "python is very good programming language"
# a = len(n.split())
# print(a)

# #2
# p = 'python is very good'
# print(p[::-1])

# 3
# h = 'python is very good'
# g = 'aeiouAEIOU'
#
# l = 0
# t = 0
#
# for i in h:
#     if i in g:
#         l += 1
#     else:
#         t += 1
# print("Гласных: ", l)
# print("Согласных: ", t)

#4
# a = 'заказ'
# j = (a[::-1])
# if j == a:
#     print(True)
# else:
#     print(False)

#5
# q = "programming"
# new_word = ''
#
# for i in q:
#     if i not in new_word:
#         new_word += i
#
# print(new_word)

# numbers = [10,32,54,11,23,22,77,10,11,11,'hello','hello']
# print(numbers.count(11))

# age == 61
# age_check = True if age >= 18 and < 60 else False


# kk = "aaabbcdd"
# a = ""
#
# for i in kk:
#     if kk.count(i) == 1:
#         a += i
#
# result = a if a else 'в списке нет уникальных значений'
# print(result)

#Д/З
#№1
# first = 'listen'
# second = 'silent'
# a = 0
# b = len(first)
#
# for i in first:
#     if first.count(i) == 1:
#         a += 1
#
# print(True if a == b else False)

#№2
# first = "listen"
# second = "silent"
# print(sorted(first) == sorted(second))


# login = 'python' #логин
# password = '21007' #пароль
# d = 0
# while True:
#     Login = input("введите логин: ")
#     Password = input("введите пароль: ")
#     d += 1
#     if d == 3:
#         print("Слишком много попыток! Повторите позже")
#         break
#
#
#     if login == Login and password == Password:
#         print("успешный вход")
#         break
#
#     elif password.isdigit():
#         print("пароль состоит из чисел или логин не верный")
#         continue
#
#     else:
#         print("ошибка")