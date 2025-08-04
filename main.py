from game_data import data
import random
from art import logo
from art import vs
def game():
    gameover=False
    cu=0
    c2=random.choice(data)
    while not gameover:
        c1=c2
        print(f"Compare A: {c1["name"]},{c1["description"]},{c1["country"]}")
        print(vs)
        c2 = random.choice(data)
        while c2==c1:
            c2=random.choice(data)
        print(f"Against B: {c2["name"]},{c2["description"]},{c2["country"]}")
        who=(input("Who has more followers? Type 'A' or 'B':")).lower()
        print("\n" * 20)
        if c1["follower_count"]>c2["follower_count"] and who=="a":
            cu+=1
            print(f"You're right! Current score: {cu}.")
        elif c1["follower_count"] > c2["follower_count"] and who == "b":
            print("\n"*50)
            print(f"Sorry, that's wrong. Final score: {cu}")
            gameover=True
        elif c2["follower_count"] > c1["follower_count"] and who == "a":
            print("\n"*50)
            print(f"Sorry, that's wrong. Final score: {cu}")
            gameover = True
        elif c2["follower_count"] > c1["follower_count"] and who == "b":
            cu += 1
            print(f"You're right! Current score: {cu}.")
        else:
            print("Please give the correct input. ")
print(logo)
game()