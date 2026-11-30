import tkinter as tk
from tkinter import messagebox
import tic_tac_toe as gameLogic


#Background game grid
backgroundGameGrid = gameLogic.CreateGameGrid()
turnCounter = 1

#window options
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("500x500")


# Status label above the board
statusLabel = tk.Label(root, text="Player 1 (X)'s Turn", font=("Arial", 14, "bold"))
statusLabel.pack(pady=10)

#instruction frame
instrucionFrame = tk.Frame(root)
instrucionFrame.pack(pady=5)

welcomeTitle = tk.Label(instrucionFrame, text="Welcome to Tic-Tac-Toe",font=("Helvetica", 14))
welcomeTitle.pack()
playerLabels = tk.Label(instrucionFrame, text="Player 1 = 'X' and Player 2 = 'O'", font=("Helvetica",10))
playerLabels.pack()

#Board game frame
boardGameFrame = tk.Frame(root)
boardGameFrame.pack(expand=True)


def on_button_click(row, col):
    global turnCounter, backgroundGameGrid

    # Check if spot is already taken in your data grid
    if backgroundGameGrid[row][col] in ("X", "O"):
        statusLabel.config(text="This option is already taken!")
        return

    # Determine current symbol
    symbol = "O" if turnCounter % 2 == 0 else "X"

    # Update BOTH grids at the exact same coordinates
    backgroundGameGrid[row][col] = symbol
    buttonGrid[row][col].config(text=symbol)

    # Reuse your WinnerCheck function!
    if gameLogic.WinnerCheck(backgroundGameGrid):
        winner = "Player 2 (O)" if symbol == "O" else "Player 1 (X)"
        messagebox.showinfo("Game Over", f"Winner: {winner}!!")
        reset_game()
    elif turnCounter == 9:
        messagebox.showinfo("Game Over", "Tie game!")
        reset_game()
    else:
        turnCounter += 1
        next_player = "Player 2 (O)" if turnCounter % 2 == 0 else "Player 1 (X)"
        statusLabel.config(text=f"{next_player}'s Turn")

def reset_game():
    global turnCounter, backgroundGameGrid
    backgroundGameGrid = gameLogic.CreateGameGrid()
    turnCounter = 1
    statusLabel.config(text="Player 1 (X)'s Turn")
    for r in range(3):
        for c in range(3):
            buttonGrid[r][c].config(text="")



#displaying game grid
buttonGrid = []
for row in range(3):
    row_buttons = []
    for col in range(3):
        btn = tk.Button(
            boardGameFrame,
            text="",
            font=("Arial", 24, "bold"),
            width=4,
            height=2,
            command=lambda r=row, c=col: on_button_click(r, c)
        )
        btn.grid(row=row, column=col)
        row_buttons.append(btn)
    buttonGrid.append(row_buttons)

root.mainloop()