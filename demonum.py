# =============================================================================

#NumPy (Numerical Python) is a powerful Python library used for numerical computing and working with arrays.
 #It provides a high-performance multi-dimensional array object called ndarray, which is much faster and more efficient than Python lists.
 #Why NumPy is Used?

#Python lists are slow for large data.
#NumPy solves this by:

#Using optimized C-based operations
#Supporting vectorized computations (no loops needed)
#Handling large datasets efficiently
# =============================================================================
#Features of Numpy
#--->1. Fast Multi-Dimensional Arrays - NumPy provides ndarray (N-dimensional array)

import numpy as np

arr = np.array([1, 2, 3, 4])
print(arr)
"""--------------------------"""
# ----> 2. Faster than Python Lists- Operations are vectorized (no explicit loops)
arr = np.array([1, 2, 3])
print(arr * 2)   # multiplies each element

"""=========================="""
#--->3. Supports Multi-Dimensional Data - Like matrices (2D, 3D, etc.)
matrix = np.array([[1, 2], [3, 4]])
print(matrix)
"""==========================="""

#4. Mathematical Operations Built-in - No need for loops

arr = np.array([10, 20, 30])

print(np.mean(arr))
print(np.sum(arr))
print(np.max(arr))

"""============================="""
#5. Broadcasting Support - Automatic operation on different shapes

arr = np.array([1, 2, 3])
print(arr + 10)

"""==============================="""
#6. Memory Efficient - Uses less memory compared to Python lists

#7. Rich Mathematical Functions - Includes: Linear algebra ,Statistics,Trigonometry

#8. Indexing & Slicing Support
arr = np.array([10, 20, 30, 40])

print(arr[1:3])
"""==============================="""
#9. Integration with Other Librariesv - Works with: Pandas,TensorFlow,Scikit-learn,PyTorch

#Real-World Use Cases of NumPy
#1. Data Science & Machine Learning
# used for model input data
features = np.array([[1.2, 3.4], [5.6, 7.8]])

#used in - > AI models , Prediction systems
# 2. Image Processing - Images are stored as arrays

image = np.array([[255, 0], [0, 255]])

#Used in -> Face recognition , Computer vision
# 3. Financial Analysis
prices = np.array([100, 102, 105, 110])
print(np.mean(prices))
#4. Scientific Computing

#Used in: -Physics simulations , Engineering calculations

