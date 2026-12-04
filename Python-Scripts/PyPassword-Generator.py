letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
import random
print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))
#password list
bundle_for_password = []

#loop through each input and grab random characters
for letter in range(nr_letters):
    bundle_for_password.append(random.choice(letters))

for symbol in range(nr_symbols):
    bundle_for_password.append(random.choice(symbols))

for number in range(nr_numbers):
    bundle_for_password.append(random.choice(numbers))

#shuffle the list so the pattern is completely random
random.shuffle(bundle_for_password)
password = "".join(bundle_for_password)
print(f"Your Password is: {password}")