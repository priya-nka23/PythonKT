
# =========================================
# FILE HANDLING IN PYTHON
# =========================================

# File handling is used to store data permanently in a file
# Python provides built-in functions like:
# open(), read(), write(), append(), close()

# =========================================
# 1. WRITE MODE ("w") - Creates or overwrites file
# =========================================

file = open("sample.txt", "w")

file.write("Hello, this is file handling in Python.\n")
file.write("We are learning write mode.\n")

file.close()  # Always close file after use

print("File written successfully")


# =========================================
# 2. READ MODE ("r") - Reads file content
# =========================================

file = open("sample.txt", "r")

content = file.read()   # reads entire file

print("\n--- File Content ---")
print(content)

file.close()


# =========================================
# 3. APPEND MODE ("a") - Adds new content without deleting old data
# =========================================

file = open("sample.txt", "a")

file.write("This line is added using append mode.\n")

file.close()

print("Data appended successfully")


# =========================================
# 4. READ LINE BY LINE
# =========================================

file = open("sample.txt", "r")

print("\n--- Reading Line by Line ---")

for line in file:
    print(line.strip())  # removes extra newline

file.close()


# =========================================
# BEST PRACTICE (with "with" statement)
# =========================================

# Automatically closes file (recommended way)

with open("sample.txt", "r") as file:
    print("\n--- Using 'with' statement ---")
    print(file.read())