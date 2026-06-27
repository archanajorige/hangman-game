import random

# Predefined list of words
word_list = ["python", "apple", "laptop", "school", "banana"]

# Choose a random word
word = random.choice(word_list)

# Create blanks for the word
display = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Maximum wrong guesses
wrong_guesses = 6

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")

# Game loop
while wrong_guesses > 0 and "_" in display:

    print("\nWord:", " ".join(display))
    print("Wrong guesses left:", wrong_guesses)

    guess = input("Enter a letter: ").lower()

    # Check for valid input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if the guessed letter is in the word
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        wrong_guesses -= 1
        print("Wrong guess!")

# Game result
if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The correct word was:", word)