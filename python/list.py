# ==================== LISTS ====================

# Creating Lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

print("Original fruits:", fruits)

# 🔧 LIST METHODS
# Adding elements
fruits.append("orange")           # Add at end
fruits.insert(1, "mango")         # Add at specific position
fruits.extend(["grape", "kiwi"])  # Add multiple

print("After adding:", fruits)

# Removing elements
fruits.remove("banana")           # Remove specific element
popped = fruits.pop()             # Remove last element
popped_index = fruits.pop(1)      # Remove at index

print("After removing:", fruits)
print("Popped elements:", popped, popped_index)

# 🔍 ACCESSING ELEMENTS
print("First fruit:", fruits[0])           # Indexing
print("Last fruit:", fruits[-1])           # Negative indexing
print("Slice:", fruits[1:3])               # Slicing

# 📊 LIST OPERATIONS
# Length & Checking
print("Length:", len(fruits))
print("Is apple in fruits?", "apple" in fruits)

# Sorting
numbers = [5, 2, 8, 1, 9]
numbers.sort()                    # Ascending
print("Sorted ascending:", numbers)

numbers.sort(reverse=True)        # Descending  
print("Sorted descending:", numbers)

# Reversing
fruits.reverse()
print("Reversed:", fruits)

# Counting
count_apple = fruits.count("apple")
print("Apple count:", count_apple)

# Finding index
index = fruits.index("apple")
print("Apple index:", index)

# # 🔄 LIST ITERATION
print("\n--- Iterating through list ---")
for fruit in fruits:
    print(f"I like {fruit}")

for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")