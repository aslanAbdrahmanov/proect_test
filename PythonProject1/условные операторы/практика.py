a = ["Aslan", "Akdil", "Sumays", "Nurislam"]
b = ["Bishkek", "Cant"]
c = ["1234","question"]

nm = input("Как вас завут? ")

if nm in a:
    city = input("В каком городе вы живете? ")
    if city in b:
        password = input("Ведите пароль: ")
        if password not in c:
            print("Доступ разрещен")
        else:
            print("Доступ запрещен")
    else:
        print("Доступ запрещен")
else:
    print("Доступ запрещен")
