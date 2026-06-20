import random

# Predefined list of words
words = ["python", "apple", "school", "computer", "hangman"]

# Randomly choose a word
word = random.choice(words)

# Variables
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

# Create hidden word
display_word = ["_"] * len(word)

print("🎮 Welcome to Hangman Game!")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses.\n")

# Game loop
while wrong_guesses < max_wrong_guesses and "_" in display_word:
    
    print("Word:", " ".join(display_word))
    print("Wrong guesses left:", max_wrong_guesses - wrong_guesses)
    
    # User input
    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("✅ Correct!\n")

        # Reveal correct letters
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess

    else:
        wrong_guesses += 1
        print("❌ Wrong guess!\n")

# Game result
if "_" not in display_word:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("💀 Game Over! The word was:", word)