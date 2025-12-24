#return
def num():
    return 122345
a = num()
print(a - 5)

def square(x):
    return x * x

a = square(6)
print(a)

def greet(name):
    return 'hello' + name
print(greet('nuri'))

def test():
    print('before return')
    return 'its return'
    # print('after return')

print(test())

def check_age(age):
    if age < 18:
        print('Dostup zapreshen')
        return
    print('Dostup razreshen')

check_age(19)
