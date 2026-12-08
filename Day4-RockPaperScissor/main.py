import random
import asciiart

print("Welcome to the game of Rock Paper Scissors\n")

game_choice = ["rock", "paper", "scissors"]
game_images = [asciiart.rock, asciiart.paper, asciiart.scissors]

player_choice = input("Enter your move: ").lower().strip()
computer_choice = random.choice(game_choice)

if player_choice not in game_choice:
    print("Invalid choice! Enter rock, paper or scissors.")

else:
    print(f"\nComputer selected {computer_choice}")
    print(game_images[game_choice.index(computer_choice)])

    print(f"\nYou selected {player_choice}")
    print(game_images[game_choice.index(player_choice)])

    if player_choice == computer_choice:
        print("It's a draw!")

    elif (
        (player_choice == "rock" and computer_choice == "scissors")
        or (player_choice == "paper" and computer_choice == "rock")
        or (player_choice == "scissors" and computer_choice == "paper")
    ):
        print(f"{player_choice} beats {computer_choice}. You win!")

    else:
        print(f"{computer_choice} beats {player_choice}. Computer wins!")