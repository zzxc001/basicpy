import random

def number_guessing_game():
    print("🎯 Welcome to Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100")
    
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"\nAttempt {attempts + 1}/{max_attempts}. Enter your guess: "))
            attempts += 1
            
            if guess < secret_number:
                print("📈 Too low! Try higher.")
            elif guess > secret_number:
                print("📉 Too high! Try lower.")
            else:
                print(f"🎉 Congratulations! You guessed it in {attempts} attempts!")
                break
        except ValueError:
            print("❌ Please enter a valid number!")
    
    if attempts >= max_attempts and guess != secret_number:
        print(f"💔 Game Over! The number was {secret_number}")

# Run the game
number_guessing_game()

