"""UPDATE THE GAME LATTER"""
import random

print("Welcome To Word Guessing Game")

word = ("BMW","TOYATA","HYNDAI","FORD")
s_word = random.choice(word)

lenth = len(s_word)

print("*" * lenth, "Find the Missing Word")

g_word = ["*"] * lenth
count = 0

for i in range(8):

    while True:
        user_input = input("Enter the letter :").lower().strip()

        if len(user_input) == 1:
            break
        else:
            print("Enter one letter at a time !")
            continue

    if user_input in g_word:
        print(
            "You have alredy guessed the number ,you still have",
            8 - (i + 1),
            "chances"
        )

    elif user_input in s_word:
        for x in range(len(s_word)):
            if s_word[x] == user_input:
                g_word[x] = user_input

        count += 1

        final_word = "".join(g_word)

        print(final_word)

        if final_word == s_word:
            print("Congrats You Win")
            break

    elif i <= 6:
        print(
            "OOPS ! better luck on next try,you still have",
            8 - (i + 1),
            "chances"
        )

    else:
        print("Better Luck On Next Game")