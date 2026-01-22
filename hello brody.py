import random

player_score = 0
computer_score = 0

while True:
    input("Press ENTER to roll the most sigma dice you have ever seen...")

    player_dice = random.choice([1, 2, 3, 4, 5, 6])
    computer_dice = random.choice([1, 2, 3, 4, 5, 6])

    print("\nYou rolled:", player_dice)
    print("Computer rolled:", computer_dice)

    if player_dice > computer_dice:
        print("You win this round!")
        player_score += 1
    elif computer_dice > player_dice:
        print("Computer wins this round!")
        computer_score += 1
    else:
        print("It's a tie!")

    print(f"Score → You: {player_score} | Computer: {computer_score}")

    if input("\nRoll again? (y/n): ").lower() != "y":
        print("Thanks for playing 😎")
        break
