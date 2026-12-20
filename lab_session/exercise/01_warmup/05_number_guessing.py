import random

def numbers():
    """Stores the numbers from 1 to 100 to secret_number list"""
    for n in range(1,101):
        secret_number = n

 # TODO: Pick a secret number from 1 to 100
def secret_number():
    """Holds a secret number that is chosen in random"""
    secret_number = random.randint
    return secret_number

# TODO: Keep asking "Guess a number from 1 to 100: " until the guess is right
def show():
    """"There's a condition that says while the guess is wrong keep asking to guess the numbers"""
    pass

# TODO: Print "Too low" or "Too high" after a wrong guess
def wrong_guess():
    pass
# TODO: Print "Enter a whole number" for anything that isn't one, without counting it
def ask():
    pass
# TODO: Finish with "Got it in 5 tries!"
def display():
    pass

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
