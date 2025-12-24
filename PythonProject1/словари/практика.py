# people = {"Agahan": 21,
#           "Tologon": 15,
#           "Nurik": 23,
#           "Beks": 45,
#           "Mahbuba": 16,
#           "Islam": 29,
#           "Choro": 29,
#           "Syimyk": 21
# }
# a = list(people.values())
# d = list(people.values())
# s = []
# for i in a:
#     if i >= 20:
#         s += [i]
#
#
# f = []
# for i in d:
#     if i <= 30:
#         d += [i]
# print(sum(s) / len(s))
#№1
# k = input('Введите день недели: ')
# weeks = {'Monday':'Понедельник',
#          'Tuesday':'Вторник',
#          'Wednesday':'Среда',
#          'Thursday': 'Четверг',
#          'Friday': 'Пятница',
#          'Saturday': 'Суббота',
#          'Sunday': 'Воскресенье'
#          }
# u = weeks.get(k, 'Нет такого дня')
# print(u)
#№2
# s = input('Введите название продукта: ')
# store = {'apple': 50, 'banana': 20, 'cherry': 15}
# print(store.get(s, 'Такого продукта нет'))
#3
# numbers = {'a': 10, 'b': 20, 'c': 30}
# s = numbers.values()
# print(sum(s))
#№4
# data = {'a': 1, 'b': 2, 'c': 1, 'd': 3}
# s = {}
# for i, j in data.items():
#     if  j in s:
#         s[j].append(i)
#     else:
#         s[j] = [i]
# print(s)


# food_menu = {'Stake': 250, 'Lagman': 150, 'Kebab': 180, 'Pizza': 400, 'Pizza-big': 600,'Hot dog': 150, 'Burger': 180, 'Tea': 30, 'Pepsi': 120}
# print(f"MENU: {food_menu}")
# while True:
#     s = (input('Введите название продукта в меню: '))
#     if s in food_menu:
#         print(food_menu.get(s))
#         if food_menu.get(s) > 300:
#             print('Вам скидка 10%')
#             break
#     if "выход" in s:
#         print("До свидания")
#         break
#     if s not in food_menu:
#         print('Такого блюда нет в меню')

 