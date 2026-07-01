import random

words = ["python", "java", "swift", "code", "alpha"]
chosen = random.choice(words)
guessed = ["_"] * len(chosen)
attempts = 6

print("🎯 Hangman Game Start!")

while attempts > 0 and "_" in guessed:
    print("Word:", " ".join(guessed))
    letter = input("Guess a letter: ").lower()
    
    if letter in chosen:
        for i, ch in enumerate(chosen):
            if ch == letter:
                guessed[i] = letter
        print("✅ Correct!")
    else:
        attempts -= 1
        print(f"❌ Wrong! Attempts left: {attempts}")

if "_" not in guessed:
    print("🎉 You won! Word was:", chosen)
else:
    print("💀 You lost! Word was:", chosen)