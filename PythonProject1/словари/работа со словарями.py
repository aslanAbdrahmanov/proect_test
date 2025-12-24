# dictionary
# users = {1: 'Tom',
#          2: 'Bob',
#          3: 'Bill'
# }
# users1 = {'Tom': 'tom123@gmail.ru', 'Bob': 'bob123@gmail.com', 'Bill': 'bill123@gmail.org' }
#
# objects = {1: 'Tom', '2': True, 3: 100.2}
#
# objects1 = dict()
# objects2 = {}
#
# users_tuple = [
#     ['+996506889922', 'Tom'],
#     ['+996506889122', 'Bob'],
#     ['+996506843421', 'Bill'],
#     ['+996506565634', 'Jack'],
# ]
#
# dict_tuple = dict(users_tuple)
#
# dict_list = {
#     'Tom','+996506889922',
#     'Bob','+996506889122',
#     'Bill','+996506843421',
#     'Jack','+996506565634',
#
# }
# dict_list['john'] = '+996704334455'
#
# # print(dict_list)

users3 ={
    'Bob': '+996709232323',
    'Alicce': '+996708123450',
    'Tom': '+996703345676'
}

# users4 = users3.get('Jack')
users5 = users3.get('Jack', 'unknow user')
# del users3['Tom']
print(users5)
# # users6 = users3.pop('Bob')
# users7 = users3.pop('uiuo', 'unkown user')
# # users3.clear()
#
# users8 = users3.copy()
#
# us1 = {1: 'Tom', 2: 'Bob'}
# us2 = {3: 'Alice', 4: 'Jack'}
#
# us1.update(us2) # объеденяет словари
# #
# # for key in us1:
# #     print(f'key: {key} value: {us1[key]}')
#
# # print(us1.items()) # все значения
# # print(us1.keys()) # выводит только ключи
# # print(us1.values()) # выводит только значения
#
# user_list = {
#     'Tom': '+996506889922',
#     'Bob': '+996506889122',
#     'Bill': '+996506843421',
#     'Jack': '+996506565634'
# }
#
# # for i, j in user_list.items():
# #     print(f'name: {i}, phone: {j}')
#
# items_dict = {
#     1: {6: '2', 3:'4'},
#     2: {1: '2', 3:'4'}
# }
# print(items_dict[1][3])
