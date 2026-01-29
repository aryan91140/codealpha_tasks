import random

def hangman():
    words = ["python", "apple", "chair", "house", "tiger"]
    word = random.choice(words)
    
    guessed_letters = []
    attempts = 6
    score = 0

    print("\n🎮 Welcome to Hangman Game!")

    while attempts > 0:
        display_word = ""
        
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word.strip())
        print("Attempts left:", attempts)
        print("Guessed letters:", guessed_letters)

        # Win check
        if "_" not in display_word:
            print("\n🎉 You Win! The word was:", word)
            score = attempts * 10
            print("🏆 Your Score:", score)
            return

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠ Enter only one alphabet.")
            continue

        if guess in guessed_letters:
            print("⚠ Already guessed.")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            attempts -= 1
            print("❌ Wrong guess!")

    print("\n💀 Game Over! The word was:", word)


# Replay system
while True:
    hangman()
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    
    if play_again != "yes":
        print("Thanks for playing! 👋")
        break
