# a = input('введите значение: ')
# b = set(a)
# print(len(b))

# g1 = ['Akdil', 'Aslan', 'Nurislam']
# g2 = ['Sumaya', 'Nurislam']
# G1 = set(g1)
# G2 = set(g2)
# print(f'{G1 & G2} \n{G1 - G2} \n{G1 | G2}')





# 1 - студенты которые учат все 3 предмета
# 2 - студенты которые учат ровно 2 предмета
# 3 - студенты которые учат ровно 1 предмет
# 4 - студенты которые не учат информатику, но есть хотябы в одно из других предметах
# 5 - общее количество студентов (без повторений)

math = ["Айбек", "Алина", "Руслан", "Жанара", "Элмира"]
physics = ["Нуржан", "Руслан", "Алина", "Данияр"]
informatic = ["Айбек", "Бектур", "Элмира", "Жанара"]

Math = set(math)
Physics = set(physics)
Informatic = set(informatic)
#№1
print(Math & Physics & Informatic)
#№2
print(Math | Physics & Informatic)
#№3
print(Math ^ Physics ^ Informatic)
#№4
print(Informatic - Math - Physics)
#№5
v = Math | Physics | Informatic
print(v ^ Informatic)