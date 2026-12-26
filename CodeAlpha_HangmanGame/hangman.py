import random

WORDS = ["python", "computer", "college", "hangman", "developer"]

def play():
    word = random.choice(WORDS)
    guessed = []
    wrong = 0
    max_wrong = 6
    print("Welcome to Hangman!")
    while wrong < max_wrong:
        display = " ".join(letter if letter in guessed else "_" for letter in word)
        print("\nWord:", display)
        print("Wrong guesses left:", max_wrong - wrong)
        guess = input("Guess a letter: ").lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Enter one letter only.")
            continue
        if guess in guessed:
            print("Already guessed.")
            continue
        guessed.append(guess)
        if guess in word:
            print("Correct!")
        else:
            wrong += 1
            print("Wrong!")
        if all(letter in guessed for letter in word):
            print("\nYou won! The word was:", word)
            return
    print("\nYou lost. The word was:", word)

if __name__ == "__main__":
    play()
