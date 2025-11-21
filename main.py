# N-Queens Problem Solver 
def print_board(board, n): 
    """Prints the chessboard with queens.""" 
    for i in range(n): 
        row = "" 
        for j in range(n): 
            row += "Q " if board[i][j] == 1 else ". " 
        print(row) 
    print() 
 
 
def is_safe(board, row, col, n): 
    """Check if placing a queen at (row, col) is safe.""" 
    # Check this column on upper side 
    for i in range(row): 
        if board[i][col] == 1: 
            return False 
 
    # Check upper-left diagonal 
    i, j = row - 1, col - 1 
    while i >= 0 and j >= 0: 
        if board[i][j] == 1: 
            return False 
        i -= 1 
        j -= 1 
 
    # Check upper-right diagonal 
    i, j = row - 1, col + 1 
    while i >= 0 and j < n: 

        if board[i][j] == 1: 
            return False 
        i -= 1 
        j += 1 
 
    return True 
 
 
def solve_n_queens(board, row, n): 
    """Backtracking function to place queens.""" 
    if row == n: 
        print("✅ One possible solution:") 
        print_board(board, n) 
        return True  # Found at least one solution 
 
    res = False 
    for col in range(n): 
        if is_safe(board, row, col, n): 
            board[row][col] = 1  # Place queen 
            res = solve_n_queens(board, row + 1, n) or res 
            board[row][col] = 0  # Backtrack 
 
    return res 
 
 
def n_queens_game(): 
    print("=== N-Queens Problem ===") 
    n = int(input("Enter the number of queens (e.g., 4 or 8): ")) 
 
    board = [[0 for _ in range(n)] for _ in range(n)] 
 
    if not solve_n_queens(board, 0, n): 
        print("❌ No solution exists for this board size.") 
    else: 
        print("🎯 All possible solutions displayed above.") 
 
 
 
# Run the game 
if __name__ == "__main__": 
    n_queens_game() 
 
 

