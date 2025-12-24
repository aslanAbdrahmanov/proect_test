# вам нужно написать функцию, которая принимает age,
# и вы внутри должны проверить integer ли это, если нет то поймать ошибку,
# если try работает без ошибок ты вы должны проверить age на совершеннолетие
# если 18+ доступ разрешен если нет то доступ запрещен,
# и вы поднять ошибку если age отрицательное
# def age_check(age):
#     try:
#         int(age)
#     except ValueError:
#         print('Введите цифрами свой возраст')
#     else:
#         if age < 18:
#             print('Доступ запрещен')
#         elif age < 0:
#             print('Доступ разрешен')
#         else:
#             print('Доступ разрешен')
#
# age_check(18)

# def analiz_peoples(users: list):
#     result = []
#     for i in users:
#         if i['age'] >= 18 and i['email'] is not  None and i['active'] is True and i['name'] is not ['Bob', 'Eve']:
#             result.append(i['name'])
#         return result
#
#
#
# print(analiz_peoples(users = [
#     {"name": "Alice", "age": 25, "email": "alice@example.com", "active": True},
#     {"name": "Bob", "age": 17, "email": "bob@example.com", "active": True},
#     {"name": "Charlie", "age": 19, "email": None, "active": True},
#     {"name": "Dana", "age": 20, "email": "dana@example.com", "active": False},
#     {"name": "Eve", "age": -1, "email": "eve@example.com", "active": True},
#     {"name": "Sumaya", "age": 14, "email": "sumaya@gmail.com", "active": True}
# ]))


# def calculate_average(numbers):
#     try:
#         total = sum(numbers)
#         average = total / len(numbers)
#         print(average)
#     except (ValueError,TypeError):
#         print('error')
# print(calculate_average((hello')))
#
#
# def get_element_from_list():
#     try:
#         my_list = [1, 2, 3, 4, 5]
#         return my_list[10]
#     except IndexError:
#         print('error')
# get_element_from_list()
#
#
#
# def convert_to_number():
#     try:
#         text = "hello"
#         return int(text)
#     except (ValueError,TypeError):
#         print('error')
#
# convert_to_number()
#
#
#
# def process_data(data):
#     try:
#         result = data * 2
#         return result
#     except(ValueError,TypeError):
#         print('error')
# print(process_data(2))
#
# def divide_numbers(a, b):
#     try:
#         return a / b
#     except(ZeroDivisionError,ValueError):
#         print('error')
#
# print(divide_numbers(2,6))


# def super_tricky_data_processor(data_list, operation_type="complex", multiplier=2, divider=2, config={}):
#     config['processed'] = True
#
#     if type(data_list) is list:
#         print("Начинаем обработку списка...")
#     else:
#         return "Ошибка: ожидается список!"
#
#     results = []
#
#     for i in range(len(data_list) + 1):
#         try:
#             item = data_list[i]
#
#             if operation_type == "complex":
#                 processed_item = item * multiplier / divider
#             elif operation_type == "simple":
#                 processed_item = item * multiplier
#             else:
#                 raise ValueError("Неизвестный тип операции")
#
#             results.append(processed_item + " дополнительный текст")
#
#         except Exception as e:
#             print(f"Произошла ошибка: {e}")
#             continue
#
#     data_list.clear()
#     data_list.extend([x * 10 for x in results])
#
#     if len(results) > 5:
#         return results
#     else:
#         return "Слишком мало результатов для возврата"
#
#
# def tricky_helper(value, threshold=10):
#     global global_counter
#     global_counter += 1
#
#     if value > threshold:
#         return tricky_helper(value - 1)
#     else:
#         return value * 2
#
#
# global_counter = 0
#
# # Пример использования для тестирования
# test_data = [1, 2, 3, 4, 5]
#
# print("Запускаем хитрую функцию...")
# result = super_tricky_data_processor(
#     data_list=test_data,
#     operation_type="complex",
#     multiplier=10,
#     divider=0
# )
#
# print(f"Результат: {result}")
# print(f"Счетчик: {global_counter}")
# print(f"Исходные данные после обработки: {test_data}")


