#####    args    #####
# def len_str(*args):
#     for i in args:
#         print(i, len(i))
#
#     max_len = max(args, key=len)
#     print(f'самая длинная строка {len(max_len)}')
#
# len_str('арбуз', 'вишня', 'яблоко')

# задание 1
# def sum_numbers(*args):
#     numbers = [1, 2, 3, 4, 5, 6, 7 ,8 ,9, 0]
#     num = 0
#     for i in args:
#         if i in numbers:
#             num += i
#
#     print(num)
#
#
# sum_numbers(1, 4, 6, 7, 'm', 3, 58, 'k', 9)

# задание 2
# def len_words(*args):
#     t = []
#     for i in args:
#         if isinstance(i, str):
#             t.append(len(i))
#     print(sum(t) // len(t))
#
# len_words('vdsvs', 'dsfjsd', 'djbsdkv', 'kdbvsb', 'djbskbv')

# задание 3
# def analiz_int(*args):
#     a = max(args)
#     b = min(args)
#     t = a - b
#     print(a)
#     print(b)
#     print('разница', t)
#
# analiz_int(2, 4, 7, 9, 3, 4, 1)

# задание 4
# def join(*args):
#
#    return "".join(args)
#
#
# a = join('ndkj', 'dlnkgd', 'hgkdfh')
# print(a)
#
# def analiz_text(*args):
#     len_str = 0
#     total_words = 0
#     max_words = 0
#     longest_str = ''
#
#     for i in args:
#         if isinstance(i, str):
#             len_str += len(i)
#             words = i.split()
#             total_words += len(words)
#             if len(words) > max_words:
#                 max_words = len(words)
#                 longest_str = i
#
#     print(f'количество символов: {len_str}')
#     print(f'количество слов: {total_words}')
#     print(f'самая длинная строка: {longest_str}')
#
# analiz_text('Fj fvbid', "dfjwngjrjengnrrrrrrrrrrrrrrr")
#
#































####    kwargs   ####
# def ai(*args,**kwargs):
#     for i in range(1):
#         print("ваше имя",kwargs["name"])
#         print("ваше  фамилие",kwargs["surname"])
#         print("ваш возрост",kwargs["age"])
#         print("ваш номер кв", args[0])
#         print("ваш город проживание", args[1])
#
#
# ai(46,"Бишкек",name="Arsen", surname="Kubandykov" , age=18)


# def ai(*args,**kwargs):
#     while True:
#         print("ваше имя",kwargs["name"])
#         print("ваше  фамилие",kwargs["surname"])
#         print("ваш возрост",kwargs["age"])
#         print("ваш номер кв", args[0])
#         print("ваш город проживание", args[1])
#         break
#
# ai(46,"Бишкек",name="Arsen", surname="Kubandykov" , age=18)


# def ai(*args,**kwargs):
#     a = list(args)
#     b = list(kwargs)
#     print(a, b)
#     for i in kwargs:
#         if kwargs['age'] < 18:
#             print("Доступ запрещён")
#         else:
#             print("Добро пожаловать!")
#         break
#
# ai(46,"Бишкек",name="Arsen", surname="Kubandykov" , age=17)


# def greet(*args, **kwargs):
#     for i in args:
#         if isinstance(i, str):
#             print(f'{kwargs['greeting']}, {i}')
#
# greet('Tom', 'Nurislam', 'Islam', greeting='Hello')


# def grades(*args, **kwargs):
#     a = sum(args) // len(args)
#     print(f'Информация о студенте: \nName: {kwargs['name']} \nGroup: {kwargs['group']} \nсредний балл: {a}')
# grades(4, 4, 5, 4, 5, 5, 4, name='Aslan', group='Python')


# def by(*args, **kwargs):
#     sum_prices = len(args) * 250
#     products = len(args)
#     print(f'количество товаров: {products} \nитоговая сумма: {sum_prices}')
#
#
# by('milk', 'bread', 'apples', name='Aslan', city='Bishkek')


# def delivery(*args, **kwargs):
#     foods = len(args)
#     print(f'ЧЕК \nАдресс доставки: {kwargs['adress']} \nИмя покупателя: {kwargs['name']} \nитоговое количество блюд: {foods}')
#
# delivery('суши', 'пицца', 'шаурма', adress='Фрунзе 32', name='Aslan')


# def calculator(*args, **kwargs):
#     for i in kwargs['operation']:
#         if i == '+':
#             return sum(args)
#         elif i == '-':
#             return args[0] - args[1]
#         elif i == '*':
#             return args[0] * args[1]
#         elif i == '/':
#             return args[0] / args[1]
#
#
# a = calculator(10, 10, operation='+')
# print(a)


# def average_filter(*args, **kwargs):
#     a = []
#     for i in args:
#         if i > kwargs['greater_than']:
#             a.append(i)
#     print(sum(a) / len(a))
#
#
# average_filter(2,3,5,6,8,7,12,22,34, greater_than=5)


