# Example 8: break, continue, pass
print("Break, Continue, Pass examples:")

# break - exit loop
for i in range(10):
    if i == 5:
        break
    print(i)

print("---")

# continue - skip current iteration
for i in range(5):
    if i == 2:
        continue
    print(i)

print("---")

# pass - placeholder
for i in range(3):
    pass  # Do nothing