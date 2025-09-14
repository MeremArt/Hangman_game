import random
from hangman_words import word_list
from hangman_art import stages, logo

guessed_letters = []
lives = 6
print(logo)
chosen_word = random.choice(word_list)
# print(chosen_word)
placeholder = ""
word_length = len(chosen_word)

storage = "_" * word_length

print(storage)

for position in range(word_length):
    placeholder += "_"
# print(placeholder)

while "_" in storage and lives > 0:
    print(f"***** YOU HAVE {lives}/6 LIVES LEFT *****")

    guess = input("Guess a letter: \n").lower()
 
    if guess in guessed_letters:
            print(f"⚠️ You already guessed that letter.{guess}")
            continue
    guessed_letters.append(guess)

    display =""


    for letters in chosen_word:
        if letters == guess:
            display += letters
        else:
            index = len(display)
            display += storage[index]
    storage = display
    print(storage)
    if guess not in chosen_word:
        lives -=1
        print(f"❌ You guessed {guess}, that's not in the word. You lose a life.")
        if lives == 0:
            print(f"The word was: {chosen_word}")
            break

    if "_" not in display:
        print("You win !!!")

    print(stages[lives])
