"""Features of Set Data Type in Python"""

#A Set in Python is an unordered collection of unique elements. It is mainly used when we want to store non-duplicate values and perform fast membership operations.

# Key Features of Set
#1. Unordered Collection - Sets do not maintain insertion order.

data = {10, 20, 30, 40}
print(data)

# Output order may vary each time.
"""-----------------------------"""
#2. No Duplicate Elements Allowed - Sets automatically remove duplicates.

numbers = {10, 20, 20, 30, 10}
print(numbers)

#Output: - {10, 20, 30}
"""----------------------------"""
#3. Mutable (But Elements Must Be Immutable) - You can add/remove items, but elements inside must be immutable.

data = {1, 2, 3}
data.add(4)
data.remove(2)

print(data)
"""------------------------"""
#4. Cannot Access by Index - No indexing or slicing is allowed.

data = {10, 20, 30}

# print(data[0])  ❌ Error
"""-------------------------"""
#5. Fast Membership Testing (Very Important) - Sets use hashing → very fast in operation.

data = {10, 20, 30, 40}
print(20 in data)

#Output: True
"""--------------------------"""

#6. Stores Only Immutable Elements

#Allowed: numbers , strings , tuples
#Not allowed: list , dictionary

# valid
data = {1, "hello", (1, 2)}

# invalid
# data = { [1,2] } ❌

"""-----------------------------"""
#7. Dynamic (Can Grow or Shrink) - You can add or remove elements anytime.

data = {1, 2, 3}

data.add(4)
data.discard(1)

print(data)

"""-------------------------------"""
#8. Supports Mathematical Set Operations - Very powerful feature.

#Union
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)

#Intersection
print(a & b)

#Difference
print(a - b)

"""--------------------------------"""
#9. Removes Duplicates Automatically - Very useful for cleaning data.

data = [1, 2, 2, 3, 3, 3]

unique = set(data)

print(unique)
"""---------------------------------"""
#10. No Guarantee of Order but Efficient

#Sets prioritize performance over order.

#Real-World Use Cases of Set
#1. Removing Duplicate Data
emails = ["a@gmail.com", "b@gmail.com", "a@gmail.com"]
unique_emails = set(emails)
print(unique_emails)

# Used in: Data cleaning , Analytics
#2. Finding Unique Visitors (Web Apps)
visitors = {"user1", "user2", "user1", "user3"}
print(visitors)

#3. Checking Common Items (Recommendation Systems)
user1 = {"mobile", "laptop", "earphones"}
user2 = {"mobile", "watch"}
print(user1 & user2)

#. Fast Search Systems
blocked_users = {"u1", "u2", "u3"}
print("u2" in blocked_users)

#5. Tag Systems (Social Media)
post_tags = {"python", "ai", "coding"}


"""Quick Summary
No duplicates
Unordered
Mutable (add/remove allowed)
No indexing
Fast lookup
Supports set operations"""


"""| Data Structure / Concept  | Key Idea                         | Time Complexity (Common Ops)        | Python Implementation | Real-World Use Case                   |
| ------------------------- | -------------------------------- | ----------------------------------- | --------------------- | ------------------------------------- |
| **List (Array)**          | Ordered, mutable collection      | Access: O(1), Insert/Delete: O(n)   | `[]`                  | Storing user data, processing records |
| **Tuple**                 | Ordered, immutable collection    | Access: O(1)                        | `()`                  | Fixed data like coordinates, config   |
| **Set**                   | Unordered unique elements        | Lookup: O(1)                        | `set()`               | Removing duplicates, fast search      |
| **Dictionary (HashMap)**  | Key-value mapping                | Lookup: O(1)                        | `{}`                  | APIs, JSON data, caching              |
| **String**                | Immutable sequence of characters | O(n) for most ops                   | `" "`                 | Text processing, search, parsing      |
| **Stack (LIFO)**          | Last In First Out                | Push/Pop: O(1)                      | `list`                | Undo/Redo, function calls             |
| **Queue (FIFO)**          | First In First Out               | Enqueue/Dequeue: O(1)               | `deque`               | Task scheduling, messaging            |
| **Linked List**           | Nodes connected via pointers     | Insert/Delete: O(1) (if known node) | Custom class          | Memory-efficient dynamic data         |
| **Tree**                  | Hierarchical structure           | Search: O(log n) (BST)              | Custom class          | File systems, org charts              |
| **Graph**                 | Nodes + edges                    | Varies (BFS/DFS O(V+E))             | dict / adjacency list | Maps, social networks                 |
| **Heap (Priority Queue)** | Min/Max priority structure       | Insert/Delete: O(log n)             | `heapq`               | Scheduling, top-k problems            |
| **Recursion**             | Function calling itself          | Depends on problem                  | function              | Tree traversal, DP                    |
| **Binary Search**         | Divide & conquer search          | O(log n)                            | sorted list           | Fast searching in sorted data         |
| **Sorting Algorithms**    | Ordering data                    | O(n log n) (Merge/Quick)            | built-in `sort()`     | Data analysis, ranking                |"""
