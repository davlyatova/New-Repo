# #обычный метод
# class User:
#     def __init__(self, name):
#         self.name = name

#     def hello(self):
#         print(f"hi, {self.name}")

# u1 = User("Bob")
# u1.hello()

# #класс метод
# class User:
#     user_count = 0

#     def __init__(self,name):
#         self.name = name
#         User.users_count += 1

#         @classmethod
#         def get_users_count(cls):
#             return cls.user_count
        
# u1 = User("A")
# u2 = User("B")

# print(User.get_user_count())

# # статичный метод
# class MathUtils:
#     @staticmethod
#     def add(a, b):
#         print(a + b)

# obj = MathUtils()
# obj.add(2, 3)

# # магический метод
# class User:
#     def __init__(self, name):
#         self.name = name

#     def __str__(self):
#         return f" User: {self.name}"
    
# user = User("Bob")
# print(user)

class Product:
    product_count = 0 
    def __init__(self, name, price, quantiti):
        self.name = name
        self.price = price
        self.quantiti = quantiti 
        Product.product_count += 0 

    def total_price(self):
        return self.price * self.quantiti 
    
    def info(self):
        return (f"Product: {self.name}")
    
    @classmethod
    def get_count(cls):
        return cls.product_count
    
    @staticmethod
    def is_valid_name(name):
        if len(name) > 2:
            return True
        else:
            return False
        
    def __str__(self):
        return f"Product({self.name})"
    
p1 = Product("Laptop", 1000, 2)
p2 = Product("Phone", 500, 3)

print(p1.info())

print(Product.get_count())

print(Product.is_valid_name("TV"))

print(p1)
