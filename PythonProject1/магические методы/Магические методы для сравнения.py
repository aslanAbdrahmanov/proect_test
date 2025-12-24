class Oclock:
    def __init__(self, second: int):
        self.second = second

    def __gt__(self, other): #greater than
        if not isinstance(other, (int, Oclock)):
            raise TypeError('Данные должны быть int или экз. класса')
        if isinstance(other, int):
            print('int')
            return self.second > other
        elif isinstance(other, Oclock):
            print('экз')
            return  self.second > other.second
        return
    def __lt__(self, other): #less than
        if not isinstance(other, (int, Oclock)):
            raise TypeError('Данные должны быть int или экз. класса')
        if isinstance(other, int):
            print('int')
            return self.second < other
        elif isinstance(other, Oclock):
            print('экз')
            return  self.second < other.second
        return
    def __ge__(self, other): #greater or equal
        if not isinstance(other, (int, Oclock)):
            raise TypeError('Данные должны быть int или экз. класса')
        if isinstance(other, int):
            print('int')
            return self.second >= other
        elif isinstance(other, Oclock):
            print('экз')
            return  self.second >= other.second
        return
    def __le__(self, other): #less or equal
        if not isinstance(other, (int, Oclock)):
            raise TypeError('Данные должны быть int или экз. класса')
        if isinstance(other, int):
            print('int')
            return self.second <= other
        elif isinstance(other, Oclock):
            print('экз')
            return  self.second <= other.second
        return
    def __eq__(self, other): #equal
        if not isinstance(other, (int, Oclock)):
            raise TypeError('Данные должны быть int или экз. класса')
        if isinstance(other, int):
            print('int')
            return self.second == other
        elif isinstance(other, Oclock):
            print('экз')
            return  self.second == other.second
        return
    def __ne__(self, other): # not equal
        if not isinstance(other, (int, Oclock)):
            raise TypeError('Данные должны быть int или экз. класса')
        if isinstance(other, int):
            print('int')
            return self.second != other
        elif isinstance(other, Oclock):
            print('экз')
            return  self.second != other.second
        return

m1 = Oclock(10)
m2 = Oclock(11)
print(m1 != m2)