# Наследование позволяет создать новый класс
# на основе уже существующего класса
# является одним из краеугольных камней объектно-ориентированного программирования.

# ключевым понятием наследования является подкласс и суперкасс
# подкласс наследует от суперкласса все публичные атрибуты и методы
# суперкласс еще называют базовым (base class) или родительским
# (parent class), а подкласс - производным (derived class) или же дочерним (child class).

# class имя_подкласс(название_существующего_класса):
#       # методы_атрибуты подкласса


# class University:
#     def __init__(self, name):
#         self.name = name
#
#     def info(self):
#         return f'name: {self.name}'
#
# class Student(University):
#     def move(self):
#         return f'я учусь в {self.name}'
#
# class Student2(University):
#     def move(self):
#         return f'2я учусь в {self.name}'
#
# class Student3(University):
#     def move(self):
#         return f'3я учусь в {self.name}'
#
# a = Student('Oxford')
# print(a.info())
# a = Student2('Oxford')
# print(a.move())

# class University:
#     def unic_info(self):
#         return f'Oxford'
#
# class Courses:
#     def course_info(self):
#         return f'курсы по математике'
# class Student(University, Courses):
#     pass
#
# a = Student()
# print(a.course_info())
# print(a.unic_info())















# class Animal:
#     def __init__(self, voice, organs, colors, ves,):
#         self.voice = voice
#         self.organs = organs
#         self.colors = colors
#         self.ves = ves
#     def Animal_voice(self):
#         return "голос"
#     def move(self):
#         return "начать движение"
#     def slip(self):
#         return "спать"
#
# class Dog(Animal):
#     def __init__(self ,voice, organs, colors, ves, name_dog,poroda, gender):
#         self.voice = voice
#         self.organs = organs
#         self.colors = colors
#         self.ves = ves
#         self.name_dog = name_dog
#         self.poroda = poroda
#         self.gender = gender
#
#     def dog_voice(self):
#         return f"{self.voice}"
#     def move_dog(self):
#         return f"start moveing{self.name_dog}"
#     def slip_dog(self):
#         return "спать"
#
#
# dog = Dog("gaf - gaf", "brain", "black",
#           "8кг",
#           " Rex",
#           "Avcharka",
#           "man")
# print(dog.dog_voice())
# print(dog.move_dog())







class Animal:
    def __init__(self, name, age):
        self.name  = name
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, value):
        if value >= 0 and value <= 50:
            self.__age = value
            return self.__age
        else:
            return 'error'
    def info(self):
        return f'name: {self.name}, age: {self.__age}'

class Dog(Animal):
    def __init__(self, name, age, breed):
        self.name  = name
        self.__age = age
        self.__breed = breed

    def get_breed(self):
        return self.__breed

    def info(self):
        return f'имя:{self.name} возраст:{self.__age} порода: {self.__breed}'


class Tiger(Animal):
    def __init__(self, name, age, origin):
        self.name  = name
        self.__age = age
        self.__origin = origin

    def get_origin(self):
        return self.__origin

    def info(self):
        return f'имя:{self.name} возраст:{self.__age} регион: {self.__origin}'

a1 = Animal('Tom', 5)
print(a1.get_age())
print(a1.set_age(7))


a2 = Dog('Tom', 5, 'авчарка')
print(a2.get_breed())
print(a2.info())


a3 = Tiger('Tom', 11, 'Russia')
print(a3.get_origin())
print(a3.info())