"""======================================"""
def section(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def show(label, value):
    print(f"  {label:<35} → {value}")


# =============================================================================
# 1. CREATING ARRAYS
# =============================================================================
section("1. CREATING ARRAYS")

# np.array() — convert a Python list into a NumPy array
a = np.array([10, 20, 30, 40, 50])
show("np.array([10,20,30,40,50])", a)

# np.zeros() — array filled with 0.0  (useful to initialise before filling)
show("np.zeros((2, 3))", np.zeros((2, 3)))

# np.ones() — array filled with 1.0
show("np.ones((2, 3))", np.ones((2, 3)))

# np.full() — fill every element with a given value
show("np.full((2, 3), 7)", np.full((2, 3), 7))

# np.eye() — identity matrix (1s on diagonal, 0s elsewhere)
show("np.eye(3)", np.eye(3))

# np.arange(start, stop, step) — like Python range() but returns an array
show("np.arange(0, 10, 2)", np.arange(0, 10, 2))

# np.linspace(start, stop, num) — evenly spaced values between two numbers
show("np.linspace(0, 1, 5)", np.linspace(0, 1, 5))

# np.random.rand() — random floats in [0, 1)
np.random.seed(42)                          # seed → same result every run
show("np.random.rand(3)", np.random.rand(3))

# np.random.randint(low, high, size) — random integers
show("np.random.randint(1,10,(2,3))", np.random.randint(1, 10, (2, 3)))


# =============================================================================
# 2. ARRAY PROPERTIES
# =============================================================================
section("2. ARRAY PROPERTIES")

m = np.array([[1, 2, 3],
              [4, 5, 6]])

# .shape  — tuple of (rows, columns)  — most important property
show("m.shape", m.shape)

# .ndim   — number of dimensions (1D, 2D, 3D …)
show("m.ndim", m.ndim)

# .size   — total number of elements
show("m.size", m.size)

# .dtype  — data type of elements (int64, float64, etc.)
show("m.dtype", m.dtype)

# .itemsize — bytes used per element
show("m.itemsize (bytes per element)", m.itemsize)


# =============================================================================
# 3. INDEXING & SLICING
# =============================================================================
section("3. INDEXING & SLICING")

a = np.array([10, 20, 30, 40, 50])

# Positive index — 0-based from left
show("a[0]  (first element)", a[0])

# Negative index — counts from the right
show("a[-1] (last element)", a[-1])

# Slicing [start:stop]  — stop is EXCLUSIVE
show("a[1:4]", a[1:4])

# Slicing with step [start:stop:step]
show("a[::2] (every 2nd)", a[::2])

# Reverse the array using step -1
show("a[::-1] (reversed)", a[::-1])

print()
# 2D indexing
m = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

show("m[0, 1]  (row 0, col 1)", m[0, 1])
show("m[1, :]  (entire row 1)", m[1, :])
show("m[:, 2]  (entire col 2)", m[:, 2])
show("m[0:2, 1:] (sub-matrix)", m[0:2, 1:])


# =============================================================================
# 4. MODIFYING ARRAYS — reshape, flatten, transpose
# =============================================================================
section("4. RESHAPE / FLATTEN / TRANSPOSE")

a = np.arange(12)            # [0, 1, 2, ... 11]
show("original a", a)

# reshape() — give a new shape WITHOUT copying data; total elements must match
b = a.reshape(3, 4)
show("a.reshape(3, 4)", b)

# reshape with -1 — NumPy figures out that dimension automatically
c = a.reshape(2, -1)         # 2 rows, auto columns = 6
show("a.reshape(2, -1)", c)

# flatten() — always returns a 1D COPY
show("b.flatten()", b.flatten())

# ravel() — returns 1D view (no copy if possible, faster)
show("b.ravel()", b.ravel())

# .T — transpose (rows ↔ columns)
show("b.T (transposed)", b.T)


# =============================================================================
# 5. ELEMENT-WISE ARITHMETIC
# =============================================================================
section("5. ELEMENT-WISE ARITHMETIC")

x = np.array([1, 2, 3, 4])
y = np.array([10, 20, 30, 40])

# Operations apply to every element — no for-loop needed
show("x + y", x + y)
show("x * y", x * y)
show("y / x", y / x)
show("x ** 2 (square)", x ** 2)
show("x + 100 (scalar add)", x + 100)   # broadcasting: 100 added to all

# Math functions — operate element-wise
show("np.sqrt(x)", np.sqrt(x))
show("np.exp(x)", np.exp(x))            # e^x
show("np.log(y)", np.log(y))            # natural log
show("np.abs([-3, 1, -5])", np.abs([-3, 1, -5]))
show("np.sin(np.pi/2)", np.sin(np.pi / 2))


# =============================================================================
# 6. AGGREGATION / STATISTICS
# =============================================================================
section("6. AGGREGATION & STATISTICS")

data = np.array([[4, 7, 2],
                 [1, 9, 5]])

# Without axis → operates on ALL elements
show("np.sum(data)", np.sum(data))
show("np.max(data)", np.max(data))
show("np.min(data)", np.min(data))
show("np.mean(data)", np.mean(data))
show("np.std(data) (std dev)", np.std(data))
show("np.median(data)", np.median(data))

print()
# axis=0 → down the COLUMNS (combine rows)
show("np.sum(data, axis=0) col sums", np.sum(data, axis=0))
show("np.max(data, axis=0) col max", np.max(data, axis=0))

# axis=1 → across the ROWS (combine columns)
show("np.sum(data, axis=1) row sums", np.sum(data, axis=1))
show("np.mean(data, axis=1) row mean", np.mean(data, axis=1))

print()
# argmax / argmin — INDEX of max/min (useful in ML for class predictions)
show("np.argmax(data)", np.argmax(data))          # flat index
show("np.argmax(data, axis=1)", np.argmax(data, axis=1))  # per row


# =============================================================================
# 7. BOOLEAN MASKING & FILTERING
# =============================================================================
section("7. BOOLEAN MASKING & FILTERING")

scores = np.array([45, 82, 67, 91, 55, 78])

# Comparison returns a boolean array
mask = scores > 70
show("scores > 70 (mask)", mask)

# Apply mask to filter the array — keeps only True positions
show("scores[scores > 70]", scores[scores > 70])
show("scores[scores % 2 == 0]", scores[scores % 2 == 0])  # even only

# np.where(condition, value_if_true, value_if_false) — like SQL CASE WHEN
result = np.where(scores >= 70, "PASS", "FAIL")
show("np.where(>=70,'PASS','FAIL')", result)

# np.where with numbers — replace below threshold with 0
show("np.where(>70, score, 0)", np.where(scores > 70, scores, 0))


# =============================================================================
# 8. STACKING & SPLITTING
# =============================================================================
section("8. STACKING & SPLITTING")

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# np.vstack — stack vertically (add rows)
show("np.vstack([a, b])", np.vstack([a, b]))

# np.hstack — stack horizontally (add columns)
show("np.hstack([a, b])", np.hstack([a, b]))

# np.concatenate — general purpose along any axis
m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])
show("concat axis=0 (rows)", np.concatenate([m1, m2], axis=0))
show("concat axis=1 (cols)", np.concatenate([m1, m2], axis=1))

