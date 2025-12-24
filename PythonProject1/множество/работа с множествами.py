# set_list = {1,223,2313,2323,11,1}
# fruits = {"apple", "banana", "aple"}
#print(set_list[0]) #ОШИБКА
# s_lst = {1,1,2,2,3,3,4,5, [121,2]} #ОШИБКА
# numbers = set('12345678')
# lst = [1,1,2,2,3,3]
# print(set(lst))

num = {1,2,3}
# num.add(4) #добовляет элемент
# num.remove(1)#удаляет элемент если он там есть
# num.discard(2)#удаляет элемент
# num.pop()#удаляет последний элемент
num.clear()#опусташает все
# i = num.copy()#копирует в новую переменную

# print(7 in i)
# print(len(i))

# s = {8,7,6,9,10}
# print(s.union(num))
# print(s | i) #обьеденяет

#print(s.intersection(num))
# print(s & i)#находит обшие элементы
#
# print(s - i)
# print(i - s)     #находит элементы одного множества, которых нет в другом
#
# # print(s.symmetric_difference(i))
# print(s ^ i)# находит элементы, которые есть в одном, но нет в обоих