"""Python String Data Type"""
 
# 1. Creating Strings
name = "Priyanka"
city = 'Hassan'

print("1. Creating Strings")
print(name)
print(city)
print("-" * 40)

# 2. Check Data Type
name = "Python"
print("2. Data Type")
print(type(name))
print("-" * 40)

# 3. String Concatenation
first_name = "Priyanka"
last_name = "Raju"
full_name = first_name + " " + last_name

print("3. Concatenation")
print(full_name)
print("-" * 40)

# 4. String Repetition
word = "Hi "
print("4. Repetition")
print(word * 3)
print("-" * 40)

# 5. Access Characters (Indexing)
language = "Python"

print("5. Indexing")
print(language[0])
print(language[1])
print(language[-1])
print("-" * 40)

# 6. String Slicing
print("6. Slicing")
print(language[0:3])
print(language[2:5])
print(language[:4])
print(language[3:])
print("-" * 40)

# 7. String Length
message = "FastAPI"

print("7. Length")
print(len(message))
print("-" * 40)

# 8. Convert Case
text = "Python Learning"

print("8. Case Conversion")
print(text.upper())
print(text.lower())
print("-" * 40)

# 9. Replace Text
text = "I love Java"
new_text = text.replace("Java", "Python")

print("9. Replace")
print(new_text)
print("-" * 40)

# 10. Check if String Contains Text
message = "Learning FastAPI"

print("10. Contains")
print("FastAPI" in message)
print("Java" in message)
print("-" * 40)

# 11. Split String
fruits = "apple,mango,banana"
fruit_list = fruits.split(",")

print("11. Split")
print(fruit_list)
print("-" * 40)

# 12. String Formatting (f-string)
name = "Priyanka"
age = 30

print("12. f-string")
print(f"My name is {name} and I am {age} years old.")
print("-" * 40)