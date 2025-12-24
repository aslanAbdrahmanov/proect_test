# ООП это объектно-ориентированные программирование
# Инкапсуляция - скрывает данные

# class MyClass:
#     def __init__(self, balance: int):
#         # self.balance = balance # public - публичный
#         self._balance = balance # protected - защищенный
#         # self.__balance = balance # private - приватный
#     def get(self):
#         return self._balance
# a = MyClass(15)
# print(a.__dict__)
# a1_balance = 10
# print(a.__dict__)
#
# class Person:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age
#
#     @property
#     def age(self):
#         return self.__age
#
#     @age.setter
#     def age(self, value):
#         if value >= 0:
#             self.__age = value
#         else:
#             print('возраст не может быть отрицательным')
#
# a = Person('Akdil', 14)
# a.age = 19
# print(a.age)



#   ИНПАКСУЛЯЦИЯ  ООП
# class Car:
#     def __init__(self, model , year, color):
#         self.__model = model
#         self.__year = year
#         self.__color = color
#
#
#     def get(self):
#         return f"маалымат алынды  {self.__model}"
#     def get1(self):
#         return f"2 маалымат алынды  {self.__color}"
#
#
#     def set(self, new_model):
#         self.__model = new_model
#         return f"новая модель обнавлен  {self.__model}"
#
#
# car = Car("BMW",2020,"black")
# print(car.get())
# print(car.get1())
# print(car.set("Mers"))


# class Student:
#     def __init__(self, name, grade):
#         self.name = name
#         self.__grade = grade
#
#     def get(self):
#         return f'grade: {self.__grade}'
#
#     def set(self, value: int):
#         if value >1 and value <=5:
#             self.__grade = value
#         return self.__grade
#
# a = Student('Aslan', 4)
# print(a.get())
# print(a.set(5))



# class User:
#     def __init__(self, age):
#         self.__age = age
#
#     def get(self):
#         return self.__age
#
#     def set(self, nums: int):
#         if nums > 0 and nums < 120:
#             self.__age = nums
#             return self.__age
#         else:
#             return 'Не корректный возраст'
#
# a1 = User(16)
# print(a1.get())
# print(a1.set(18))



# class Laptop:
#     list_ram = [4,8,16,32]
#     list_storage = [128, 256, 512, 1024]
#     def __init__(self, brand, model, ram, storage):
#         self.__brand = brand
#         self.__model = model
#         self.__ram = ram
#         self.__storage = storage
#
#     def info(self):
#         return f'\nmodel: {self.__model} \nbrand: {self.__brand} \nRAM: {self.__ram}  \nstorage: {self.__storage}'
#
#     def upgrade_ram(self, new_ram):
#         if new_ram > self.__ram:
#             self.__ram = new_ram
#             return self.__ram
#         else:
#             return self.__ram