 # task 1 
for i in range(1, 101):
     if (i % 3 == 0) != (i % 5 == 0):
         print(i)

# task 2 
n = int(input("Enter a number: "))
fact = 1 
for i in range(1, n + 1):
    fact *= i
print("Ваш ответ:", fact)

# task 3
numbers = []
for i in range(10):
    num = int(input(f"Введите число {i + 1}: "))
    numbers.append(num)

# Вывод списка
print("Список чисел:", numbers)

# Отрицательные числа
negative_numbers = [x for x in numbers if x < 0]
print("Отрицательные числа:", negative_numbers)

# Количество положительных чисел
positive_count = len([x for x in numbers if x > 0])
print("Количество положительных чисел:", positive_count)

# Среднее арифметическое
average = sum(numbers) / len(numbers)
print("Среднее арифметическое:", average)


# task 4
nums = [5, 1, 9, 3, 9, 7]

max1 = None
max2 = None

for x in nums:
    if max1 is None or x > max1:
        max2 = max1
        max1 = x
    elif x < max1 and (max2 is None or x > max2):
        max2 = x

print(max2)
