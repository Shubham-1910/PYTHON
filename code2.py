# class Student:
#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade

#     def get_info(self):
#         return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}"
    
# # Example usage:
# student1 = Student("Alice", 20, "A")
# print(student1.get_info())  # Output: Name: Alice, Age: 20, Grade: A



# class Student:
#     college_name = "ABC College"
#     pi = 3.14

#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade
#         self.pi = 3.0

# std1 = Student("Alice", 20, "A")
# print(std1.name)
# print(Student.college_name)
# print(std1.pi)


# class store:
#     store_name = "ABC Store"
#     location = "Downtown"

#     def __init__(self, item_name, price):
#         self.item_name = item_name
#         self.price = price

#     @staticmethod
#     def store_info(item_name, price):
#         discount = price - (price * 0.1)
#         return f"Item: {item_name}, Original Price: {price}, Discounted Price: {discount}"
# # Example usage:
# item1 = store("Laptop", 1000)
# item2 = store("Phone", 500)

# print(item1.store_info(item1.item_name, item1.price))
# print(item2.store_info(item2.item_name, item2.price))





#  q1 Create a class with attributes account_number, owner_name, balance and methods deposit, withdraw, check_balance
# class BankAccount:
#     def __init__(self, account_number, owner_name, balance):
#         self.account_number = account_number
#         self.owner_name = owner_name
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         return f"Deposited {amount}. New balance: {self.balance}"

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             return f"Withdrew {amount}. New balance: {self.balance}"
#         else:
#             return "Insufficient funds."

#     def check_balance(self):
#         return f"Current balance: {self.balance}"
# # Example usage:
# account1 = BankAccount("123456", "John Doe", 1000)
# print(account1.deposit(500))        # Output: Deposited 500. New balance: 1500
# print(account1.withdraw(200))       # Output: Withdrew 200. New balance: 1300
# print(account1.check_balance())     # Output: Current balance: 1300


