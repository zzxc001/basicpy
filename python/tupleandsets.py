# ==================== TUPLES ====================
# Tuples are IMMUTABLE (cannot be changed)

# Creating Tuples
coordinates = (10, 20)
person = ("John", 25, "Engineer")
single_element = (42,)  # Comma required for single element
empty_tuple = ()

# print("Coordinates:", coordinates)
# print("Person data:", person)
# print("Single element tuple:", single_element)

# # 🔧 TUPLE OPERATIONS
# # Accessing elements
# print("X coordinate:", coordinates[0])
# print("Y coordinate:", coordinates[1])
# print("Name:", person[0])

# # Slicing
# print("First two:", person[:2])

# Tuple unpacking
# name, age, profession = person
# print(f"Unpacked: {name}, {age}, {profession}")

# Tuple methods
# print("Count of John:", person.count("John"))
# print("Index of Engineer:", person.index("Engineer"))

# Why use tuples?
# - Faster than lists
# - Safe (can't be modified)
# - Can be used as dictionary keys

# ==================== SETS ====================
# Sets store UNIQUE elements, unordered

# Creating Sets
# unique_numbers = {1, 2, 3, 3, 2, 4, 5}  # Duplicates removed
# empty_set = set()
# fruits_set = {"apple", "banana", "cherry"}

# print("Unique numbers:", unique_numbers)  # Output: {1, 2, 3, 4, 5}

# 🔧 SET METHODS
# Adding elements
# fruits_set.add("orange")
# fruits_set.add("apple")  # Won't add duplicate
# print("After adding:", fruits_set)

# Removing elements
# fruits_set.remove("banana")  # Raises error if not found
# fruits_set.discard("mango")  # No error if not found
# popped = fruits_set.pop()    # Remove random element

# print("After removal:", fruits_set)
# print("Popped:", popped)

# 🎯 SET OPERATIONS
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print("Set A:", set_a)
print("Set B:", set_b)

# # Union (all elements from both)
# union_set = set_a | set_b  # OR set_a.union(set_b)
# print("Union (A | B):", union_set)

# Intersection (common elements)
intersection = set_a & set_b  # OR set_a.intersection(set_b)  
print("Intersection (A & B):", intersection)

# Difference (in A but not in B)
difference = set_a - set_b  # OR set_a.difference(set_b)
print("Difference (A - B):", difference)

# Symmetric Difference (in A or B but not both)
symmetric_diff = set_a ^ set_b  # OR set_a.symmetric_difference(set_b)
print("Symmetric Difference (A ^ B):", symmetric_diff)