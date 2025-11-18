# ==================== COMPREHENSIONS ====================
# Shortcut to create lists/dicts

# 🔥 LIST COMPREHENSIONS
# Basic: [expression for item in iterable]
squares = [x**2 for x in range(10)]
# print("Squares:", squares)

# With condition: [expression for item in iterable if condition]
even_squares = [x**2 for x in range(10) if x % 2 == 0]
# print("Even squares:", even_squares)

# # Real examples
# names = ["alice", "bob", "charlie"]
# capitalized_names = [name.title() for name in names]
# print("Capitalized:", capitalized_names)

# # Length of each name
# name_lengths = [len(name) for name in names]
# print("Name lengths:", name_lengths)