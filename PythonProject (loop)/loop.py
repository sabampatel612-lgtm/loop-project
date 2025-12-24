print("Guess a random number between 1 and 50... ")
print("Condition: You only get 5 tries")

import random
number = random.randint(1, 50)
guess = 0
attempts = 0
max_attempts = 5

for attempt in range(max_attempts):  # for loop for 5 attempts
    while guess != number and attempts < max_attempts: #while loop to check if guess is correct.
        try:
            guess = int(input("Enter guess: "))
            attempts += 1

            if guess < number:
                print("Guess Higher!")
            elif guess > number:
                print("Guess Lower!")
            elif guess == number:
                print("Congratulations! You guessed the number:)")
                break  # Exit inner while and outer for loop
            else:
                print("Invalid input. Please enter a number between 1 and 50.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    if guess == number:
        break #if the guess is correct exit the for loop.
    if attempts >= max_attempts:
        break #if the user has runs out of attempts exit the for loop.

if guess != number:
    print(f"Game over! The correct answer was {number}")

print("Thank you for playing!")