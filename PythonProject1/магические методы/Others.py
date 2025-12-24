# class A:
#     def __getattribute__(self, item): # сработает есть значение
#         print('getattribute', item)
#         return object.__getattribute__(self, item)
#
#     def __getattr__(self, item): # сработает когда атрибут не найден
#         print('getattr', item)
#         return 'default'
#
# a = A()
# a.x = 12
# print(a.x)
# print(a.y)

# class Vector:
#     def __init__(self, *components):
#         self._c = list(components)
#
#     def __str__(self):
#         return f'{self._c}'
#     def __len__(self):
#         return len(self._c)
#
#     def __getitem__(self, item):
#         return self._c[item]
#
#     def __setitem__(self, key, value):
#         self._c[key] = value
#
#     def __iter__(self):
#         return iter(self._c)
#
# obj = Vector(1,2,3)
# print(len(obj))
# print(obj[0])
# result = obj[0] = 9
# print(result)
# print(obj)
# for i in obj:
#     print(i)