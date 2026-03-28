import random  # to pick a word randomly


words = ["python", "hangman", "time", "date", "letter", "word"]


word = random.choice(words)
guessed_letters = []
attempts = 6

#Display word as underscores.
display_word = ["_"] * len(word)

print("🎯 Welcome to the Hangman Game!")
print("Guess the word, one letter at a time.")
print("You have", attempts, "incorrect guesses allowed.\n")

# Main game loop
while attempts > 0 and "_" in display_word:
    print("Word:", " ".join(display_word))  #current progress
    print("Guessed letters:", " ".join(guessed_letters))  # Show guessed letters
    
    guess = input("Enter a letter: ").lower()  # Player input
    
    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single alphabet letter.\n")
        continue
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue
    
    guessed_letters.append(guess)  # Save the guess
    
    # Check guess
    if guess in word:
        print("✅ Correct guess! Keep going.\n")
        for i, letter in enumerate(word):
            if letter == guess:
                display_word[i] = guess
    else:
        attempts -= 1
        print("❌ Wrong guess! Attempts left:", attempts, "\n")

#End of game
if "_" not in display_word:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("💀 Game Over! The word was:", word)