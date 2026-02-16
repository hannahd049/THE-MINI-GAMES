from drawboard import draw_board, check_turn, check_for_win
import CS2project
import os
def printTitle():
    print("""
      ______ _                   ______                         ______           
     /_  __/(_)_____            /_  __/____ _ _____            /_  __/____   ___ 
      / /  / // ___/  ______     / /  / __ `// ___/  ______     / /  / __ \ / _ |
     / /  / // /__   /_____/    / /  / /_/ // /__   /_____/    / /  / /_/ //  __/
    /_/  /_/ \___/             /_/   \__,_/ \___/             /_/   \____/ \___/ 
    """)
def play():
    spots = [str(i) for i in range(1, 10)]
    turn = 0

    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

    def check_for_tie(spots):
        return all(s in ('X', 'O') for s in spots)

    while True:
        clear_screen()
        printTitle()
        draw_board(spots)
        print(f"Player {(turn % 2) + 1}'s turn: pick a spot (1-9) or 'q' to quit:")

        choice = input().lower().replace(" ", "")
        if choice in ('q', 'quit'):
            print("Returning to main menu...")
            return 'quit'

        if not (choice.isdigit() and 1 <= int(choice) <= 9):
            print("Please enter a number 1-9.")
            input("↳ Press Enter to retry…")
            continue

        index = int(choice) - 1
        if spots[index] in ('X', 'O'):
            print("That spot is already taken.")
            input("↳ Press Enter to retry…")
            continue

        # Place mark
        spots[index] = check_turn(turn)
        turn += 1

        # Check for win
        if check_for_win(spots):
            clear_screen()
            printTitle()
            draw_board(spots)
            winner = ((turn - 1) % 2) + 1
            if winner == 1:
                print("You (Player 1) win!")
                return "win"
            else:
                print("Player 2 wins! You lose.")
                return "loss"

        # Check for tie
        if check_for_tie(spots):
            clear_screen()
            printTitle()
            draw_board(spots)
            print("It's a tie! Cat's Game.")
            return "tie"



def saveScore(name, wins, losses, ties):
    name = name.lower().replace(" ", "")
    scores = []
    updated = False

    if os.path.exists("scores.txt"):
        with open("scores.txt", "r") as score:
            for line in score:
                parts = line.replace(" ", "").split(",")
                playerName = parts[0].lower()
                if playerName == name:
                    try:
                        existingWins = int(parts[1].split(":")[1])
                        existingLosses = int(parts[2].split(":")[1])
                        existingTies = int(parts[3].split(":")[1]) if len(parts) > 3 else 0
                        newWin = existingWins + wins
                        newLoss = existingLosses + losses
                        newTie = existingTies + ties
                        scores.append(f"{name},Wins:{newWin},Losses:{newLoss},Ties:{newTie}\n")
                        updated = True
                    except:
                        continue
                else:
                    scores.append(line if line.endswith("\n") else line + "\n")
    else:
        pass

    if not updated:
        scores.append(f"{name},Wins:{wins},Losses:{losses},Ties:{ties}\n")

    with open("scores.txt", "w") as score:
        score.writelines(scores)


def viewScores(name):
    name = name.lower().replace(" ", "")
    print(f"\nScores for {name}:")

    if os.path.exists("scores.txt"):
        with open("scores.txt", "r") as score:
            found = False
            for line in score:
                parts = line.replace(" ", "").split(",")
                if parts[0].lower() == name:
                    found = True
                    wins = int(parts[1].split(":")[1])
                    losses = int(parts[2].split(":")[1])
                    ties = int(parts[3].split(":")[1])
                    print(f"Total Wins: {wins}, Total Losses: {losses}, Total Ties: {ties}")
                    break
            if not found:
                print("No scores found for this name.")
    else:
        print("No scores file found.")


def loop():
    printTitle()
    name = input("Enter your name: ").lower().replace(" ", "")
    if name in ("exit", "quit"):
        CS2project.loop()
        return

    while True:
        response = input("Would you like to start the game? (yes/no): ").lower().replace(" ", "")
        if response in ("exit", "quit"):
            CS2project.loop()
            return
        if response in ("no", "n"):
            print("Goodbye!")
            return
        if response in ("yes", "y"):
            result = play()
            if result == "win":
                saveScore(name, 1, 0, 0)
            elif result == "loss":
                saveScore(name, 0, 1, 0)
            elif result == "tie":
                saveScore(name, 0, 0, 1)
            if result == 'quit':
                return

            if input("Would you like to view your scores? (yes/no): ").lower().replace(" ", "") in ("yes","y"):
                viewScores(name)

            if input("Would you like to play again? (yes/no): ").lower().replace(" ", "") not in ("yes","y"):
                print("Thanks for playing! Goodbye.")
                return

if __name__ == "__main__":
    loop()
