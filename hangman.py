import random
from pathlib import Path


# -----------------------------------
# HANGMAN WORD GUESSING GAME
# -----------------------------------

MAX_ATTEMPTS = 6

# ASCII Hangman stages
HANGMAN_ART = [
    """
       +---+
           |
           |
           |
          ===
    """,
    """
       +---+
       O   |
           |
           |
          ===
    """,
    """
       +---+
       O   |
       |   |
           |
          ===
    """,
    """
       +---+
       O   |
      /|   |
           |
          ===
    """,
    """
       +---+
       O   |
      /|\\  |
           |
          ===
    """,
    """
       +---+
       O   |
      /|\\  |
      /    |
          ===
    """,
    """
       +---+
       O   |
      /|\\  |
      / \\  |
          ===
    """
]


# -----------------------------------
# LOAD ENGLISH WORDS
# -----------------------------------

def load_words():

    file_path = Path(__file__).with_name("words.txt")

    if not file_path.exists():
        raise FileNotFoundError(
            "words.txt not found! "
            "Please keep words.txt in the project folder."
        )

    with open(file_path, "r", encoding="utf-8") as file:

        words = [
            word.strip().upper()
            for word in file
            if word.strip().isalpha()
        ]

    if not words:
        raise ValueError("The word list is empty!")

    return words


# -----------------------------------
# DISPLAY GAME STATUS
# -----------------------------------

def display_game(secret_word, correct_guesses,
                 wrong_guesses):

    print(HANGMAN_ART[len(wrong_guesses)])

    print("Word: ", end="")

    for letter in secret_word:

        if letter in correct_guesses:
            print(letter, end=" ")

        else:
            print("_", end=" ")

    print("\n")

    print("Incorrect guesses:",
          " ".join(sorted(wrong_guesses)))

    print("Attempts remaining:",
          MAX_ATTEMPTS - len(wrong_guesses))

    print()


# -----------------------------------
# CHECK WIN CONDITION
# -----------------------------------

def check_win(secret_word, correct_guesses):

    return all(
        letter in correct_guesses
        for letter in secret_word
    )


# -----------------------------------
# MAIN GAME FUNCTION
# -----------------------------------

def play_game():

    words = load_words()

    secret_word = random.choice(words)

    correct_guesses = set()
    wrong_guesses = set()

    print("\n================================")
    print("       HANGMAN WORD GAME")
    print("================================")

    print("\nGuess the hidden word!")
    print("You have 6 incorrect attempts.")
    print("Enter one letter at a time.\n")

    # Main game loop

    while len(wrong_guesses) < MAX_ATTEMPTS:

        display_game(
            secret_word,
            correct_guesses,
            wrong_guesses
        )

        # Check if player has won

        if check_win(secret_word, correct_guesses):

            print("Congratulations!")
            print("You guessed the correct word!")
            print("Secret word:", secret_word)

            return

        # Get user input

        guess = input("Enter your guess: ").strip().upper()

        # Validate input

        if len(guess) != 1 or not guess.isalpha():

            print(
                "Invalid input! "
                "Please enter only one alphabetic letter.\n"
            )

            continue

        # Prevent duplicate guesses

        if guess in correct_guesses or guess in wrong_guesses:

            print(
                "You already guessed this letter! "
                "No attempt deducted.\n"
            )

            continue

        # Check the guessed letter

        if guess in secret_word:

            correct_guesses.add(guess)

            print("Correct guess!\n")

        else:

            wrong_guesses.add(guess)

            print("Wrong guess!\n")

    # Final display after losing

    display_game(
        secret_word,
        correct_guesses,
        wrong_guesses
    )

    print("================================")
    print("GAME OVER!")
    print("You have used all 6 attempts.")
    print("The correct word was:", secret_word)
    print("================================")


# -----------------------------------
# PROGRAM ENTRY POINT
# -----------------------------------

if __name__ == "__main__":

    try:
        play_game()

    except (FileNotFoundError, ValueError) as error:

        print("Error:", error)