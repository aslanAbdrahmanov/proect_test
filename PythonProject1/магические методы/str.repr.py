class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f'{self.name}\n{self.age}'

    def __repr__(self):
        return f'Class student: Name: {self.name}, Age: {self.age}'

    def get_info(self):
        print('Hello')

a1 = Student('Islam', 19)
print(a1)не