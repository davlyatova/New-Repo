class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_info(self):
        return f"Name: {self.name}, Salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def get_info(self):
        return f"Name: {self.name}, Salary: {self.salary}, Department: {self.department}"


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def get_info(self):
        return f"Name: {self.name}, Salary: {self.salary}, Language: {self.programming_language}"

m = Manager("Bek", 8000, "Sales")
d = Developer("Nur", 7000, "Python")

print(m.get_info())
print(d.get_info())