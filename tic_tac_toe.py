#function to display board
def DisplayBoard(gridList):
    for index, row in enumerate(gridList):
        print(" | ".join(row))
        if index < 2:
            print(9*"-")

def CreateGameGrid():
    newGrid = [[str(row*3 + col + 1) for col in range(3)] for row in range(3)]
    return newGrid

def WinnerCheck(gridList) -> bool:
    #checking rows, cols and diagonals for winners
    if gridList[0][0] == gridList[0][1] == gridList[0][2]:
        return True
    elif gridList[1][0] == gridList[1][1] == gridList[1][2]:
        return True
    elif gridList[2][0] == gridList[2][1] == gridList[2][2]:
        return True
    elif gridList[0][0] == gridList[1][0] == gridList[2][0]:
        return True
    elif gridList[0][1] == gridList[1][1] == gridList[2][1]:
        return True
    elif gridList[0][2] == gridList[1][2] == gridList[2][2]:
        return True
    elif gridList[0][0] == gridList[1][1] == gridList[2][2]:
        return True
    elif gridList[0][2] == gridList[1][1] == gridList[2][0]:
        return True
    else:
        return False

def PlayGame():
    #creating X and 0 options
    currentPlayer = {1: "Player 1 (X)", 2: "Player 2 (O)"}
    #creating basic 3x3 grid
    gameGrid = CreateGameGrid()

    #creating dictionary of coordiates
    mainCoordinates = {"1":(0,0), "2":(0,1), "3":(0,2), 
                       "4":(1,0), "5":(1,1), "6":(1,2),
                       "7":(2,0), "8":(2,1), "9":(2,2)}


    turnCounter = 1
    while(True):
        DisplayBoard(gameGrid)
        print("")
        print(f"Now Playing: {currentPlayer[1] if turnCounter % 2 != 0 else currentPlayer[2]}")
        userChoice = input("Please choose an option: ")
        print("")
        if userChoice.isdigit() and int(userChoice) >=1 and int(userChoice) <=9:
            turnCoord = mainCoordinates[userChoice]
            if gameGrid[turnCoord[0]][turnCoord[1]] == "X" or gameGrid[turnCoord[0]][turnCoord[1]] == "O":
                print("This option is already taken")
            else:
                if turnCounter % 2 == 0:
                    gameGrid[turnCoord[0]][turnCoord[1]] = "O"
                else: 
                    gameGrid[turnCoord[0]][turnCoord[1]] = "X"
                if WinnerCheck(gameGrid):
                    print(f"Winner {currentPlayer[1] if turnCounter % 2 != 0 else currentPlayer[2]}!!")
                    DisplayBoard(gameGrid)
                    print("")
                    break
                else:
                    if turnCounter == 9:
                        print("Tie game!")
                        DisplayBoard(gameGrid)
                        print("")
                        break
                    else:
                        turnCounter += 1
        else:
            print("Please Enter a valid option\n")

def main():
    print("")
    print("--- Welcome to Tic-Tac-Toe ---")
    print("Player 1 = 'X' and Player 2 = 'O'")
    print("")

    PlayGame()

if __name__ == "__main__":
    main()