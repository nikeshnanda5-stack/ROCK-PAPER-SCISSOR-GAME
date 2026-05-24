
import random
choices = ["rock", "paper", "scissors"]
while True:
    computer = random.choice(choices)
    player = input("enter your choice (rock, paper, scissors): ")
    if player == computer:
        print("same choice , nobody wins")
    elif player == "rock" and computer == "scissors":
        print("PLAYER WINS")
    elif player == "paper"and computer == "scissors":
        print("COMPUTER WINS")
    elif player == "scissors" and computer == "paper":
        print("PLAYER WINS")
    elif player == "scissors" and computer == "rock":
        print("COMPUTER WINS")
    elif player == "rock" and computer == "paper":
        print("COMPUTER WINS")
    elif player == "paper" and computer == "rock":
        print("PLAYER WINS")
    else:
        break




















    

