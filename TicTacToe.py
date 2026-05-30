
# Human is 'X', Bot is 'O'


board = [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']

def show_board():

    print(board[0], "|", board[1], "|", board[2])
    print("---------")
    print(board[3], "|", board[4], "|", board[5])
    print("---------")
    print(board[6], "|", board[7], "|", board[8])
    print("\n")

def check_win(mark):

    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Columns
        [0, 4, 8], [2, 4, 6]             # Diagonals
    ]
    for w in wins:
        if board[w[0]] == board[w[1]] == board[w[2]] == mark:
            return True
    return False

def check_tie():

    for spot in board:
        if spot == ' ':
            return False
    return True

def minimax(is_bot_turn):

    if check_win('O'): return 10   # Bot wins
    if check_win('X'): return -10  # Human wins
    if check_tie(): return 0       # Tie game


    if is_bot_turn == True:
        best_score = -1000
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'               # Make a test move
                score = minimax(False)       # Guess human's next move
                board[i] = ' '               # Undo the test move (Backtracking)
                if score > best_score:
                    best_score = score
        return best_score


    else:
        best_score = 1000
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'               
                score = minimax(True)        
                board[i] = ' '               
                if score < best_score:
                    best_score = score
        return best_score

def get_best_move():
    best_score = -1000
    best_index = 0
    
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '
            
            if score > best_score:
                best_score = score
                best_index = i
                
    return best_index

# --- Main Game Loop ---
print("Welcome to Tic-Tac-Toe! Positions are 0 to 8.")
show_board()

while True:

    move = int(input("Enter your move (0-8): "))
    
    if board[move] != ' ':
        print("Spot taken! Try again.")
        continue
        
    board[move] = 'X'
    show_board()
    

    if check_win('X'):
        print("You win!")
        break
    if check_tie():
        print("It's a tie!")
        break
        
    # 2. Bot Move
    print("Bot is thinking...")
    bot_move = get_best_move()
    board[bot_move] = 'O'
    show_board()
    
    # Check if bot won or tied
    if check_win('O'):
        print("Bot wins! Minimax is unbeatable.")
        break
    if check_tie():
        print("It's a tie!")
        break