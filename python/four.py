age = 20
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")
    
print("✅ VOTING ELIGIBILITY CHECK COMPLETE")


print("=" * 35)

# 2 Multiple conditions
temperature = 75
if temperature > 85:
    print("It's hot outside.")
elif temperature < 60:
    print("It's cold outside.")
else:
    print("The weather is pleasant.")
    
print("✅ WEATHER CHECK COMPLETE")

print("=" * 35)


#  3 Nested If Statements

marks = 85
if marks >= 50:
    if marks >= 90:
        grade = 'A+'
    elif marks >= 80:
        grade = 'A'
    elif marks >= 70:
        grade = 'B'
    else:
        grade = 'C'
    print(f"You passed with grade: {grade}")
else:
    print("You failed the exam.")
    
    
print("✅ EXAM RESULT CHECK COMPLETE")
print("=" * 35)

# 4 Multiple Conditions with AND/OR

age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive a car.")
else:
    print("You cannot drive a car.")
    
    
# 5a OR operator example
day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")
else:
    print("It's a weekday.")    
    
print("✅ DRIVING AND WEEKEND CHECK COMPLETE")


print("=" * 35)

# Real-world Example
hour = 14
if hour < 12:
    print("Good morning!")
elif 12 <= hour < 18:
    print("Good afternoon!")
else:
    print("Good evening!")
    
    
print("✅ GREETING COMPLETE")
print("=" * 35) 


# 2. LOOPS complete code
# 1. for loop

print("🔄 FOR LOOP EXAMPLE")
#eg 1 basic for loop with range
print("Counting from 1 to 5:")
for i in range(1, 6):
    print(i)
    
print("✅ FOR LOOP COMPLETE")

# 2 for loop with stage
print("\nEven numbers from 0 to 10:")
for i in range(0, 11, 2):
    print(i)

# 2 loop through list
fruits = ["apple", "banana", "cherry"]
print("\nFruits in the list:")
for fruit in fruits:
    print(fruit)
    
print("✅ FOR LOOP WITH LIST COMPLETE")


#3 loop with index
print("\nFruits with their indices:")
for index, fruit in enumerate(fruits):
    print(f"{index +1 }: {fruit}")
    
# while loop
print("\n🔄 WHILE LOOP EXAMPLE")
# basic whileloop
count = 1
print("Counting from 1 to 5:")
while count <= 5:
    print(count)
    count += 1
    
print("✅ WHILE LOOP COMPLETE")

# while loop with use input
secret_number = 7
guess = 0

print("\nGuess the secret number between 1 and 10:")
while guess != secret_number:
    guess = int(input("Enter your guess: "))
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed it right.")
        
print("✅ GUESSING GAME COMPLETE")

print("=" * 35)

#  while loop with break
print("\n🔄 WHILE LOOP WITH BREAK EXAMPLE")
number = 0
while True:
    number = int(input("Enter a positive number (or -1 to exit): "))
    if number == -1:
        print("Exiting the loop.")
        break
    elif number < 0:
        print("Please enter a positive number.")
    else:
        print(f"You entered: {number}")
        
        
print("✅ WHILE LOOP WITH BREAK COMPLETE")
print("=" * 35)