# task 1 
num1 = int(input("Введите целое число:"))
num2 = float(input("Введите дробное число:"))
summa = num1 + num2
rasnost = num1 - num2
umnoj = num1 * num2
delit = num1 / num2
print("сумма:", summa)
print("разность:", rasnost)
print("произведение:", umnoj)
print("деление:", delit)

# task 2 
num = int(input("Введите число:"))
if num > 0:
    print("Число положительное") 
elif num < 0:
    print("Число отрицательное")
else:
    print("Число равна нулю")

if num % 2 == 0:
    print("Число четное")
else:
    print("Число нечетное")

# task 3
age = int(input("Введите ваш возраст:" ))
oput = float(input("Введите опыт работы(в годах):" ))
if age >= 18 and oput >1:
    print("Допущен")
elif age >= 18 and oput <=1:
    print("Требуется опыт")
else:
    print("Не подходит")

# task 4 
numbers = [1, 5, 3, 8, 2, 10, 4]
total = 0
even = 0
max = numbers[0]
for num in numbers :
    total += num
    if num % 2 == 0: 
        even += 1
    if num > max:
        max = num
print("введите всех элементов:", total)
print("Количество чётных чисел:", even)
print("Максимальное число:", max)

# task 5 
numbers = [4, -2, 7, 6, 1]
for i in range(5):
    x = int(input())
    numbers.append(x)
print(numbers)
min_num = numbers[0]
max_num = numbers[0]
even = 0
negative = False
for n in numbers:
    if n < min_num:
        min_num = n

    if n > max_num:
        max_num = n

    if n % 2 == 0:
        even = even + 1

    if n < 0:
        negative = True
print("Минимальное число:", min_num)
print("Максимальное число:", max_num)
print("Количество чётных чисел:", even)

if negative:
    print("В списке есть отрицательные числа")
else:
    print("Отрицательных чисел нет")