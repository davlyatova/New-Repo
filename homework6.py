# 1 task
try:
    num1 = float(input("Введите первое число: "))
    num2 = float(input("Введите второе число: "))

    result = num1 / num2
    print("Результат:", result)

except ValueError:
    print("Ошибка: нужно ввести число")

except ZeroDivisionError:
    print("На ноль делить нельзя")

# 2 task 
student = {
    "name": "Askar",
    "age": 18,
    "grade": 90
}

try:
    key = input("Введите ключ: ")
    print("Значение:", student[key])

except KeyError:
    print("Такого ключа нет!")

# 3 task
# 1. Создаём функцию
def calculate_area(width, height):
    return width * height


# 2. Просим пользователя ввести данные
try:
    width = float(input("Введите ширину: "))
    height = float(input("Введите высоту: "))

    # 3. Вызываем функцию
    area = calculate_area(width, height)

    # 4. Выводим результат
    print("Площадь прямоугольника:", area)

except ValueError:
    print("Введите корректные числа!")
