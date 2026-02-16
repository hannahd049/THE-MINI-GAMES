import random
import CS2project
import os

def printTitle():
    print("""
    ▗▄▄▖  ▄▄▄  ▗▞▀▘ █  ▄         ▗▄▄▖ ▗▞▀▜▌▄▄▄▄  ▗▞▀▚▖ ▄▄▄          ▗▄▄▖▗▞▀▘ ▄   ▄▄▄  ▄▄▄  ▄▄▄   ▄▄▄ ▄▄▄ 
    ▐▌ ▐▌█   █ ▝▚▄▖ █▄▀          ▐▌ ▐▌▝▚▄▟▌█   █ ▐▛▀▀▘█            ▐▌   ▝▚▄▖ ▄  ▀▄▄  ▀▄▄  █   █ █   ▀▄▄  
    ▐▛▀▚▖▀▄▄▄▀      █ ▀▄         ▐▛▀▘      █▄▄▄▀ ▝▚▄▄▖█             ▝▀▚▖     █  ▄▄▄▀ ▄▄▄▀ ▀▄▄▄▀ █   ▄▄▄▀ 
    ▐▌ ▐▌           █  █         ▐▌        █                       ▗▄▄▞▘     █                          
                                           ▀                                                           
    """)

def play():
    options = ("rock", "paper", "scissors")
    player = None
    computer = random.choice(options)

    while player not in options:
        player = input("Enter a choice (rock, paper, or scissors): ").lower().replace(" ", "")

    print(f"Player: {player}")
    print(f"Computer: {computer}")

    if player == computer:
        print("It's a tie!")
        return "tie"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You win!")
        return "win"
    else:
        print("You lose!")
        return "loss"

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
    if name == "exit":
        CS2project.loop()
        return

    while True:
        response = input("Would you like to start the game? (yes/no): ").lower().replace(" ", "")
        if response == "exit":
            CS2project.loop()
            return
        elif response == "yes":
            while True:
                result = play()
                if result == "win":
                    saveScore(name, 1, 0 ,0)
                elif result == "loss":
                    saveScore(name, 0, 1 ,0)
                elif result == "tie":
                    saveScore(name, 0, 0, 1)

                view = input("Would you like to view your scores? (yes/no): ").lower().replace(" ", "")
                if view == "exit":
                    CS2project.loop()
                    return
                elif view == "yes":
                    viewScores(name)

                restart = input("Would you like to play again? or exit to main menu? (yes/exit): ").lower().replace(" ", "")
                if restart == "exit":
                    CS2project.loop()
                    return
                if restart != "yes" and restart != "y":
                    print("Thanks for playing! Goodbye.")
                    return

if __name__ == "__main__":
    loop()
