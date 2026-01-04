import random
"""A simple python code implementation done as a project by Sahasra Bonthapally on 21/06/2024"""
"""Colour Code Game
The objective of the game is to guess a sequence of colors within a limited number of tries.
The game provides feedback on how many colors are correct and in the correct position,
as well as how many colors are correct but in the wrong position."""


COLORS =["R", "G", "B", "Y", "O", "W"]
TRIES = 10
CODE_LENGTH = 4

def generate_code():
    code = []
    for _ in range(CODE_LENGTH):
        color = random.choice(COLORS)
        code.append(color)
    return code

def guess_code():
    while True:
        guess = input("Guess: ").upper().split(" ")
        if len(guess) != CODE_LENGTH:
            print(f"Please enter exactly {CODE_LENGTH} colors separated by spaces.")
            continue

        for color in guess:
            if color not in COLORS:
                print(f"Invalid color: {color}. Valid colors are: {', '.join(COLORS)}")
                break
        else:
            break
    return guess

def check_guess(guess, real_code):
    color_counts = {}
    correct_pos = 0
    incorrect_pos = 0

    for color in real_code:
        if color not in color_counts:
            color_counts[color] = 0
        color_counts[color] += 1


    for guess_color, real_color in zip(guess, real_code):
        if guess_color == real_color:
            correct_pos += 1
            color_counts[guess_color] -= 1
    
    for guess_color, real_color in zip(guess, real_code):
        if guess_color in color_counts and color_counts[guess_color] > 0 :
            incorrect_pos += 1
            color_counts[guess_color] -= 1

    return correct_pos, incorrect_pos

def game():
    real_code = generate_code()
    print("Welcome to Colour Code!")
    print(f"Available colors: {', '.join(COLORS)}")
    print(f"Try to guess the code of {CODE_LENGTH} colors. You have {TRIES} tries.")

    for attempt in range(1, TRIES + 1):
        print(f"\nAttempt {attempt} of {TRIES}")
        guess = guess_code()
        correct_pos, incorrect_pos = check_guess(guess, real_code)

        if correct_pos == CODE_LENGTH:
            print("Congratulations! You've guessed the code correctly!")
            break
        else:
            print(f"Correct colors in correct position: {correct_pos}")
            print(f"Correct colors in incorrect position: {incorrect_pos}")
    else:
        print(f"Sorry, you've used all your tries. The correct code was: {' '.join(real_code)}")

if __name__ == "__main__":
    game()