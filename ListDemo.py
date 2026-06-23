"""Features of List Data Type in Python"""

#A List is one of the most commonly used data structures in Python. It is used to store multiple items in a single variable.
#Ordered - Lists maintain the order of elements as they are inserted.

fruits = ["apple", "banana", "orange"]
print(fruits)
# Output: ['apple', 'banana', 'orange']
"""---------------------------------------"""
# Mutable (Can Be Modified) - You can add, remove, or change elements after the list is created.
fruits = ["apple", "banana", "orange"]
fruits[1] = "mango"
print(fruits)

# Output: ['apple', 'mango', 'orange']
"""----------------------------------------"""
# 3. Allows Duplicate Values - Lists can contain multiple identical elements.

numbers = [10, 20, 20, 30, 10]
print(numbers)

# Output: [10, 20, 20, 30, 10]
"""----------------------------------------"""
#4. Can Store Different Data Types - A single list can contain different types of values.

data = ["Priyanka", 25, True, 99.5]

print(data)

# Output: ['Priyanka', 25, True, 99.5]
"""-----------------------------------------"""
#5. Indexed- Each element has an index starting from 0.

fruits = ["apple", "banana", "orange"]

print(fruits[0])   # apple
print(fruits[2])   # orange

"""--------------------------------------------"""
#6. Supports Negative Indexing - Negative indexes access elements from the end.

fruits = ["apple", "banana", "orange"]

print(fruits[-1])  # orange
print(fruits[-2])  # banana
"""----------------------------------------------"""
#7. Supports Slicing -You can extract a portion of a list.

numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])
print(numbers[-2:-1])

# Output: [20, 30, 40]
"""-------------------------------------"""
#8. Dynamic Size -Lists automatically grow or shrink as elements are added or removed.

numbers = [1, 2, 3]

numbers.append(4)
numbers.append(5)

print(numbers)

# Output: [1, 2, 3, 4, 5]
"""-------------------------------------"""

# Rich Built-in Methods-Lists provide many useful methods.

numbers = [3, 1, 5, 2]

numbers.append(10)   # Add item
numbers.remove(1)    # Remove item
numbers.sort()       # Sort list

print(numbers)

# Output: [2, 3, 5, 10]

"""| Method      | Purpose                       |
| ----------- | ----------------------------- |
| `append()`  | Add item at end               |
| `insert()`  | Add item at specific position |
| `remove()`  | Remove specific value         |
| `pop()`     | Remove item by index          |
| `sort()`    | Sort the list                 |
| `reverse()` | Reverse the list              |
| `clear()`   | Remove all elements           |
| `count()`   | Count occurrences             |
| `index()`   | Find position of value        |
| `extend()`  | Add another list              |
"""