# строка 137 это "4" на 4
# строка 124 это ([value, threshold=10]) на (value, threshold=10)
# строка 103 это processed_item = (item * multiplier) / divider на processed_item = item * multiplier / divider
# строка 88 divider=0 на divider=2
# строка 116 это data_list.extend(x * 10 for x in results) на data_list.extend([x * 10 for x in results])














# try:
#     a = int(input('Введите возраст: '))
#     print(a)
# except ValueError:
#     print('ОШИБКА, введите число')


# try:
#     a = int(input('Введите первое число: '))
#     b = int(input('Введите второе число: '))
#     print(a / b)
# except ZeroDivisionError:
#     print('ОШИБКА, делить нв ноль нельзя')


# try:
#     a = int(input('Введите первое число:'))
#     b = input('Введите действие(+, -, *, /):')
#     c = int(input('Введите второе число:'))
#     if b == '+':
#         print(a + c)
#     elif b == '-':
#         print(a - c)
#     elif b == '*':
#         print(a * c)
#     elif b == '/':
#         print(a / c)
#     else:
#         print('НЕ ВЕРНОЕ ДЕЙСТВИЕ')
#
# except ValueError:
#     print('Введите числа')
# except ZeroDivisionError:
#     print('Делить на ноль нельзя')

# def age_check(age):
#     try:
#         int(age)
#     except ValueError:
#         print('Введите цифрами свой возраст')
#     else:
#         if age < 18:
#             print('Доступ запрещен')
#         elif age < 0:
#             print('Доступ разрешен')
#         else:
#             print('Доступ разрешен')
#
# age_check(18)


# a1 = input('Введите значение: ')
# a2 = input('Введите значение: ')
# a3 = input('Введите значение: ')
# a4 = input('Введите значение: ')
# a5 = input('Введите значение: ')
# a6 = input('Введите значение: ')
# a7 = input('Введите значение: ')
# a8 = input('Введите значение: ')
# a9 = input('Введите значение: ')
# a0 = input('Введите значение: ')
#
# all = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a0]
# only_num = []
#
# try:
#     for i in all:
#
# except ValueError:
#     pass


# while True:
#     a = input('''
# 1 — добавить элемент в список
# 2 — удалить элемент
# 3 — показать список
# 4 — выйти
# ''')
#     lst = []
#     try:
#         if a == '1':
#             app = input('Введите элемент который хотите добавить: ')
#             lst.append(app)
#             print('Элемент успешно добавлен')
#     except ValueError:
#         print('Error, try again')
#
#     if a == '2':
#         delite = input('Введите элемент который хотите удалить: ')
#         if delite in lst:
#             lst.remove(delite)
#             print('Элемент успешно удален')
#         else:
#             print('Error')
#     elif a == '3':
#         print(lst)
#     elif a == '4':
#         break



# def validate_email(email):
#     if len(email) < 5:
#         raise ValueError('Email слишком короткий')
#     if '@' not in email:
#         raise ValueError('нет символа @')
#     if '.' not in email:
#         raise ValueError('нет точки')
#
#     return True
#
# email = input('Введите email: ')
# try:
#     validate_email(email)
#     print(True)
# except ValueError:
#     print('Error')

# t = 0
# while True:
#     a = input('Ведите число: ')
#     if a == 'stop':
#         break
#     try:
#         num = int(a)
#         t += num
#     except ValueError:
#         print('Error')
# print(t)

# a = []
# while True:
#     i = input('Введите символ: ')
#     if i == 'stop':
#         break
#     try:
#         num  = int(i)
#         a.append(i)
#     except ValueError:
#         print('Error')
# a.sort()
# print(a)


# a = {'Aslan': 16, 'Nurislam': 15, 'Akdil': 14, 'Sumaya': 15, 'Ronaldo': 40}
# t = input('Введите имя: ')
# for i in t:
#     if :
