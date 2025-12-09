import random

words = ["apple", "banana", "python", "hangman", "laptop"]

word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6
used_letters = []

print("🎯 Welcome to Hangman!")
print("Guess the word:")
print(" ".join(guessed))

while attempts > 0 and "_" in guessed:
    letter = input("\nEnter a letter: ").lower()

    if letter in used_letters:
        print("You already used that letter!")
        continue

    used_letters.append(letter)

    if letter in word:
        print("✔️ Correct!")
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
    else:
        attempts -= 1
        print(f"❌ Wrong! Attempts left: {attempts}")

    print("Current word:", " ".join(guessed))

if "_" not in guessed:
    print("\n🎉 YOU WIN! The word was:", word)
else:
    print("\n💀 GAME OVER! The word was:", word)
