# Assignments - 2

# 1. Store a message in a variable and print it in uppercase, lowercase, and title case
message = "hello world, this is python programming"
print(message.upper())
print(message.lower())
print(message.title())

print()

# 2. Store a person's name and print a welcome message
name = "Alice"
print(f"Hello {name}, welcome to Python programming!")

print()

# 3. Store a word and print first char, last char, and length
word = "Python"
print(word[0])
print(word[-1])
print(len(word))

print()

# 4. Print a favorite quote with quotation marks
quote = 'Mahatma Gandhi once said, "Be the change that you wish to see in the world."'
print(quote)

print()

# 5. Store two strings and print them joined with a space
str1 = "Hello"
str2 = "World"
print(str1 + " " + str2)

print()

# 6. Store a sentence and check if it contains the word "Python"
sentence = "I love Python programming"
print("Python" in sentence)

print()

# 7. Ask the user their name and greet them
name = input("Enter your name: ")
print(f"Hello {name}, how are you today?")

print()

# 8. Ask the user their age and print it
age = input("Enter your age: ")
print(f"You are {age} years old.")

print()

# 9. Ask the user for two numbers and print sum, difference, product, quotient
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Quotient:", num1 / num2)

print()

# 10. Ask the user for a sentence and print it reversed
sentence = input("Enter a sentence: ")
print(sentence[::-1])

print()

# 11. Ask the user for their favorite color and print a message
color = input("Enter your favorite color: ")
print(f"Wow! {color} is a beautiful color!")

print()

# 12. Ask the user for a number and print True if greater than 50, else False
number = float(input("Enter a number: "))
print(number > 50)

print()

# 13. Ask the user for a number and print True if even, else False
number = int(input("Enter a number: "))
print(number % 2 == 0)

print()

# 14. Ask the user for their age and check if eligible to vote (age >= 18)
age = int(input("Enter your age: "))
print(age >= 18)

print()

# 15. Ask the user for two numbers and print True if first is greater than second
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print(num1 > num2)

print()

# 16. Ask the user for a word and check if its length is more than 5 characters
word = input("Enter a word: ")
print(len(word) > 5)

print()

# 17. Ask the user for a password and validate it
password = input("Enter a password: ")
print(len(password) >= 8 and ("@" in password or "#" in password))
