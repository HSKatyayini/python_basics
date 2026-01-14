# *************** Hangman game *****************
import random
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', r'''
  +---+
  |   |
      |
      |
      |
      |
=========''']

print("Welcome to Hangman Game!")
lives=6

word_list=["king","queen","princes","army"]
chosen_word=random.choice(word_list)
print(chosen_word)

placeholder=""
word_length=len(chosen_word)
for position in range(word_length):
    placeholder+="_"
print(placeholder)

game_over=False
correct_list=[]
while not game_over:
    print(f"********************************************{lives}/6 LIVES LEFT*************************************")
    guess=input("Guess a letter:").lower()
    if guess in correct_list:
        print(f"You've already guessed {guess}.")
    display=""
    for letter in chosen_word:
        if letter==guess:
            display+=letter
            correct_list.append(guess)
        elif letter in correct_list:
            display += letter
        else:
            display += "_"
    print("Word to guess:" + display)

    if guess not in chosen_word:
        lives-=1
        print("You guessed {guess},that's not in the word.You lose a life.")
        if lives==0:
            game_over=True
            print(f"*******************************IT WAS {chosen_word}You lose**********************************************")
    if "_" not in display:
        game_over=True
        print("***************************************You Win***************************************************")
    print(stages[lives])






