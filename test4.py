class User:
    def __init__(self, name, age, balance):
        self.name = name
        self._age = age
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance
    
    
    @balance.setter 
    def balance(self, value):
        if value < 0:
            raise ValueError("Сумма не может быть отрицательным")
        self.__balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")

        if amount > self.__balance:
            raise ValueError("Недостаточно средств")

        self.__balance -= amount

    def get_role(self):
        return"User"
    

class Student(User):
    def __init__(self, name, age, course, balance):
        self.name = name
        self.age = age
        self.course = course
        self.balance = balance
    def get_role(self):
        return"Student"

class Teacher(User):
    def __init__(self, name, age, subject, balance):
        self.name = name
        self.age = age
        self.subject = subject
        self.balance = balance

    def get_role(self):
        return"Teacher"
    

student = Student("Nur", 20, 2, 500)
teacher = Teacher("Diana", 27, "Mathematic", 700)

users = [student, teacher]

for user in users:
    print(f"Имя: {user.name}, Роль: {user.get_role}, Баланс: {user.balance}")

print(student.get_role())
print(teacher.get_role())

student.deposit(60)
student.withdraw(24)

print("Student balance:", student.balance)

teacher.deposit(360)
print("Teacher balance:", teacher.balance)