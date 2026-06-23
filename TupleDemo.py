"""Features of Tuple Data Type in Python"""

# Tuple is a collection data type used to store multiple items in a single variable. It is similar to a list, but the key difference is that tuples are immutable (cannot be changed after creation).

#1. Ordered-Tuples maintain the order of elements.

fruits = ("apple", "banana", "orange")
print(fruits)

# Output: ('apple', 'banana', 'orange')
"""-------------------------------------------------------------"""
#2. Immutable (Cannot Be Modified)-Once a tuple is created, its elements cannot be changed, added, or removed.

fruits = ("apple", "banana", "orange")

#fruits[1] = "mango"   # Error

print(fruits)

#Output:TypeError: 'tuple' object does not support item assignment

"""--------------------------------------------"""

#3. Allows Duplicate Values-Tuples can contain duplicate elements.

numbers = (10, 20, 20, 30, 10)

print(numbers)

# Output: (10, 20, 20, 30, 10)
"""--------------------------------------------"""
#4. Can Store Different Data Types - A tuple can hold multiple data types.

data = ("Priyanka", 25, True, 99.5)

print(data)

# Output: ('Priyanka', 25, True, 99.5)
"""---------------------------------------------"""
#5. Indexed - Each element has an index starting from 0.

fruits = ("apple", "banana", "orange")

print(fruits[0])  # apple
print(fruits[2])  # orange
"""---------------------------------------------"""
#6. Supports Negative Indexing -Access elements from the end using negative indexes.

fruits = ("apple", "banana", "orange")

print(fruits[-1])  # orange
print(fruits[-2])  # banana
"""-------------------------------------------"""
#7. Supports Slicing-Extract a portion of a tuple.

numbers = (10, 20, 30, 40, 50)
print(numbers[1:4])

# Output: (20, 30, 40)

"""-----------------------------------------"""
#8. Faster Than Lists -Since tuples are immutable, Python can optimize them, making them slightly faster and more memory-efficient than lists.

coordinates = (10, 20)

print(coordinates)

#9. Supports Nested Tuples - A tuple can contain other tuples.

student = (
    ("Priyanka", 101),
    ("Rahul", 102)
)

print(student[1][0])

# Output: Rahul
"""------------------------------------------------"""
#10. Can Be Used as Dictionary Keys - Because tuples are immutable, they can be used as dictionary keys.

locations = {
    (12.97, 77.59): "Bangalore",
    (28.61, 77.20): "Delhi"
}

print(locations[(12.97, 77.59)])

# When to Use Tuple 
#1. Fixed Data (Should NOT Change) - Use tuple when values are constant and meaningful.
#2. Database Records / Read-only Data - Example: Student record fetched from DB.
#3.Data Integrity / Security Use - Example: Bank account info snapshot.

