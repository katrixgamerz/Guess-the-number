
import random

number = random.randint(1, 100)
attempts = 7

print("🎮 WELCOME TO THE GUESSING GAME!")
print("I'm thinking of a number between 1 and 100.")
print("You have 7 attempts. Good luck!\n")

while attempts > 0:
    try:
        guess = int(input("Enter your guess: "))

        if guess == number:
            print("🎉 CONGRATULATIONS! YOU WON!")
            break
        elif guess < number:
            print("📈 Too low! Try a bigger number.")
        else:
            print("📉 Too high! Try a smaller number.")

        attempts -= 1
        print("Attempts remaining:", attempts)

    except ValueError:
        print("Please enter a valid number!")

if attempts == 0:
    print("\n😢 GAME OVER!")
    print("The secret number was:", number)
