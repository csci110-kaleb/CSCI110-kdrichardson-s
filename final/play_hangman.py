import random
from hangman import HangmanBoard


def get_random_word():
    words = open("words.txt").read().split()
    return random.choice(words)


def ask_for_guess():
    letter = input("Guess a letter: ")
    return letter.lower()


def main():
    board = HangmanBoard(get_random_word())

    # Keep guessing until you win or run out of lives.
    while not board.is_won() and not board.is_lost():
        print(board.display())
        print("Lives left:", board.max_mistakes - board.mistakes)

        letter = ask_for_guess()
        if board.guess(letter):
            print("Good guess!")
        else:
            print("Wrong guess!")

    print(board.display())

    if board.is_won():
        print("You win! The word was:", board.word)
    else:
        print("Game over! The word was:", board.word)


if __name__ == "__main__":
    main()
