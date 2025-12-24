# class Person:
#     def __init__(self, name, age, profession,):
#         self.name = name
#
#     def display_info(self):
#         print(f'name:{self.name}')
#
# class Employee(Person):
#     def __init__(self, name, age, profession, company):
#         super().__init__(name, age, profession)
#         self.company = company
#
#     def display_info(self):
#         super().display_info()
#         print(f'company:{self.company}')
#
#
# a = Employee('Tom', 23, 'программист', 'Google')
# a.display_info()
#
#
#
# class A:
#     def __init__(self):
#         print('A')
#
# class B(A):
#     def __init__(self):
#         print('B')
#         super().__init__()
#
# class C(B):
#     def __init__(self):
#         print('C')
#         super().__init__()
#
# C()