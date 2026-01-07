def printBoard():
    b = ""
    for i in range(len(board)):
        b += board[i] + " "
        if (i + 1) % 3 == 0:
            b += "\n"
    print(b)

standardMode = False
standardMode = True if input("Would you like to play standard mode? Y/N ").upper() == "Y" else False
sv = []
board = []
for i in range(9): board.append("*")
winCheck = False
turn = 0

while winCheck == False:
    turn += 1
    pc = "O" if (turn % 2) == 0 else "X"
    xo = int(input("Enter a number: ")) - 1
    sv.append(xo)
    if (len(sv) > 6) and standardMode == False:
        board[sv.pop(0)] = "*"
    if board[xo] == "*":
        board[xo] = pc
    else:
        turn -= 1
        continue
    printBoard()
    for i in range(len(board)):
        if board[(xo//3) * 3] == board[(xo//3 * 3) + 1] == board[(xo//3 * 3) + 2] != "*":
            winCheck = True
        if board[(xo % 3)] == board[(xo % 3) + 3] == board[(xo % 3) + 6] != "*":
            winCheck = True
        if board[0] == board[4] == board[8] != "*":
            winCheck = True
        if board[6] == board[4] == board[2] != "*":
            winCheck = True

if winCheck == True:
    print(pc, "Wins!")
else:
    print("Draw!")