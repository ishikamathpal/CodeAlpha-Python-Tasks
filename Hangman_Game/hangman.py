import random
from words import words

# Select a random word
word = random.choice(list(words.keys()))
hint = words[word]

# Show first and last letter
display = ["_"] * len(word)
display[0] = word[0]
display[-1] = word[-1]

guessed_letters = {word[0], word[-1]}
lives = 6

print("🎮 Welcome to Hangman Game!")
print("💡 Hint:", hint)
 
while lives > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print("❤️ Lives:", lives)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed this letter.")
        continue

    guessed_letters.add(guess)
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("✅ Correct!")
    else:
        lives -= 1
        print("❌ Wrong Guess!")
    
    if "_" not in display:
     print("\n🎉 Congratulations!")
    print("You guessed the word:", word)
else:
    print("\n💀 Game Over!")
    print("The correct word was:", word)