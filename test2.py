# 1 task 
def greet_user(name, age):
    if age < 18:
        return f"Привет, {name}! Тебе ещё рано сюда."
    elif 18 <= age <= 40:
        return f"Добро пожаловать, {name}!"
    else:
        return f"Здравствуйте, {name}! Рады видеть опытных пользователей."
    
print(greet_user("Amina", 15))
print(greet_user("Bek", 25))
print(greet_user("Nurlan",  Fifty := 50))





# task 2 
nums = [2, 4, 6, 8]

square = lambda x: x ** 2

result = list(map(square, nums))

print(result)





# task 3 
num = int(input("Введите число: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")





# task 4 
with open("data.txt", "w") as okay:
    okay.write("\nDavlyatova \nTatyna \nAzamatovna")

with open("data.txt", "r") as okay:
   ttt = okay.read()
   print(ttt)