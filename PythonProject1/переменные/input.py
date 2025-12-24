name = input("Как вас завут? ") #str
current_year = int(input("Какой сейчас год? ")) #int
birth_year = int(input("Какого ты года рождения? ")) #int
age = current_year - birth_year
print(f"В этом году тебе будет {age} лет")
print(f"Через 5 лет тебе будет {age + 5} лет")
