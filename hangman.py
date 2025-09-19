import random
word_list=["hello","beautiful","apple","banana","vegetables","fruits","schools","college"]
lives=6
chosen_word = random.choice(word_list)
list=[]
for i in range(len(chosen_word)):
    list += '_'
print("Welcome to Hangman")
print(list)
game_over=False
while not game_over:
    guessed_letter=input("Guess a letter:").lower()
    for position in range(len(chosen_word)):
        letter = chosen_word[position]
        if letter==guessed_letter:
           list[position]=guessed_letter
    print(list)
    if guessed_letter not in chosen_word:
        lives -= 1
        print(f"Wrong guess! Lives left:{lives}")
        if lives == 0:
            game_over = True
            print("You lose,The word was:",chosen_word)
    if '_' not in list:
        game_over=True
        print("You win")


           


           
