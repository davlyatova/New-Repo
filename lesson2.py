# 1 задание 
password = input("введите пароль: ")
if password == "python123" : 
    print("Доступ разрешён")
else: 
    print("Неверный пароль")

# 2 задание
tariff = input("Введите тариф(basic, standart или premium): ")
if tariff == "basic":
    print("доступ к базовым функциям")
elif tariff == "premium":
    print("Доступ к стандартным функциям")
elif tariff == "premium":
    print("Полный доступ")
else:
    print("Тариф не найден")

# 3 задание 
temp = int(input("Введите температуру: "))
if temp >30:
    print("Очень жарко")
elif 15 <= temp <= 30:
    print("Тепло")
elif 5 <= temp <=14:
    print("Прохладно")
else:
    print("Холодно")

# 4 задание 
result = input("Введите результат (сдал / не сдал): ")
if result == "сдал":
    print("Поздравляем экзамен сдан")
elif result == "не сдал": 
    print("Экзамен не сдан")
else:
    print("Некорректный ввод")

# задание 
text = input("Введите строку: ")
print("Первые 3 символа:", text[:3])
print("Последние 3 символа:", text[-3:])
print("Без первого и последнего символа:", text[1:-1])