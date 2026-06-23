""" Python Boolean and Operators Example"""

# ============================
# BOOLEAN DATA TYPE
# ============================

print("BOOLEAN DATA TYPE")
print("-" * 40)

# 1. Creating Boolean Variables
is_logged_in = True
is_admin = False

print("1. Creating Boolean Variables")
print(is_logged_in)
print(is_admin)
print("-" * 40)

# 2. Check Data Type
is_active = True

print("2. Data Type")
print(type(is_active))
print("-" * 40)

# 3. Boolean from Comparisons
print("3. Boolean from Comparisons")
print(10 > 5)
print(10 < 5)
print(10 == 10)
print("-" * 40)

# ============================
# OPERATORS
# ============================

# 1. Arithmetic Operators
a = 10
b = 3

print("1. Arithmetic Operators")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Power:", a ** b)
print("-" * 40)

# 2. Comparison Operators
a = 10
b = 20

print("2. Comparison Operators")
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
print("-" * 40)

# 3. Logical Operators

print("3. Logical Operators")

# AND
age = 25
salary = 50000

print("AND Operator")
print(age > 18 and salary > 30000)

# OR
age = 15
has_permission = True

print("OR Operator")
print(age >= 18 or has_permission)

# NOT
is_logged_in = True

print("NOT Operator")
print(not is_logged_in)

print("-" * 40)

# 4. Assignment Operators

print("4. Assignment Operators")

x = 10

x += 5
print(x)

x -= 3
print(x)

x *= 2
print(x)

print("-" * 40)

# 5. Membership Operators

print("5. Membership Operators")

fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
print("orange" in fruits)

print("-" * 40)

# 6. Identity Operators

print("6. Identity Operators")

a = [1, 2, 3]
b = a

print(a is b)
print(a is not b)

print("-" * 40)
