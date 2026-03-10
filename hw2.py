class User:
    def __init__(self, email):
        self.email = email
        self.is_active = True
        self.__password = None

    def set_password(self, new_password):
        if not self.is_active:
            print("Смена пароля невозможна!")
            return
        if len(new_password) < 8:
            print("В пароле должно быть минимум 8 символов!")
            return
        self.__password = new_password
        print("Пароль успешно сохранён!")

    def check_password(self, password):
        return self.__password == password

    def deactivate(self):
        self.is_active = False


user = User("taty@gmail.com")

user.set_password("595")
user.set_password("15052004")
print(user.check_password("15052004"))

user.deactivate()
user.set_password("newpassword")



from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CardPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Оплата картой на сумму {amount} сом.")

class CryptoPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Оплата криптовалютой на сумму {amount} сом.")

class CashPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Оплата наличными на сумму {amount} сом.")

def process_payment(payment_method: PaymentMethod, amount):
    payment_method.pay(amount)


card = CardPayment()
crypto = CryptoPayment()
cash = CashPayment()

process_payment(card, 1000)
process_payment(crypto, 2500)
process_payment(cash, 500)