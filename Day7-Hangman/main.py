import random
import wordlist

logo = r"""
 _   _
| | | |
| |_| | __ _ _ __   __ _ _ __ ___   __ _ _ __
|  _  |/ _` | '_ \ / _` | '_ ` _ \ / _` | '_ \
| | | | (_| | | | | (_| | | | | | | (_| | | | |
\_| |_/\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |
                   |___/
"""

stages = [
    r"""
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    r"""
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    r"""
      +---+
      |   |
          |
          |
          |
          |
    =========
    """
]

print(logo)
print("Welcome to Hangman!")

chosen_word = random.choice(wordlist.word_list)

placeholder = ""
word_length = len(chosen_word)

for position in range(word_length):
    placeholder += "_"

print(placeholder)

life = 6
chosen_guess = []

print(stages[life])

while life > 0:

    print(f"\n******** {life}/6 LIVES LEFT ********")

    guess = input("Guess a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    # Check for repeated guesses
    if guess in chosen_guess:
        print(f"You already guessed '{guess}'.")
        continue

    chosen_guess.append(guess)

    Display = ""

    # Build the display
    for letter in chosen_word:
        if letter in chosen_guess:
            Display += letter
        else:
            Display += "_"

    # Deduct life for an incorrect guess
    if guess not in chosen_word:
        life -= 1
        print(f"'{guess}' is not in the word.")
        print("You lost a life!")
    else:
        print("Correct guess!")

    print(Display)
    print(stages[life])

    # Winning condition
    if Display == chosen_word:
        print("\n******** YOU WIN! ********")
        break

    # Losing condition
    if life == 0:
        print("\n******** YOU LOSE! ********")
        print(f"The correct word was: {chosen_word}")