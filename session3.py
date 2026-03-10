# from abc import Payment

# class CardPayment(Payment):
#     def pay(self, amount):
#         print("Card payment", {amount})

# class CryptaPayment(Payment):
#     def pay(self, amount):
#         print("Crypto Payment", {amount})

# def result(payment: Payment):
#     payment.pay(1000)

# result(CardPayment())
# result(CryptaPayment())




from abc import ABC, abstractmethod

class User():
    def __init__(self, id, username, balance=0):
        self.id = id
        self.username = username
        self.__balance = balance 

    @property
    def balance(self):
        return self.__balance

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

    @abstractmethod
    def get_role(self):
        pass
    
class Client(User):
    def get_role(self):
        return "Client"

user = Client(1, "Нур", 500)

print(user.balance)

user.deposit(50)
print(user.balance)

user.withdraw(55)
print(user.balance)



class Customer(User):
    def get_role(self):
        return"customer"
    
class Admin(User):
    def get_role(self):
        return"admin"
    
class Courier(User):
    def get_role(self):
        return"courier"
    
def print_user_info(user: User):
    print("Username:", user.username)
    print("Role:", user.get_role())
    print()

customer = Customer(1, "Nur", 500)
admin = Admin(2, "Lili", 300)
courier = Courier(3, "Toto", 900)

print_user_info(customer)
print_user_info(admin)
print_user_info(courier)