import guessthenumber
import rockpaperscissors
import tictactoe
import Blackjack
import Hangman


def loop():
    print("""
    ▗▖ ▗▖▗▄▄▄▖▗▖    ▗▄▄▖ ▗▄▖ ▗▖  ▗▖▗▄▄▄▖    ▗▄▄▄▖▗▄▖     ▗▄▄▄▖▗▖ ▗▖▗▄▄▄▖    ▗▖  ▗▖▗▄▄▄▖▗▖  ▗▖▗▄▄▄▖     ▗▄▄▖ ▗▄▖ ▗▖  ▗▖▗▄▄▄▖ ▗▄▄▖
    ▐▌ ▐▌▐▌   ▐▌   ▐▌   ▐▌ ▐▌▐▛▚▞▜▌▐▌         █ ▐▌ ▐▌      █  ▐▌ ▐▌▐▌       ▐▛▚▞▜▌  █  ▐▛▚▖▐▌  █      ▐▌   ▐▌ ▐▌▐▛▚▞▜▌▐▌   ▐▌   
    ▐▌ ▐▌▐▛▀▀▘▐▌   ▐▌   ▐▌ ▐▌▐▌  ▐▌▐▛▀▀▘      █ ▐▌ ▐▌      █  ▐▛▀▜▌▐▛▀▀▘    ▐▌  ▐▌  █  ▐▌ ▝▜▌  █      ▐▌▝▜▌▐▛▀▜▌▐▌  ▐▌▐▛▀▀▘ ▝▀▚▖
    ▐▙█▟▌▐▙▄▄▖▐▙▄▄▖▝▚▄▄▖▝▚▄▞▘▐▌  ▐▌▐▙▄▄▖      █ ▝▚▄▞▘      █  ▐▌ ▐▌▐▙▄▄▖    ▐▌  ▐▌▗▄█▄▖▐▌  ▐▌▗▄█▄▖    ▝▚▄▞▘▐▌ ▐▌▐▌  ▐▌▐▙▄▄▖▗▄▄▞▘
    """)
    print(f"Are you ready to play?")
    games = {
        1: "Guess the Number",
        2: "Rock, Paper, Scissors",
        3: "Tic Tac Toe",
        4: "BlackJack",
        5: "Hangman"
    }

    print("\nAvailable Games:")
    for key, value in games.items():
        print(f"{key}. {value}")
    print("Type 'quit' at any time to stop.")
    print(f"type 'exit' at any time to exit to main menu.")

    while True:
        userInput = input("\nPlease enter the number of the game you would like to play: ").lower().replace(" ", "")

        if userInput == "quit":
            print("Thanks for playing! Goodbye!")
            break

        if not userInput.isdigit():
            print("Invalid input. Please enter a number or type 'quit'.")
            continue

        selection = int(userInput)

        if selection in games:
            print(f"\nYou selected: {games[selection]}")
            if selection == 1:
                guessthenumber.loop()
            elif selection == 2:
                rockpaperscissors.loop()
            elif selection == 3:
                tictactoe.loop()
            elif selection == 4:
                Blackjack.loop()
            elif selection == 5:
                Hangman.loop()
        else:
            print("Invalid selection. Try again.")


if __name__ == "__main__":
    loop()
