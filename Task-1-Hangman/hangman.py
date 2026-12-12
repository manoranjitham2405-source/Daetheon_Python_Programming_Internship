
import random

# Select a random word
words = [
    "python",
    "computer",
    "program",
    "student",
    "coding",
    "developer",
    "keyboard"
]

secret_word = random.choice(words)

# Game variables
guessed_letters = set()
wrong_attempts = 0
max_attempts = 6

# Hangman ASCII art
hangman_art = [
    """
     +---+
     |   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]


# Display hidden word
def display_word():
    result = ""

    for letter in secret_word:
        if letter in guessed_letters:
            result += letter + " "
        else:
            result += "_ "

    return result


# Main game
def play_hangman():
    global wrong_attempts

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")
    print("Guess the hidden word!")
    print("You have 6 attempts.\n")

    while wrong_attempts < max_attempts:

        print(hangman_art[wrong_attempts])
        print("Word:", display_word())
        print("Guessed letters:", sorted(guessed_letters))
        print("Attempts left:", max_attempts - wrong_attempts)

        guess = input("\nEnter a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!")
            continue

        # Prevent duplicate guesses
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.add(guess)

        # Check the guess
        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_attempts += 1
            print("Wrong guess!")

        # Check victory
        if all(letter in guessed_letters for letter in secret_word):
            print("\n================================")
            print("       YOU WIN!")
            print("================================")
            print("The word was:", secret_word)
            print("Congratulations!")
            return

    # Defeat screen
    print(hangman_art[max_attempts])
    print("\n================================")
    print("       GAME OVER!")
    print("================================")
    print("The correct word was:", secret_word)
    print("Better luck next time!")


# Start the game
play_hangman()
