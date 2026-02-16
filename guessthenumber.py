import random
import CS2project
import os

def printTitle():
    print("""
    ╔═╗╦ ╦╔═╗╔═╗╔═╗  ╔╦╗╦ ╦╔═╗  ╔╗╔╦ ╦╔╦╗╔╗ ╔═╗╦═╗
    ║ ╦║ ║║╣ ╚═╗╚═╗   ║ ╠═╣║╣   ║║║║ ║║║║╠╩╗║╣ ╠╦╝
    ╚═╝╚═╝╚═╝╚═╝╚═╝   ╩ ╩ ╩╚═╝  ╝╚╝╚═╝╩ ╩╚═╝╚═╝╩╚═
    """)

def play():
    L = int(input("Enter the lowest number of your guessing range: "))  
    H = int(input("Enter the highest number of your guessing range: ")) 

    lowestnum = L
    highestnum = H
    answer = random.randint(lowestnum, highestnum)  

    guesses = 0
    running = True
    print(f"Select a number between {lowestnum} and {highestnum} ")

    while running:
        guess = input("Enter your guess: ")
        if guess.isdigit():
            guess = int(guess)
            guesses += 1
            if guess < lowestnum or guess > highestnum:
                print("That number is out of range")
                print(f"Please select a number between {lowestnum} and {highestnum}")
            elif guess < answer:
                print("Too low! Try again!")
            elif guess > answer:
                print("Too high! Try again!")
            else:
                print(f"Correct! The answer was {answer}")
                print(f"Number of guesses: {guesses}")
                running = False
                return "win"  
        else:
            print("Invalid guess entered")
            print(f"Please select a number between {lowestnum} and {highestnum}")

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
    if name.lower() == "exit":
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

                view = input("Would you like to view your scores? (yes/no): ").lower().replace(" ", "")
                if view == "exit":
                    CS2project.loop()
                    return
                if view == "yes":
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
