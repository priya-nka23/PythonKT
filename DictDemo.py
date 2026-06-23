"""Features of Dictionary (dict) Data Type in Python"""

#A dictionary is a collection used to store data in key–value pairs.
#{key: value}
 
#1. Key–Value Pair Structure - Each item has a key and a value.

student = {
    "name": "Aman",
    "age": 25
}
# Key = "name", Value = "Priyanka"
"""------------------------------------------------"""
#2. Unordered  -Dictionaries do not rely on index positions like lists.

data = {"a": 1, "b": 2, "c": 3}

#3. Mutable (Can Be Changed) -You can update, add, or remove items.

student = {"name": "tejas"}

student["age"] = 25   # add
student["name"] = "Pooja"  # update

print(student)

"""----------------------------------------------"""
#4. Keys Must Be Unique - Duplicate keys are not allowed.

data = {"a": 1, "a": 2}
print(data)
"""---------------------------"""
#5. Keys Must Be Immutable

#Valid keys: string , number , tuple
#Invalid keys: list , dictionary
"""--------------------------------"""
#6. Fast Lookup (O(1) Average Time) - Dictionaries use hashing → very fast retrieval.

student = {"name": "Aman", "age": 25}

print(student["name"])
"""------------------------------"""
#7. Dynamic (Can Grow or Shrink) - You can add/remove items anytime.

data = {}

data["city"] = "Bangalore"
data["country"] = "India"

print(data)

"""-------------------------------"""
#8. Supports Nested Dictionaries - Dictionary inside dictionary.

student = {
    "name": "Priyanka",
    "marks": {
        "math": 90,
        "science": 95
    }
}

print(student["marks"]["science"])
"""----------------------------"""

#Real-World Use Cases of Dictionary
#1. User Profile (Most Common Use Case)
user = {
    "username": "priyanka123",
    "email": "priyanka@gmail.com",
    "age": 25
}

#Instagram profile , Facebook profile ,E-commerce login system , shoppingCart , API response , School ERP system etc
#2. Product Catalog (E-commerce)
product = {
    "id": 101,
    "name": "Mobile",
    "price": 25000,
    "brand": "Samsung"
}

#3. Student Marks System
marks = {
    "math": 90,
    "science": 95,
    "english": 88
}


#Here are built-in Dictionary methods in Python with one simple example each 👇

#1. keys() → returns all keys
student = {"name": "aman", "age": 25}
print(student.keys())

#Output: dict_keys(['name', 'age'])
#2. values() → returns all values
student = {"name": "Aman", "age": 25}

print(student.values())

#Output: dict_values(['Aman', 25])
#3. items() → returns key-value pairs
student = {"name": "aman", "age": 25}

print(student.items())
#Output:dict_items([('name', 'aman'), ('age', 25)])

#4. get() → safe way to access value
student = {"name": "Aman"}

print(student.get("name"))
print(student.get("age"))  # returns None instead of error

#Output: Aman , None


#5. update() → merge or update dictionary
student = {"name": "Priyanka"}
student.update({"age": 25, "city": "Bangalore"})

print(student)

#Output:{'name': 'Priyanka', 'age': 25, 'city': 'Bangalore'}

#6. pop() → removes item by key
student = {"name": "Priyanka", "age": 25}

student.pop("age")

print(student)

#Output:{'name': 'Priyanka'}

#7. popitem() → removes last inserted item
student = {"name": "Priyanka", "age": 25, "city": "Bangalore"}
student.popitem()
print(student)

#Output:{'name': 'Priyanka', 'age': 25}


#8. clear() → removes all items
student = {"name": "Priyanka", "age": 25}
student.clear()
print(student)

#Output:{}

#9. copy() → creates a shallow copy
student = {"name": "Priyanka"}
new_student = student.copy()

print(new_student)

#Output:{'name': 'Priyanka'}

