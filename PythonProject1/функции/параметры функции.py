# def say_hello(name, age):
#     print(f'name: {name} - age: {age}')
#
# say_hello(age=14, name='Akdil') #именованые
# say_hello('Aslan', 16) #пазиционный
#
# def say_helo(name='Symaya'):
#     print(name)
# say_helo()
# say_helo(name='Aslan')

#все параметры после * именованые
#все параметры после / пазиционные

# def minus(*,a, b):
#     print(a-b)
#
# minus(a=10, b=5)

# def sfm(a, /, b, *, c):
#     result = a + b + c
#     print(result)
#
# sfm(10, b=5, c=4)

def search_word(text):
    print(text)

