# class Point:
#     def __new__(cls, *args, **kwargs):
#         print('вызывается new()')
#         return super().__new__(cls)
#
#     def __init__(self, x=0, y=0):
#         print(f'вызывается init() {self}')
#         self.x = x
#         self.y = y
# pt = Point(1,2)
# print(pt)


class UpperCaseStr(str):
    def __new__(cls, value):
        return super().__new__(cls, value.upper())

a1 = UpperCaseStr('hello')
print(a1)