# np.split — split into equal parts
arr = np.arange(12)
parts = np.split(arr, 3)     # 3 equal parts
show("np.split(arr, 3)[0]", parts[0])
show("np.split(arr, 3)[1]", parts[1])


# =============================================================================
# 9. LINEAR ALGEBRA
# =============================================================================
section("9. LINEAR ALGEBRA")

A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

# np.dot / @ — matrix multiplication (NOT element-wise)
show("A @ B (matrix multiply)", A @ B)
show("np.dot(A, B)", np.dot(A, B))

# Element-wise vs matrix multiply comparison
show("A * B (element-wise)", A * B)   # completely different result!

# np.linalg.det — determinant of a matrix
show("np.linalg.det(A)", round(np.linalg.det(A), 4))

# np.linalg.inv — inverse of a matrix  (A × inv(A) = identity)
show("np.linalg.inv(A)", np.linalg.inv(A))

# np.linalg.norm — magnitude (length) of a vector — used in cosine similarity
v = np.array([3, 4])
show("np.linalg.norm([3,4])", np.linalg.norm(v))   # = 5.0 (Pythagorean)

# Cosine similarity — key operation in RAG / vector search
def cosine_similarity(a, b):
    # dot product divided by product of magnitudes
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

u = np.array([1, 0, 1])
w = np.array([1, 1, 0])
show("cosine_sim([1,0,1],[1,1,0])", round(cosine_similarity(u, w), 4))


# =============================================================================
# 10. SORTING & SEARCHING
# =============================================================================
section("10. SORTING & SEARCHING")

arr = np.array([42, 7, 19, 3, 88, 55])

# np.sort — returns a sorted COPY
show("np.sort(arr)", np.sort(arr))

# np.argsort — returns indices that WOULD sort the array (used in ranking)
show("np.argsort(arr)", np.argsort(arr))

# Descending sort using flip
show("descending sort", np.flip(np.sort(arr)))

# np.searchsorted — binary search index for inserting a value
sorted_arr = np.sort(arr)
show("searchsorted for 20", np.searchsorted(sorted_arr, 20))

# np.unique — unique values (also useful for deduplication)
data = np.array([3, 1, 4, 1, 5, 9, 2, 6, 5, 3])
show("np.unique(data)", np.unique(data))

# np.unique with counts
vals, counts = np.unique(data, return_counts=True)
show("unique vals", vals)
show("their counts", counts)


# =============================================================================
# 11. TYPE CASTING & COPY vs VIEW
# =============================================================================
section("11. TYPE CASTING & COPY vs VIEW")

a = np.array([1.7, 2.9, 3.1])

# .astype() — convert dtype
show("a as int", a.astype(int))      # truncates, does NOT round
show("a as float32", a.astype(np.float32))

# IMPORTANT: View vs Copy
original = np.array([10, 20, 30, 40])

view = original[1:3]         # slice → VIEW (shares memory)
view[0] = 999                # modifying view CHANGES original!
show("original after view edit", original)

copy = original[1:3].copy()  # .copy() → independent copy
copy[0] = 0                  # does NOT affect original
show("original after copy edit", original)

# Always use .copy() when you want to modify without affecting the source


# =============================================================================
# 12. PRACTICAL EXAMPLE — Normalisation (used in ML preprocessing)
# =============================================================================
section("12. PRACTICAL: NORMALISATION (ML preprocessing)")

sales = np.array([200.0, 450.0, 1200.0, 85.0, 630.0])
show("raw sales", sales)

# Min-Max normalisation → scales values to [0, 1]
# Formula: (x - min) / (max - min)
min_max = (sales - sales.min()) / (sales.max() - sales.min())
show("min-max normalised", min_max.round(3))

# Z-score standardisation → mean=0, std=1
# Formula: (x - mean) / std
z_score = (sales - sales.mean()) / sales.std()
show("z-score normalised", z_score.round(3))

# Clip — cap values within a range (remove outliers)
show("clipped [100, 600]", np.clip(sales, 100, 600))


# =============================================================================
# 13. BROADCASTING — operating on different-shaped arrays
# =============================================================================
section("13. BROADCASTING")

# Broadcasting: NumPy stretches smaller arrays to match larger ones

prices  = np.array([[100, 200, 300],   # 3 products
                    [400, 500, 600]])   # 3 more products

# Apply a different discount to each COLUMN (product-wise)
discounts = np.array([0.10, 0.20, 0.30])   # shape (3,) broadcasts over (2,3)
discounted = prices * (1 - discounts)
show("prices", prices)
show("discounts", discounts)
show("after discount (broadcast)", discounted)

# Add a bonus to each ROW using column vector
bonus = np.array([[50],   # shape (2,1) broadcasts over (2,3)
                  [100]])
show("after bonus (broadcast)", prices + bonus)


print("\n" + "=" * 60)
print("  ALL DONE — NumPy demo complete!")
print("=" * 60 + "\n")