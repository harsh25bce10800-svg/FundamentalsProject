import math 
 
board = [] 
for _ in range(9): 
    board.append(" ") 
print(board) 
 
# Guide board to show positions 
def print_position_guide(): 
    print("\nPosition Guide:") 
    print(" 0 | 1 | 2 ") 
    print("-----------") 
    print(" 3 | 4 | 5 ") 
    print("-----------") 
    print(" 6 | 7 | 8 \n") 
 
def print_board(): 
    print("\nCurrent Board:") 
    for i in range(3): 
        print(board[3*i], "|", board[3*i+1], "|", board[3*i+2]) 
        if i < 2: 
            print("----------") 
    print() 
 
def available_moves_alternative(b): 
    moves = [] 
    for i, spot in enumerate(b): 
        if spot == " ": 
            moves.append(i) 
    return moves 
 
def winner(b): 
    win_conditions = [ 
        [0,1,2], [3,4,5], [6,7,8], 
        [0,3,6], [1,4,7], [2,5,8], 
        [0,4,8], [2,4,6] 
    ] 
    for a, b1, c in win_conditions: 
        if board[a] == board[b1] == board[c] and board[a] != " ": 
            return board[a] 
    return None 
 
def is_full(b): 
    return " " not in b 
 
def minimax(b, is_maximizing): 
    win = winner(b) 
    if win == "O": return 1 
    if win == "X": return -1 
    if is_full(b): return 0 
 
    if is_maximizing: 
        best = -math.inf 
        for move in available_moves_alternative(b): 
            b[move] = "O" 
            score = minimax(b, False) 
            b[move] = " " 
            best = max(best, score) 
        return best 
    else: 
        best = math.inf 
        for move in available_moves_alternative(b): 
            b[move] = "X" 
            score = minimax(b, True) 
            b[move] = " " 
            best = min(best, score) 
        return best 
 
def best_move(): 
    best_score = -math.inf 
    move = None 
    for m in available_moves_alternative(board): 
        board[m] = "O" 
        score = minimax(board, False) 
        board[m] = " " 
        if score > best_score: 
            best_score = score 
            move = m 
    return move 
 
print("Tic Tac Toe — You are X, AI is O") 
print_position_guide() 
 
# ------------------------------------- 
# Ask user who wants to play first 
# ------------------------------------- 
choice = input("Do you want to play first?\n1 = Yes (User 
first)\n2 = No (AI first)\nEnter: ") 
 
if choice == "2": 
    ai = best_move() 
    board[ai] = "O" 
    print(f"\nAI played first at position {ai}") 
 
# ------------------------------------------------- 
# Main Game Loop 
# ------------------------------------------------- 
while True: 
    print_board() 
 
    # USER MOVE 
    user = int(input("Enter your move (0-8): ")) 
    if user not in range(9) or board[user] != " ": 
        print("Invalid move. Try again.") 
        continue 
 
    board[user] = "X" 
 
    if winner(board) == "X": 
        print_board() 
        print("              You win!") 
        break 
 
    if is_full(board): 
        print_board() 
        print("It's a tie!") 
        break 
 
    # AI MOVE 
    ai = best_move() 
    board[ai] = "O" 
    print(f"\nAI played at position {ai}") 
 
    if winner(board) == "O": 
        print_board() 
        print("       AI wins!") 
        break 
 
    if is_full(board): 
        print_board() 
        print("It's a tie!") 
        break 
