import random


def get_number_of_attempts():
    """Prompt user for a valid positive integer."""
    try:
        num = int(input("Enter the number of attempts: "))
        if num <= 0:
            raise ValueError
        return num
    except ValueError:
        print("Invalid input. Please enter a positive integer.")
        exit()


def play_game():
    ANSWER = random.randint(1, 10)
    attempts_left = get_number_of_attempts()

    print("\nWelcome to the Number Guessing Game!")
    print("Guess a number between 1 and 10.\n")

    while attempts_left > 0:
        print(f"Attempts left: {attempts_left}")
        guess = input("Enter a number between 1 and 10: ")

        if not guess.isdigit():
            print("Invalid input. Please enter a number.\n")
            continue

        guess = int(guess)

        if guess < 1 or guess > 10:
            print("Please enter a number between 1 and 10.\n")
            continue

        attempts_left -= 1

        if guess == ANSWER:
            print("🎉 Congratulations! You guessed the correct number.")
            return
        elif guess < ANSWER:
            print("Too low!\n")
        else:
            print("Too high!\n")

    print("❌ Sorry, you ran out of attempts.")
    print(f"The correct number was {ANSWER}.")


if __name__ == "__main__":
    play_game()
