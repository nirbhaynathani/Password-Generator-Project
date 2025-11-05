import random # imported random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))
# password = ""
# for char in range(0,nr_letters):
#      password+=random.choice(letters) # we use this += to join things in previous string
# for char in range(0,nr_symbols):
#      password+=random.choice(symbols)
# for char in range(0,nr_numbers):
#      password+=random.choice(numbers)
# print(password)
#
#
# password_list = []
# for char in range(0,nr_letters):
#     password_list+=random.choice(letters) # we use this += to join things in previous string
# for char in range(0,nr_symbols):
#     password_list+=random.choice(symbols)
# for char in range(0,nr_numbers):
#     password_list+=random.choice(numbers)
# random.shuffle(password_list)
# password = "".join(password_list)
# print(password)






# we use this += to add things in previous value
# but for strings it joins them for int it adds them
# But range() only works with integers, not strings.
# input() always returns a string, no matter what you type.
# random.choice() works with any sequence type in Python:
# Strings (because strings are sequences of characters)
#
# Lists
#
# Tuples
# But random.shuffle() is different:
#
# It only works on lists, because it modifies the sequence in place (reorders the list).
#
# Strings are immutable (cannot be changed in place), so shuffle can’t work on them




# Important: random.shuffle works only on a list, not on a string.




# .join() takes all the string elements inside a list (or any iterable)
# and merges them into one single string, with the separator you choose in between.
# .join() works with list only which means it merges the list into strings
password_list = []
for char in range(0,nr_letters):
    password_list+=random.choice(letters)
for char in range(0,nr_symbols):
    password_list+=random.choice(symbols)
for char in range(0,nr_numbers):
    password_list+=random.choice(numbers)
(random.shuffle(password_list))
password = "".join(password_list)
print(password)


