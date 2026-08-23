import random

def number_guessing_game():
    """
    A simple number guessing game where the player tries to guess a random number.
    """
    print("=" * 50)
    print("Welcome to the Number Guessing Game!")
    print("=" * 50)
    
    # Get difficulty level
    while True:
        print("\nSelect difficulty level:")
        print("1. Easy (1-50)")
        print("2. Medium (1-100)")
        print("3. Hard (1-500)")
        
        difficulty = input("Enter your choice (1/2/3): ").strip()
        
        if difficulty == "1":
            max_number = 50
            attempts = 10
            break
        elif difficulty == "2":
            max_number = 100
            attempts = 7
            break
        elif difficulty == "3":
            max_number = 500
            attempts = 5
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")
    
    # Generate random number
    secret_number = random.randint(1, max_number)
    guesses = []
    
    print(f"\nI'm thinking of a number between 1 and {max_number}.")
    print(f"You have {attempts} attempts to guess it!")
    print("-" * 50)
    
    while attempts > 0:
        try:
            guess = int(input(f"\nAttempt {len(guesses) + 1}/{attempts + len(guesses)}: Enter your guess: "))
            
            # Validate input
            if guess < 1 or guess > max_number:
                print(f"Please enter a number between 1 and {max_number}!")
                continue
            
            guesses.append(guess)
            
            if guess == secret_number:
                print("\n" + "=" * 50)
                print("🎉 Congratulations! You guessed it correctly!")
                print(f"The number was: {secret_number}")
                print(f"You took {len(guesses)} attempt(s)")
                print("=" * 50)
                return True
            elif guess < secret_number:
                print(f"❌ Too low! Try a higher number.")
            else:
                print(f"❌ Too high! Try a lower number.")
            
            attempts -= 1
            
            if attempts > 0:
                print(f"You have {attempts} attempt(s) left.")
            
        except ValueError:
            print("Invalid input! Please enter a valid number.")
    
    # Game over
    print("\n" + "=" * 50)
    print("😞 Game Over! You've run out of attempts.")
    print(f"The number was: {secret_number}")
    print(f"Your guesses were: {guesses}")
    print("=" * 50)
    return False

def main():
    """Main function to run the game multiple times."""
    while True:
        number_guessing_game()
        
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y']:
            print("\nThanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
