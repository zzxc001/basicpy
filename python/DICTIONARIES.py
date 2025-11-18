# ==================== DICTIONARIES ====================
# Key-Value pairs, like objects in JS

# Creating Dictionaries
student = {
    "name": "John",
    "age": 20,
    "grades": [85, 90, 78],
    "is_student": True
}

# Another way
car = dict(brand="Toyota", model="Camry", year=2022)

print("Student:", student)
print("Car:", car)

# # 🔧 ACCESSING VALUES
# print("Student name:", student["name"])        # Direct access
# print("Student age:", student.get("age"))      # Using get() method
# print("Unknown key:", student.get("address", "Not found"))  # Default value

# # 📝 MODIFYING DICTIONARIES
# # Adding/Updating
# student["email"] = "john@email.com"      # Add new key
# student["age"] = 21                      # Update existing key

# # Using update() for multiple changes
# student.update({"city": "Delhi", "phone": "1234567890"})

# print("Updated student:", student)

# # 🗑️ REMOVING ELEMENTS
# removed_grade = student.pop("grades")     # Remove and return value
# print("Removed grades:", removed_grade)

# del student["is_student"]                 # Delete key
# student.clear()                         # Remove all elements

# print("After removal:", student)

# # 🔍 DICTIONARY METHODS
# print("Keys:", student.keys())           # All keys
# print("Values:", student.values())       # All values  
# print("Items:", student.items())         # Key-value pairs

# # Checking existence
# print("Has name?", "name" in student)
# print("Has address?", "address" in student)

# 📊 ITERATING THROUGH DICTIONARIES
# print("\n--- Iterating through student ---")
# # By keys
# for key in student:
#     print(f"Key: {key}")

# # By key-value pairs
# for key, value in student.items():
#     print(f"{key}: {value}")

# # By values only
# for value in student.values():
#     print(f"Value: {value}")

# # 🎯 NESTED DICTIONARIES
# school = {
#     "student1": {
#         "name": "Jagrati",
#         "age": 20,
#         "subjects": ["Math", "Physics"]
#     },
#     "student2": {
#         "name": "Hariom OP", 
#         "age": 20,
#         "subjects": ["Chemistry", "Biology"]
#     }
# }

# print("\nNested dictionary:")
# print("Jagrati's subjects:", school["student1"]["subjects"])