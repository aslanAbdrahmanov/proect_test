class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = list(marks)

    def __getitem__(self, item):
        if 0 <= item < len(self.marks):
            print('getitem work')
            return self.marks[item]
        else:
            raise IndexError('вы вышли за границы индекса')

    def __setitem__(self, key, value):
        if not isinstance(key, int) or key < 0:
            return 'индекс не должен быть отрицательным'
        self.marks[key] = value
        print('setitem work')

    def __delitem__(self, key):
        if not isinstance(key, int) or key < 0:
            return TypeError('индекс не должен быть отрицательным')
        del self.marks[key]
        print('delitem work')


    def __str__(self):
        return f'{self.name} \n {self.marks}'

s1 = Student('Akdil', [5,3,2,4,6,7,5])
print(s1[4]) # use getitem
s1[0] = 10 # use setitem
del s1[1] # use delitem
print(s1)