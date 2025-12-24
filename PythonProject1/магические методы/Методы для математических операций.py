class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __add__(self, other):
        if isinstance(other, Product):
            return self.price + other.price
        elif isinstance(other, int):
            return self.price + other
        raise AttributeError

    def __sub__(self, other):
        if isinstance(other, Product):
            return self.price - other.price
        elif isinstance(other, int):
            return self.price - other
        raise AttributeError

    def __mul__(self, other):
        if isinstance(other, Product):
            return self.price * other.price
        elif isinstance(other, int):
            return self.price * other
        raise AttributeError

    def __truediv__(self, other):
        if isinstance(other, Product):
            return self.price / other.price
        elif isinstance(other, int):
            return self.price / other
        raise AttributeError

m1 = Product('Apple', 50)
b2 = Product('banana', 30)
print(b2 + 2)
print(m1 - 2)
print(m1 * 2)
print(m1 / 2)