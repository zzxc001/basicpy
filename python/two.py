def enhanced_calculator():
    print("🔥 ENHANCED CALCULATOR")
    print("=" * 35)
    
    while True:
        print("\nOptions:")
        print("1. Add")
        print("2. Subtract") 
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        
        choice = input("Choose operation (1-5): ")
        
        if choice == '5':
            print("👋 Thanks for using calculator!")
            break
        
        if choice in ['1', '2', '3', '4']:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            
            if choice == '1':
                print(f"➡️  {num1} + {num2} = {num1 + num2}")
            elif choice == '2':
                print(f"➡️  {num1} - {num2} = {num1 - num2}")
            elif choice == '3':
                print(f"➡️  {num1} × {num2} = {num1 * num2}")
            elif choice == '4':
                if num2 != 0:
                    print(f"➡️  {num1} ÷ {num2} = {num1 / num2}")
                else:
                    print("❌ Cannot divide by zero!")
        else:
            print("❌ Invalid choice! Please try again.")

# Run enhanced calculator
enhanced_calculator()