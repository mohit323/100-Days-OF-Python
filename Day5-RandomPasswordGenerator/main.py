import random


alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
    'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
    'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
    'U', 'V', 'W', 'X', 'Y', 'Z'
]

special_characters = [
    '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
    '-', '_', '+', '=', '[', ']', '{', '}', '|', '\\',
    ':', ';', '"', "'", '<', '>', ',', '.', '?', '/',
    '~', '`'
]

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
password_list = []
print("Welcome to the password generator")

no_of_alpha = int(input("enter the no of alphabets u want in your password: "))
no_of_special = int(input("enter the no of special characters u want in your password: "))
no_of_num = int(input("enter the no of numbers u want in your password: "))


for i in range (0 , no_of_alpha):
    password_list.append(random.choice(alphabets))
for i in range (0 , no_of_special):
    password_list.append(random.choice(special_characters)) 
for i in range (0 , no_of_num):
    password_list.append(random.choice(numbers))

random.shuffle(password_list)

password = "".join(password_list)

print(password)