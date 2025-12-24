# def find_word(text: str):
#     g = 'aeiouAEIOU'
#     l = 0
#     t = 0
#     for i in text:
#         if i in g:
#             l += 1
#         else:
#             t += 1
#     print("Гласных: ", l)
#     print("Согласных: ", t)
#     print('Общее кол-во:', len(text))
#
# find_word('peyucbsglqtfnjakfhyckiufnxtrnb')
# from строки.практика import second
#
#
# def find_words(text: str):
#     word = 'aeiouAEIOU'
#
#     vowel_letters = 0
#     consonants_letters = 0
#
#     for letter in text:
#         if letter in word:
#             vowel_letters += 1
#         else:
#             consonants_letters += 1

#     result = vowel_letters + consonants_letters
#
#     print(
#         f'гласные: {vowel_letters}\n'
#         f'согласные: {consonants_letters}\n'
#         f'общее количество: {result}'
#           )
#
#
# find_words('sefsefsf sefnsefjskefjskjfn skfnskjefn skjefn ksjfn skjnf ksjf')

# even = []
# not_even = []
# def divide_odd(numbers: list):
#     for i in numbers:
#         if i % 2 == 0:
#             even.append(i)
#         else:
#             not_even.append(i)
#     return f'четные - {even} \nне четные - {not_even}'
# print(divide_odd([1,3,7,4,46,35,86,28,95,4,65,21,32,9]))
#
#
# def calculate():
#     first_num = int(input('введите первое число: '))
#     second_num = int(input('введите второе число: '))
#     type_operation = input('введите тип операции: ')
#     def plus():
#         return first_num + second_num
#     def minus():
#         return first_num - second_num
#     def multiplication():
#         return first_num * second_num
#     def division():
#         return first_num // second_num
#     match type_operation:
#             case '+':
#                 return plus()
#             case '-':
#                 return minus()
#             case '*':
#                 return multiplication()
#             case '/':
#                 return division()
#             case _:
#                 return 'operation error'
#
# print(calculate())

# def greet(name, lang):
#
#     def hello_en():
#         return f'Hello, {name}'
#     def hello_ru():
#         return f'Привет, {name}'
#     def hello_kg():
#         return f'Кандай, {name}'
#
#     if lang == 'en':
#         return hello_en()
#     elif lang == 'ru':
#         return hello_ru()
#     elif lang == 'kg':
#         return hello_kg()
#     else:
#         return 'error'
#
# print(greet("Асел", "ru"))  # Привет, Асел!
# print(greet("Tim", "en"))  # Hello, Tim!

# users_names = []
#
#
# def users():
#     type_operation = input('Выберите тип операции get или create или сlear: ')
#
#     def get():
#         print('список имен:', users_names)
#         return users()
#
#     def create():
#         us = input('Введите имя пользователя что бы добавить его в список: ')
#         users_names.append(us)
#         print('пользователь успешно добавлен в список')
#         return users()
#     def clear():
#         users_names.clear()
#         print('Пользователи очищены')
#         return users()
#
#     if type_operation == 'get':
#         return get()
#     elif type_operation == 'create':
#         return create()
#     elif type_operation == 'clear':
#         return clear()
#     else:
#         return "вы вышли из системы"
#
# print(users())

# def range1(first, second):
#     if second == first:
#         return
#     print(first)
#     return range1(first+1, second)
#
# range1(1, 21)

# def print_even(n):
#     if n == 0:
#         return
#     if n % 2 == 0:
#         print(n)
#     print_even(n - 1)
#
# print_even(36)

def replace_word(lst: list, word1: str, word2: str) -> list:
    # ваша задача, если word1 будет внутри lst то вы должны заменить его на word2
        if word1 in lst:
            lst[lst.index(word1)] = word2
        return lst






print(replace_word(lst=['Sumaya', 'Aslan', 'Nurislam'], word1='Aslan', word2='Tologon'))