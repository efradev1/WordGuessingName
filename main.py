import random
import string

LEXICON_FILE = "Lexicon.txt"    # File to read word list from
INITIAL_GUESSES = 8             # Max number of guesses per game

def play_game(word):

    counter = INITIAL_GUESSES
    secret_word = ["*" for _ in word]
    guessed_word = ["*" for _ in word]

    while  "*" in guessed_word:
        print(f"The word now looks like this: " + "".join(secret_word))
        print(f"You have {counter} guesses left")
        guess = input("Type a single letter here, then press enter: ").upper()

        if len(guess) != 1:
            print("Guess should only be a single character.")
            continue

        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    secret_word[i] = letter
                    guessed_word[i] = letter
                    "".join(guessed_word)
            print("That guess is correct.")

        else:
            print("That guess is incorrect. Try again")
            counter = counter -1
        if counter == 0:
            print(f"Sorry, you lost. The secret word was: {word}")
            break
    if "*" not in secret_word:
        print(f"Congratulations! The word is: {word}")

def get_word():
    """
    Reads all words from the lexicon file and returns
    one random word.
    """
    words = []

    with open(LEXICON_FILE, "r") as file:
        for line in file:
            words.append(line.strip())

    return random.choice(words)

def main():
    """
    To play the game, we first select the secret word for the
    player to guess and then play the game using that secret word.
    """

    print("Welcome to the Word Guessing Game!")

    while True:
        secret_word = get_word()
        play_game(secret_word)

        play_again = input(
            "\nDo you want to play again? (Y/N): "
        ).strip().upper()

        if play_again != "Y":
            print("Thanks for playing!")
            break


# This provided line is required at the end of a Python file
# to call the main() function.
if __name__ == "__main__":
    main()