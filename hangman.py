import random

def hangman():
    words = ["python", "programming", "developer", "hangman", "internship"]
    word = random.choice(words)
    guessed_letters = []
    attempts = 6
    word_display = ["_"] * len(word)

    print("🎮 Welcome to Hangman!")
    print("Guess the word: ", " ".join(word_display))

    while attempts > 0 and "_" in word_display:
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("❌ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    word_display[i] = guess
            print("✅ Correct guess!")
        else:
            attempts -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts}")

        print(" ".join(word_display))

    if "_" not in word_display:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("💀 Game Over! The word was:", word)

if __name__ == "__main__":
    hangman()
