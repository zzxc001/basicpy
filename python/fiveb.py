def multiplication_table():
    print("🔢 Multiplication Table Generator")
    
    while True:
        try:
            number = int(input("\nEnter a number for multiplication table: "))
            limit = int(input("Enter the limit (e.g., 10 for table up to 10): "))
            
            print(f"\nMultiplication Table for {number}:")
            print("-" * 20)
            
            for i in range(1, limit + 1):
                result = number * i
                print(f"{number} × {i} = {result}")
            
            # Ask if user wants another table
            again = input("\nDo you want another table? (yes/no): ").lower()
            if again != 'yes':
                print("Thanks for using! 👋")
                break
                
        except ValueError:
            print("❌ Please enter valid numbers!")

# Run the generator
# multiplication_table()


def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(f"Factorial of 5: {factorial(1000)}")