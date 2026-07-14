import random

options = ("rock", "paper", "scissors")

running = True
while running:
    player = None
    computer = random.choice(options)
    
    while player not in options:

        player = input("Enter a choice (rock, paper, scissors): ")

    print(f"player : {player}")
    print(f"computer : {computer}")
    if player == computer:
        print("It's a tie!")
    elif player == "scissors" and computer == "paper":
        print("You Win!")
    elif player == "rock" and computer == "scissors":
        print("You Win!")

    elif player == "paper" and computer == "rock":
        print("You Win!")

    else:
        print("You Loose!")

    play_again = input("play again? (Y/N): ").lower()
    if not play_again == 'y':
        running = False

print("Thanks for playing!")