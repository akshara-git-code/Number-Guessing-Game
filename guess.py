import random

while True:
    secret_number = random.randint(1, 100)
    attempts = 0

    print("\n🎮 Welcome to Number Guessing Game!")
    print("\nChoose your difficulty:")
    print("1. Easy (10 attempts)")
    print("2. Medium (7 attempts)")
    print("3. Hard (5 attempts)")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        max_attempts = 10
    elif choice == "2":
        max_attempts = 7
    elif choice == "3":
        max_attempts = 5
    else:
        print("Invalid choice! Defaulting to Medium.")
        max_attempts = 7

    print("\nI'm thinking of a number between 1 and 100.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print("🎉 Congratulations! You guessed it!")
                print(f"You won in {attempts} attempts!")
                break

            elif guess > secret_number:
                print("Too high! Try again.")

            else:
                print("Too low! Try again.")

            print(f"Attempts left: {max_attempts - attempts}")

        except ValueError:
            print("Invalid input! Please enter a number.")

    else:
        print("\n😢 Game Over!")
        print(f"The correct number was {secret_number}.")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing! See you again! 👋")
        break