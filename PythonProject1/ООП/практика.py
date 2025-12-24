# class Student:
#     def __init__(self, name, age, grades):
#         self.name = name
#         self.age = age
#         self.grades = grades
#     def grade(self):
#         return f'name: {self.name}, {sum(self.grades) // len(self.grades)}'
#     def info(self):
#         return f'name: {self.name}, age: {self.age}, grades: {self.grades}'
#     def clas(self):
#         if self.age >= 6 and self.age <= 9:
#             return 'младший класс'
#         elif self.age >= 10 and self.age <= 15:
#             return 'средний класс'
#         elif self.age >= 16 and self.age <= 18:
#             return 'высший класс'
#
# grade = Student('Alice', 17, [4,4,5,3,4,5])
# grade1 = Student('Aslan', 11, [4,3,5,3,3,4])
# print(grade.grade())
# print(grade.info())
# print(grade.clas())
# print(grade1.grade())
# print(grade1.info())
# print(grade1.clas())
from tkinter.font import names


# class Product:
#     def __init__(self, lst: list):  # это метод, все методы внутри класса методы
#         self.lst = lst #  'lst' атрибут экземпляра
#     def get(self):
#         return f'список продуктов: {self.lst}'
#     def append(self, append):
#         self.lst.append(append)
#         return f'значение добавлено{self.lst}'
#     def delete(self, delete):
#         self.lst.remove(delete)
#         return f'значение удалено{self.lst}'
#
# a1 = Product(lst=['apple', 'strawberry', 'watermelon', 'cherry', 'banana'])
# print(a1.get())
# print(a1.append('melon'))
# print(a1.delete('apple'))

# class Plus:
#     number = 0
#     def plus(self):
#         self.number += 1
#         return
#
# a1 = Plus()
# a1.plus()
# a1.plus()
# a1.plus()
# a1.plus()
# a1.plus()
# print(a1.number)




class BankAccount:
    # у него будет атрибуты экземпляра name, bank_name, balance
    # 1 пополнение счета, 2 снять деньги с баланса, 3 информация о пользователе
    # все ответы программы должны быть полноценными, информативными и побольше официоза.
    def __init__(self, name: str, bank_name, balance: int):
        self.name = name
        self.bank_name = bank_name
        self.balance = balance
        print('Здравствуйте, приветствуем вас в нашем банке!')

    def plus_balance(self):
        balance = int(input('Введите сумму пополнения: '))
        self.balance += balance
        return f'Баланс пополнен на сумму {balance} сом, ваш баланс составляет {self.balance} сом'

    def minus_balance(self):
        minus = int(input(f'Введите сумму которую хотите снять: '))
        if minus <= self.balance:
            self.balance -= minus
            return f'Вы успешно сняли деньги с баланса, ваш баланс составляет {self.balance}'
        else:
            return 'В вашем балансе не достаточно средств'

    def info_user(self):
        return f'Имя пользователя: {self.name}, баланс: {self.balance}, банк: {self.balance}.'

    def exit(self):
        return 'Вы вышли из системы'

    def info_balance(self):
        return f'Ваш баланс составляет {self.balance} сомов'

    def type_operation(self):
        type_operation = input(f'''
Выберите тип операции:
пополнить счет: 1,
снять деньги с баланса 2,
информация о пользователе 3
выход из системы: 4
проверка баланса: 5
Пишите здесь: ''')
        if type_operation == '1':
            return a3.plus_balance()
        elif type_operation == '2':
            return a3.minus_balance()
        elif type_operation == '3':
            return a3.info_user()
        elif type_operation == '4':
            return a3.exit()
        elif type_operation == '5':
            return a3.info_balance()
        else:
            print('нету такой операции')
            return a3.type_operation()

a3 = BankAccount('Aslan', 'MBank', 12000)
while True:
    print(a3.type_operation())


# class Person:
#     def __init__(self, name, age: int):
#         self.name = name
#         self.age = age
#
#     def check_age(self):
#         if self.age >= 18:
#             return True
#         elif self.age < 1:
#             return 'error'
#         else:
#             return False

# a = Person('Akdil', 19)
# print(a.check_age())

