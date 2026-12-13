import random
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*()_+"
print ("Welcome to the Password Generator!")
n_letters = int(input("How many letters would you like in your password?\n"))
n_symbols = int(input(f"How many symbols would you like?\n"))   
n_numbers = int(input(f"How many numbers would you like?\n"))
password_list = []
for i in range(1, n_letters +1): #1,2,3,4
    char = random.choice(letters)
    password_list += char

for i in range (1, n_symbols +1): #1,2,3,4
    char = random.choice(symbols)
    password_list += char

for i in range (1, n_numbers +1): #1,2,3,4
    char = random.choice(numbers)
    password_list += char

print(f"Your password is: {password_list}") #simple password list
random.shuffle(password_list)#hard password list
print(f"Your password is: {password_list}")

password = ""
for i in password_list:
    password += i
print(f"Your password is: {password}")