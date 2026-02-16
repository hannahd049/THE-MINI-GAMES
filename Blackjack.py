import random
import CS2project
import os
def printTitle():
    print("""
   __    _                         
  /  )  //         /             / 
 /--<  // __.  _. /_  o __.  _. /_ 
/___/_</_(_/|_(__/ <_/_(_/|_(__/ <_
                    /              
                  -'               
""")

def play():
    while True:
        playerIn = True
        dealerIn = True
        doubleDownUsed = False

        deck = [
            "2♠", "3♠", "4♠", "5♠", "6♠", "7♠", "8♠", "9♠", "10♠", "J♠", "Q♠", "K♠", "A♠",
            "2♥", "3♥", "4♥", "5♥", "6♥", "7♥", "8♥", "9♥", "10♥", "J♥", "Q♥", "K♥", "A♥",
            "2♦", "3♦", "4♦", "5♦", "6♦", "7♦", "8♦", "9♦", "10♦", "J♦", "Q♦", "K♦", "A♦",
            "2♣", "3♣", "4♣", "5♣", "6♣", "7♣", "8♣", "9♣", "10♣", "J♣", "Q♣", "K♣", "A♣"
        ]

        playerHand = []
        dealerHand = []
        dealCard = lambda turn: turn.append(deck.pop(deck.index(random.choice(deck))))

        def cardValue(card):
            if card[:-1].isdigit():
                return int(card[:-1])
            elif card[0] in 'JQK':
                return 10
            elif card[0] == 'A':
                return 11
            return 0

        def total(turn):
            total = sum(cardValue(card) for card in turn)
            aceCount = sum(1 for card in turn if card[0] == 'A')
            while total > 21 and aceCount > 0:
                total -= 10
                aceCount -= 1
            return total

        def revealDealerHand():
            return [dealerHand[0], "X"] if len(dealerHand) == 2 else dealerHand

        for _ in range(2):
            dealCard(dealerHand)
            dealCard(playerHand)

        # blackjack21
        if total(playerHand) == 21 and len(playerHand) == 2:
            print(f"\nYou have: {' '.join(playerHand)} (Total: 21)")
            print(f"Dealer hand: {' '.join(dealerHand)} (Total: {total(dealerHand)})")
            print("Blackjack! You win!")
            return "win"
        elif total(dealerHand) == 21 and len(dealerHand) == 2:
            print(f"\nYou have: {' '.join(playerHand)} (Total: {total(playerHand)})")
            print(f"Dealer hand: {' '.join(dealerHand)} (Total: 21)")
            print("Dealer has Blackjack! Dealer wins!")
            return "loss"

        else:
            while playerIn or dealerIn:
                print(f"\nDealer Hand: {revealDealerHand()}")
                print(f"You have: {' '.join(playerHand)} (Total: {total(playerHand)})")

                if playerIn:
                    if len(playerHand) == 2:
                        action = input("1: Stay | 2: Hit | 3: Double Down\n")
                    else:
                        action = input("1: Stay | 2: Hit\n")
                    if action == '2':
                        dealCard(playerHand)
                        if total(playerHand) > 21:
                            print(f"\nFinal hands:")
                            print(f"Dealer hand: {' '.join(dealerHand)} (Total: {total(dealerHand)})")
                            print(f"Your hand: {' '.join(playerHand)} (Total: {total(playerHand)})")
                            print("Bust! You lose.")
                            playerIn = False
                            return "loss"
                    elif action == '3' and len(playerHand) == 2:
                        dealCard(playerHand)
                        print(f"You doubled down and received: {playerHand[-1]}")
                        playerIn = False
                        doubleDownUsed = True

                    else:
                        playerIn = False

                if dealerIn:
                    if total(dealerHand) > 16:
                        dealerIn = False
                    else:
                        dealCard(dealerHand)

            print("\nFinal hands:")
            print(f"Dealer hand: {' '.join(dealerHand)} (Total: {total(dealerHand)})")
            print(f"Your hand: {' '.join(playerHand)} (Total: {total(playerHand)})")

            if total(playerHand) > 21:
                print("Dealer wins!")
                return "loss"
            elif total(dealerHand) > 21 or total(playerHand) > total(dealerHand):
                print("You win!" if not doubleDownUsed else "You win with a double down!")
                return "win"
            elif total(playerHand) < total(dealerHand):
                print("Dealer wins!")
                return "loss"
            else:
                print("Standoff! (Tie)")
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
                elif result == "tie":
                    saveScore(name, 0, 0, 1)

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
