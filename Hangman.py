import random
import CS2project 
import os

def printTitle():
    print("""
 ▄         ▄  ▄▄▄▄▄▄▄▄▄▄▄  ▄▄        ▄  ▄▄▄▄▄▄▄▄▄▄▄  ▄▄       ▄▄  ▄▄▄▄▄▄▄▄▄▄▄  ▄▄        ▄ 
▐░▌       ▐░▌▐░░░░░░░░░░░▌▐░░▌      ▐░▌▐░░░░░░░░░░░▌▐░░▌     ▐░░▌▐░░░░░░░░░░░▌▐░░▌      ▐░▌
▐░▌       ▐░▌▐░█▀▀▀▀▀▀▀█░▌▐░▌░▌     ▐░▌▐░█▀▀▀▀▀▀▀▀▀ ▐░▌░▌   ▐░▐░▌▐░█▀▀▀▀▀▀▀█░▌▐░▌░▌     ▐░▌
▐░▌       ▐░▌▐░▌       ▐░▌▐░▌▐░▌    ▐░▌▐░▌          ▐░▌▐░▌ ▐░▌▐░▌▐░▌       ▐░▌▐░▌▐░▌    ▐░▌
▐░█▄▄▄▄▄▄▄█░▌▐░█▄▄▄▄▄▄▄█░▌▐░▌ ▐░▌   ▐░▌▐░▌ ▄▄▄▄▄▄▄▄ ▐░▌ ▐░▐░▌ ▐░▌▐░█▄▄▄▄▄▄▄█░▌▐░▌ ▐░▌   ▐░▌
▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌▐░▌  ▐░▌  ▐░▌▐░▌▐░░░░░░░░▌▐░▌  ▐░▌  ▐░▌▐░░░░░░░░░░░▌▐░▌  ▐░▌  ▐░▌
▐░█▀▀▀▀▀▀▀█░▌▐░█▀▀▀▀▀▀▀█░▌▐░▌   ▐░▌ ▐░▌▐░▌ ▀▀▀▀▀▀█░▌▐░▌   ▀   ▐░▌▐░█▀▀▀▀▀▀▀█░▌▐░▌   ▐░▌ ▐░▌
▐░▌       ▐░▌▐░▌       ▐░▌▐░▌    ▐░▌▐░▌▐░▌       ▐░▌▐░▌       ▐░▌▐░▌       ▐░▌▐░▌    ▐░▌▐░▌
▐░▌       ▐░▌▐░▌       ▐░▌▐░▌     ▐░▐░▌▐░█▄▄▄▄▄▄▄█░▌▐░▌       ▐░▌▐░▌       ▐░▌▐░▌     ▐░▐░▌
▐░▌       ▐░▌▐░▌       ▐░▌▐░▌      ▐░░▌▐░░░░░░░░░░░▌▐░▌       ▐░▌▐░▌       ▐░▌▐░▌      ▐░░▌
 ▀         ▀  ▀         ▀  ▀        ▀▀  ▀▀▀▀▀▀▀▀▀▀▀  ▀         ▀  ▀         ▀  ▀        ▀▀                                                 
    """)

pictures = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """  
]

words = [
    "apple", "banana", "cherry", "grape", "lemon", "orange", "peach", "pear", "plum", "melon",
    "dog", "cat", "fish", "bird", "horse", "cow", "pig", "duck", "goat", "frog",
    "car", "bus", "train", "plane", "boat", "truck", "bike", "van", "scooter", "jeep",
    "chair", "table", "sofa", "bed", "lamp", "clock", "spoon", "fork", "plate", "cup",
    "shirt", "pants", "shoes", "hat", "coat", "sock", "scarf", "glove", "skirt", "dress",
    "sun", "moon", "star", "rain", "snow", "wind", "cloud", "storm", "sky", "fog",
    "tree", "leaf", "grass", "flower", "bush", "root", "branch", "stick", "log", "seed",
    "ball", "game", "jump", "run", "walk", "kick", "hit", "throw", "catch", "play",
    "red", "blue", "green", "yellow", "black", "white", "pink", "gray", "purple", "brown",
    "book", "pen", "pencil", "bag", "paper", "ruler", "eraser", "desk", "board", "bell",
    "milk", "bread", "rice", "egg", "cake", "meat", "corn", "soup", "salt", "cheese"
]


class Hangman:
    def __init__(self):
        self.word = random.choice(words)
        self.display = ["_" for _ in self.word]
        self.guesses = 0
        self.wrongGuesses = 0
        self.guessedLetters = set()

    def show(self):
        print(pictures[self.wrongGuesses])
        print(f"The word is: {' '.join(self.display)}")

    def getWord(self, guess):
        return [i for i in range(len(self.word)) if self.word[i] == guess]

    def update(self, idx, letter):
        for i in idx:
            self.display[i] = letter

    def checkGuess(self, guess):
        if guess in self.word:
            self.update(self.getWord(guess), guess)
        else:
            self.wrongGuesses += 1

    def checkForWin(self):
        if "".join(self.display) == self.word:
            print(pictures[self.wrongGuesses])  
            print("You WIN!")
            return True
        if self.wrongGuesses >= len(pictures) - 1:
            print(pictures[self.wrongGuesses])
            print("Game Over! The word was:", self.word)
            return True
        return False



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

    wins = 0
    losses = 0

    while True:
        response = input("Would you like to start the game? (yes/no): ").lower().replace(" ", "")
        if response == "exit":
            CS2project.loop()
            return
        elif response == "no":
            print("Goodbye!")
            return
        elif response == "yes":
            while True:
                word = Hangman()
                while True:
                    word.show()
                    guess = input("Guess a letter: ").lower().replace(" ", "")
                    if guess == "exit":
                        CS2project.loop()
                        return
                    if len(guess) != 1 or not guess.isalpha():
                        print("Enter a single valid letter!")
                        continue
                    word.checkGuess(guess)
                    word.guesses += 1
                    if word.checkForWin():
                        print("This game took", word.guesses, "guesses!")
                        if "".join(word.display) == word.word:
                            wins += 1
                            saveScore(name, 1, 0 ,0)
                        else:
                            losses += 1
                            saveScore(name, 0, 1 ,0)
                        break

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
                if restart != "yes":
                    saveScore(name, wins, losses)
                    print("Thanks for playing! Goodbye.")
                    return

if __name__ == "__main__":
    loop()