# class Animal:
#     def sound(self):
#         print(f'животное издает звук')
#
# class Dog(Animal):
#     def sound(self):
#         print(f'гав-гав')
#
# class Cat(Animal):
#     def sound(self):
#         print(f'мяу-мяу')
#
# animals = [Animal(), Dog(), Cat()]
# for i in animals:
#     i.sound()


# class Transport:
#     def __init__(self, name, speed):
#         self.name = name
#         self.speed = speed
#     def info(self):
#         print(f'name:{self.name}, speed:{self.speed}')
# class Car(Transport):
#     def __init__(self, name, speed, fuel_type):
#         self.fuel_type = fuel_type
#         super().__init__(name, speed)
#     def info(self):
#         print(f'name:{self.name}, speed:{self.speed}, fuel: {self.fuel_type}')
#
# class ElectricCar(Car):
#     def __init__(self, name, speed, battery_capacity):
#         self.battery_capacity = battery_capacity
#         super().__init__(name, speed)
#     def info(self):
#         print(f'name:{self.name}, speed:{self.speed}, battery_capacity:{self.battery_capacity}')
#
# a = Car('BMW', 300, 'benzin_95')
# a2 = ElectricCar('Tesla', 270, 'Electro')
# print(a.info())
# print(a2.info())


# class Course:
#     def __init__(self, title, duration: int):
#         self.title = title
#         self.duration = duration
#
#     def describe_course(self):
#         print(f'course: {self.title}, duration: {self.duration} hours')
#
# class OnlineCourse(Course):
#     def __init__(self, title, duration: int, platform):
#         self.platform = platform
#         super().__init__(title, duration)
#
#     def show_platform(self):
#         print(f'platform: {self.platform}')
#
# class PremiumCourse(OnlineCourse):
#     def __init__(self, title, duration: int, platform, price):
#         self.price = price
#         super().__init__(title, duration, platform)
#
#     def show_price(self):
#         print(f'price: {self.price}')
#
#
# c1 = Course("Математика", 40)
# c2 = OnlineCourse("Python для начинающих", 30, "Coursera")
# c3 = PremiumCourse("Data Science", 50, "Udemy", 200)
#
# c1.describe_course()
# c2.describe_course()
# c2.show_platform()
# c3.describe_course()
# c3.show_platform()
# c3.show_price()


# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def make_sound(self):
#         print(f'{self.name} издаёт звук 🎶🎶')
#
# class Bird(Animal):
#     def __init__(self, name, age, wing_span):
#         super().__init__(name, age)
#         self.wing_span = wing_span
#
#     def fly(self):
#         print(f'{self.name} летит с размахом крыльев {self.wing_span} см 🐥')
#
# class Parrot(Bird):
#     def __init__(self, name, age, wing_span, vocabulary):
#         super().__init__(name, age, wing_span)
#         self.vocabulary = vocabulary
#
#     def speak(self):
#         print(f'{self.name} может повторять {self.vocabulary} слов 🗣️')
#
#
# a1 = Animal("Лев", 5)
# b1 = Bird("Сокол", 3, 120)
# p1 = Parrot("Кеша", 2, 25, 50)
#
# a1.make_sound()
# b1.make_sound()
# b1.fly()
# p1.make_sound()
# p1.fly()
# p1.speak()



# class BankAccount:
#     def __init__(self, balance, pin):
#         self.__balance = balance
#         self.__pin = pin
#
#     def deposit(self, amount):
#         self.__balance += amount
#
#     def withdraw(self, amount, pin):
#         if pin == self.__pin:
#             self.__balance -= amount
#
#     def show_balance(self, pin):
#         if pin == self.__pin:
#             print(f'{self.__balance}')
#
# class SavingsAccount(BankAccount):
#     def __init__(self, balance, pin, interest_rate):
#         super().__init__(balance, pin)
#         self.interest_rate = interest_rate
#     def add_interest(self)


