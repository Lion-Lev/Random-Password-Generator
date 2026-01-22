# login = input("input login: ")
# print("your login:", login)
import random

code_characters = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()"
password = ""

password_length = int(input("Enter password length: "))

for i in range(password_length):
    password += random.choice(code_characters)
print("your password:", password)

#todo add special characters option