import random

# TODO: Pick a secret number from 1 to 100
def secret_number():
    num = random.randint(1,101)
    return num

def get_number_from_user():
    number_from_user = int(input(f"Guess a number from 1 to 100: "))
    return  number_from_user

# TODO: Keep asking "Guess a number from 1 to 100: " until the guess is right
def keep_guessing():
    tries = 1
    number = secret_number()

    while True:
        guess = get_number_from_user()

        if guess > number:
            print_wrong_guess_message(low=False)
            tries +=1
        elif guess < number:
            print_wrong_guess_message(low=True)
            tries +=1
        else:
            print_final_message(tries)
            return

# TODO: Print "Too low" or "Too high" after a wrong guess
def print_wrong_guess_message(low):
        if low:
         print("Too low")
        else:
         print("Too high")

# TODO: Print "Enter a whole number" for anything that isn't one, without counting it
def ask():
    pass
# TODO: Finish with "Got it in 5 tries!"
def print_final_message(tries):
        print(f"Got it in {tries} tries!")

print(get_number_from_user())
keep_guessing()

print()
"""
Example:
Guess a number from 1 to 100: 50
Too high
Guess a number from 1 to 100: twenty
Enter a whole number
Guess a number from 1 to 100: 25
Too low
Guess a number from 1 to 100: 37
Got it in 3 tries!
"""

# Challenge: Ask "Play again? (y/n): " and keep the best score
