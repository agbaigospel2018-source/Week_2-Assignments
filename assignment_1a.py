import random
import string

while True:
    try:
        number_of_passwords = int(input("How many passwords do you want to generate: "))
        break
    except ValueError:
        print("Please enter a number in figures.")
        
while True:
    try:
        length_of_passwords = int(input("How many characters should your password have: "))
        break
    except ValueError:
        print("Please enter a number in figures.")
    
characters = string.ascii_letters + string.digits + string.punctuation

for i in range(number_of_passwords):
    password = " "
    for j in range(length_of_passwords):
        password += random.choice(characters)
        
    print(f"Password {i + 1}: {password}")
