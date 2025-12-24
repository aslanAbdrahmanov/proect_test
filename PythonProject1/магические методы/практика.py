# class Student:
#     # у него будет атрибут экземпляра name: str, age: int, grade: list
#     # красивый вывод, вывод для разработчиков
#     # создать метод который поднимет возраст до 18 если он меньше 18(age=18 ОШИБКА!)
#     # и вы должны сделать так, чтобы оценки не были видны из-за предела класса!.
#     def __init__(self, name: str, age: int, grade: list):
#         self.name = name
#         self.age = age
#         self.__grade = grade
#     def __str__(self):
#         return f'имя: {self.name}\n возраст: {self.age}\n оценки:{self.__grade}'
#
#     def __repr__(self):
#         return f'\nInfo fot student \n name: {self.name}\n age: {self.age}\n grades:{self.__grade}\n'
#
#     def up(self):
#         x = 0
#         while self.age < 18:
#             self.age += 1
#             x += 1
#         return f'до 18 мы пробивали {x} лет'
#
# a = Student('Aslan', 16, [4,5,3,4,4,4,5,4])
# print(a.up())
# print(a)
# print([a])
# print(str(a))
# print(repr(a))



# class  ShoppingItem:
#     def __init__(self, name: str, price: int):
#         if price < 0:
#             raise ValueError('цена не может быть отрицательной')
#         self.__name = name
#         self.__price = price
#
#     def get_nm(self):
#         return self.__name
#     def get_prc(self):
#         return self.__price
#     def __str__(self):
#         return f'{self.__price}, ({self.__price}руб)'
#     def __repr__(self):
#         return f'ShoppingItem({self.__name} {self.__price} руб)'
#
#     class  SmartShoppingList(list):
#         def __init__(self, budget, economy_mode: float):
#             super().__init__()
#             self.__budget = budget
#             self.__economy_mod = economy_mode




# У вас будет класс Money, у него будут атрибуты экземпляра amount, currency
# у вас будет красивый вывод - "100 USD"
# у вас должен быть вывод для разработчиков,
# которую можно использовать как для создания объекта
# например "Money(100, USD)"
# у вас должен быть сложение, которая поднимает ошибку при сложении двух разных волют
# у ва должен быть сравнение которая возвращает True только
# если у вас amount и currency равны.

# class Money:
#     def __init__(self, amount, currency):
#         self.amount = amount
#         self.currency = currency
#     def __str__(self):
#         return f'{self.amount} {self.currency}'
#     def __repr__(self):
#         return f'Money({self.amount} {self.currency})'
#     def __add__(self, other):
#         if self.currency == other.currency:
#             return self.amount + other.amount
#         else:
#             raise ValueError('Сложение двух валют невозможен')
#     def __eq__(self, other):
#         if self.amount == other.amount and self.currency == other.currency:
#             return True
#         else:
#             return False
#
# m1 = Money(120, 'USD')
# m2 = Money(120, 'USD')
# print(m1 == m2)


# Создай класс FrozenList, который работает как кортеж — его нельзя изменить после создания.
#
# Что нужно сделать:
#
# 1. Конструктор __init__ - принимает список элементов
# 2. Длина __len__ - возвращает количество элементов
# 3. Доступ по индексу __getitem__ - позволяет читать элементы через frozen_list[i]
# 4. Запрети изменение - при попытке изменить элемент должно вызываться TypeError
# 5. Строковое представление __repr__ - красивый вывод вида FrozenList([1, 2, 3])
#
# Пример использования:
#
# ```python
# fl = FrozenList([1, 2, 3, 4, 5])
#
# print(len(fl))  # 5
# print(fl[2])    # 3
# print(fl)       # FrozenList([1, 2, 3, 4, 5])

# fl[0] = 100   # TypeError: FrozenList нельзя изменять!

class FrozenList:
    pass