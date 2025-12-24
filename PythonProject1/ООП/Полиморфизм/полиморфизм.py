# полиморфизм - это возможность работать с совершенно
# разными объектами
# class Cat:
#     def sound(self):
#         return 'meow'
# class Dog:
#     def sound(self):
#         return 'gav'
# class Cow:
#     def sound(self):
#         return 'moo'
# animals = [Cat(), Dog(), Cow()]
# # for i in animals:
# #     print(i.sound())
#
# def add(a, b):
#     return a + b
#
# print(add(2,3))
# print(add([1,2], [3]))
# print(add('hell ', 'yeah'))
#
# class Animal:
#     def make_sound(self):
#         return f'животное издает звук: '
#
# class Dog(Animal):
#     def make_sound(self):
#         return f'Собака говорит: Гав 🐶'
#
# class Cat(Animal):
#     def make_sound(self):
#         return f'Кошка говорит: Мяу 😺'
#
# class Cow(Animal):
#     def make_sound(self):
#         return f'Корова говорит: Муу 🐮'
# animals = [Animal(), Dog(), Cat(), Cow()]
# for i in animals:
#     print(i.make_sound())












# class Pets:
#     def start(self):
#         return "Dog voice"
#
# class Animal:
#     def start(self):
#         return "Cat voice"
#
#
#
# main1 = Pets()
# main2 = Animal()
# print(main1.start())
# print(main2.start())




# class Цирк:
#     def __init__(self, инкапсюлация, наследование, полиморфизм):
#         self.__инкапсюлация = инкапсюлация
#         self.__наследование = наследование
#         self.__полиморфизм = полиморфизм
#
#     def info(self):
#         return 'Определение косаемо классов: '
#
# class Инкапсюлация(Цирк):
#     def info(self):
#         return 'Инкапсюлация: это публичные,защищенные, приватные атрибуты экземпляра'
#
# class Наследование(Цирк):
#     def info(self):
#         return 'Наследование это когда дочерний класс наследует атрибуты и экземпляры у наследуемого класса'
#
# class Полиморфизм(Цирк):
#     def info(self):
#         return 'полиморфизм - это возможность работать с совершенно разными объектами'
#
# a1 = [Цирк('инкапсюлация', 'наследование', 'полиморфизм'), Инкапсюлация('инкапсюлация', 'наследование', 'полиморфизм'), Наследование('инкапсюлация', 'наследование', 'полиморфизм'), Полиморфизм('инкапсюлация', 'наследование', 'полиморфизм')]
# for i in a1:
#     print(i.info())



# class Animal:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age
#
#     def get(self):
#         return f'{self.__name} \n{self.__age}'
#
#     def set_age(self, new_age):
#         if new_age >= 0 and new_age <= 100:
#             self.__age = new_age
#             return new_age
#         else:
#             return 'error'
#
#     def info(self):
#         return f'{self.__name} \n{self.__age}'
#
# a1 = Animal('Bobik', 3)
# print(a1.get())
# print(a1.set_age(6))
# print(a1.info())


# class Amimal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
# class Dog(Amimal):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def set_age(self, new_age):
#         if new_age >= 0 and new_age <= 10:
#             self.age = new_age
#         else:
#             return 'error'
#     def sound(self):
#         return f'Собака говорит: Гав 🐶'
#
# class Cat(Amimal):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def sound(self):
#         return f'Кошка говорит: Мяу 😺'
#
# class Bird(Amimal):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def sound(self):
#         return f'Птица говорит: чирик 🐦'
#
# a = Dog()
# a1 = [Dog('Bobik', 3), Cat('Mr. Fish', 2), Bird('Solovei', 1)]
# for i in a1:
#     print(i.set_age(4))
#     print(i.sound())




class Pyment:
    def __init__(self, owner, balance):
        self.__owner = owner
        self.__balance = balance

    def get(self):
        return f'balance: {self.__balance} \nowner: {self.__owner}'

    def deposit(self, amount: int):
        if amount > 0:
            self.__balance += amount
            return f'баланс пополнен на сумму: {amount} \nтекущий баланс: {self.__balance}'
        else:
            return 'error'

    def pay(self, amount):
        if amount > self.__balance:
            return 'error'
        else:
            self.__balance - amount
            return f'покупка на сумму:{amount}, текущий баланс:{self.__balance}'

    def info(self):
        return f'Owner: {self.__owner}, Balance: {self.__balance}'


class CardPayment(Pyment):
    def __init__(self, owner, balance):
        self.__owner = owner
        self.__balance = balance

    def pay(self, amount):
        comission = amount * 0.02
        amount_plus_commission = amount + comission
        if amount_plus_commission > self.__balance:
            return 'недостаточно средств'
        else:
            self.__balance - amount_plus_commission
            return f'оплата прошла успешно, ваш текущий баланс составляет: {self.__balance}'

class MobilePayment(Pyment):
    def __init__(self, owner, balance):
        self.__owner = owner
        self.__balance = balance

    def pay(self, amount):
        if amount > 5000:
            return f'отказ: сумма превышает лимит 5000 '

        else:
            commission = amount * 0.01
            amount_plus_commission = amount + commission

        if amount_plus_commission > 