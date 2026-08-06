import random

print("rock,paper, scissor")

choice=["rock","paper","scissor"]

while True:
    user=input("enter choice:").lower()

    if user not in choice :
        print("please enter a valid choice")

    else:
        computer = random.choice(choice)
        print("computer choice:",computer)

        if user==computer:
            print(" its tie")

        elif (user=="rock" and computer=="scissor"):
            print("you win!!")

        elif (user=="paper" and computer=="rock"):
            print("you win")

        elif (user=="scissor" and computer=="paper"):
            print("you win")

        else:
            print("you lose!!")


