def user_info_form():
    print("👤 USER INFORMATION FORM")
    print("=" * 35)
    
    # Collect user information
    print("\nPlease enter your details:")
    
    name = input("Full Name: ")
    age = int(input("Age: "))
    email = input("Email: ")
    phone = input("Phone Number: ")
    city = input("City: ")
    
    # Additional details
    print("\nAdditional Information:")
    hobbies = input("Hobbies (comma separated): ").split(',')
    education = input("Highest Education: ")
    profession = input("Profession: ")
    
    # Display collected information
    print("\n" + "=" * 50)
    print("📋 USER PROFILE SUMMARY")
    print("=" * 50)
    
    print(f"👤 Name: {name}")
    print(f"🎂 Age: {age}")
    print(f"📧 Email: {email}")
    print(f"📞 Phone: {phone}")
    print(f"🏠 City: {city}")
    print(f"🎓 Education: {education}")
    print(f"💼 Profession: {profession}")
    print(f"🎯 Hobbies: {', '.join(hobby.strip() for hobby in hobbies)}")
    
    # Calculate birth year
    from datetime import datetime
    current_year = datetime.now().year
    birth_year = current_year - age
    print(f"📅 Estimated Birth Year: {birth_year}")

# Run user info form
user_info_form()