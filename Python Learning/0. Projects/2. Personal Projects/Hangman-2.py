import random

# 1. List of 30 random words
rand_words = [
    "python", "hangman", "developer", "keyboard", "laptop", "function", "variable", "string", "boolean", "integer",
    "syntax", "debugger", "terminal", "iterate", "compile", "execute", "library", "object", "method", "looping",
    "operator", "recursion", "exception", "command", "package", "import", "indentation", "parameter", "argument", "module"
]

# 2. Choose a random word
word = random.choice(rand_words).lower()
word_letters = list(word)
display = ["_" for _ in word_letters]

# 3. Game state
guessed_letters = set()
lives = 6

print("Welcome to Hangman!")
print("Guess the word. You have", lives, "lives.")
print(" ".join(display))

# 4. Game loop
while lives > 0 and "_" in display:
    guess = input("\nEnter a letter: ").lower().strip()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single English alphabet.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter. Try another.")
        continue

    guessed_letters.add(guess)

    if guess in word_letters:
        print("Good guess!")
        for idx, letter in enumerate(word_letters):
            if letter == guess:
                display[idx] = guess
    else:
        lives -= 1
        print("Wrong guess! Lives left:", lives)

    print(" ".join(display))

# 5. Game result
if "_" not in display:
    print("\n🎉 Congratulations! You guessed the word:", word.upper())
else:
    print("\n💀 You ran out of lives. The word was:", word.upper())