# class Transport:
#     def __init__(self, speed, capacity):
#         self.__speed = speed
#         self.__capacity = capacity
#
#     def move(self):
#         return f'Транспорт движется со скоростью {self.__speed} к/ч'
#     def get_info(self):
#         return f'Скорость: {self.__speed}, вместимость: {self.__capacity}'
# class Car(Transport):
#     def __init__(self, speed, capacity, fuel):
#         super().__init__(speed, capacity)
#         self.__fuel = fuel
#     def move(self):
#         return f'Машина едет со скоростью {self.__speed} км/ч. Расход топлива: {self.__fuel} л/100км'
# class Bus(Transport):
#     def init(self, speed, capacity, route):
#         super().__init__(speed, capacity)
#         self.__route = route
#
#     def move(self):
#         print(f"Автобус следует по маршруту {self.__route} со скоростью {self.__speed} км/ч")
#     def get_info(self):
#         return f"{super().get_info()}, Маршрут: {self.__route}"
# class Plane(Transport):
#     def init(self, speed, capacity, altitude):
#         super().__init__(speed, capacity)
#         self.__altitude = altitude
#
#     def move(self):
#         print(f"Самолёт летит на высоте {self.__altitude} м со скоростью {self.__speed} км/ч")
#
#     def get_info(self):
#         return f"{super().get_info()}, Высота: {self.__altitude} м"
#
# transports = [
#     Car(180, 4, 8),
#     Bus(90, 50),
#     Plane(900, 10000)
# ]
#
# for t in transports:
#     t.move()
#     print(t.get_info())
#     print("-" * 40)


# class Car:
#     def __init__(self, name_move, speed):
#         self.name_move = name_move
#         self.speed = speed
#
#     def move(self):
#         return f'{self.name_move}'
#
#     def max_speed(self):
#         return f'{self.speed}'
#
#
# class Plane:
#     def __init__(self, name_move, speed):
#         self.name_move = name_move
#         self.speed = speed
#
#     def move(self):
#         return f'{self.name_move}'
#
#     def max_speed(self):
#         return f'{self.speed}'
#
#
# class Sheap:
#     def __init__(self, name_move, speed):
#         self.name_move = name_move
#         self.speed = speed
#
#     def move(self):
#         return f'{self.name_move}'
#
#     def max_speed(self):
#         return f'{self.speed}'
#
#
# m1 = Car('машина', 260)
# m2 = Plane('самолет', 1200)
# m3 = Sheap('лотка', 170)
#
# a = [m1, m2, m3]
# for i in a:
#     print(i.move())
#     print(i.max_speed())



# class Person:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age
#
#     @property
#     def name(self):
#         return self.__name
#
#     @property
#     def age(self):
#         return self.__age
#
#
# class Student(Person):
#     def __init__(self, name, age):
#         super().__init__(name, age)
#         self.__grades = {}
#
#     def add_grade(self, subject, grade):
#         if subject not in self.__grades:
#             self.__grades[subject] = []
#         self.__grades[subject].append(grade)
#
#     def average(self):
#         total = 0
#         count = 0
#         for grades in self.__grades.values():
#             total += sum(grades)
#             count += len(grades)
#         return total / count if count > 0 else 0
#
#     def __str__(self):
#         return f"{self.name}: {self.age}, Усредненный балл: {self.average()}"
#
#     def __lt__(self, other):
#         return self.average() < other.average()
#
#     def __eq__(self, other):
#         return self.average() == other.average()
#
#
# class Course:
#     def __init__(self, title):
#         self.title = title
#         self.students = []
#
#     def add_student(self, student):
#         self.students.append(student)
#
#     def show_students(self):
#         print(f"Курс: {self.title}")
#         for student in self.students:
#             print(student)
#
#
# s1 = Student("Айсулуу", 20)
# s2 = Student("Бекзат", 21)
# s3 = Student("Мээрим", 19)
#
# s1.add_grade("Математика", 95)
# s1.add_grade("Python", 88)
# s2.add_grade("Python", 70)
# s3.add_grade("Математика", 90)
#
#
#
# course_python = Course("Python")
# course_math = Course("МАТЕМАТИКА")
#
#
# course_python.add_student(s1)
# course_python.add_student(s2)
# course_math.add_student(s2)
#
#
# course_python.show_students()
# course_math.show_students()