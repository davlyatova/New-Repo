# 1 task
numbers = [3, 7, 10, 2, 8]

# создаём новый список квадратов
squared_numbers = list(map(lambda x: x**2, numbers))

# выводим результат
print(squared_numbers)

# 2 task
words = ["python", "java", "javascript", "go", "c++"]

# находим самое длинное слово
longest_word = max(words, key=lambda x: len(x))

# выводим результат
print(longest_word)

#3 task
def check_student(name, grade):
    message = lambda n, text: f"{n}, {text}"

    if grade == 5:
        return message(name, "отлично!")
    elif grade == 4:
        return message(name, "хорошо!")
    elif grade == 3:
        return message(name, "удовлетворительно")
    else:
        return message(name, "нужно подтянуться")


try:
    name = input("Введите имя: ")
    grade = int(input("Введите оценку: "))

    result = check_student(name, grade)
    print(result)

except ValueError:
    print("Ошибка: введите число для оценки")
