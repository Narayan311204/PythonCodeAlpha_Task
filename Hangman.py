import random
words = ["grapes", "cherry", "infosys", "etihad", "accenture"]

secret_word = random.choice(words)

display = ["_"] * len(secret_word)

lives = 6

print("Welcome to Hangman!")
print("Guess the word letter by letter.")

while lives > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print("Lives left:", lives)

    guess = input("Enter a letter: ").lower()

    if guess in secret_word:
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        lives -= 1
        print("Wrong guess!")


if "_" not in display:
    print("\nYou win! The word was:", secret_word)
else:
    print("\nYou lost! The correct word was:", secret_word)
