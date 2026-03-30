def print_board(board):
    """Print the Sudoku board in a readable format"""
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            
            if j == 8:
                print(board[i][j])
            else:
                print(board[i][j], end=" ")


def find_empty(board):
    """Find the next empty cell (represented by 0)"""
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)    # row, col
    return None


def is_valid(board, num, pos):
    """Check if a number can be placed at position pos = (row, col)"""
    row, col = pos
    
    # Check row
    for j in range(9):
        if board[row][j] == num and col != j:
            return False
    
    # Check column
    for i in range(9):
        if board[i][col] == num and row != i:
            return False
    
    # Check 3x3 box
    box_x = col // 3
    box_y = row // 3
    
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False
    
    return True


def solve_sudoku(board):
    """
    Solve Sudoku using backtracking
    Returns True if solved, False if unsolvable
    The board is modified in-place
    """
    # Find next empty cell
    find = find_empty(board)
    
    # No empty cells left → puzzle is solved
    if not find:
        return True
    
    row, col = find
    
    # Try numbers 1 through 9
    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num
            
            # Try to solve the rest recursively
            if solve_sudoku(board):
                return True
            
            # If we reach here → this number didn't work
            # Backtrack
            board[row][col] = 0
    
    # No number worked → this puzzle has no solution (or we made wrong choice earlier)
    return False


# ────────────────────────────────────────────────
#                   Example Usage
# ────────────────────────────────────────────────

if __name__ == "__main__":
    
    # 0 represents empty cells
    puzzle = [
        [9, 0, 0, 0, 7, 2, 0, 8, 5],
        [0, 0, 1, 0, 0, 0, 2, 0, 6],
        [0, 5, 0, 6, 0, 3, 0, 7, 0],
        [5, 8, 0, 9, 0, 4, 0, 6, 1],
        [0, 0, 6, 0, 0, 5, 8, 0, 0],
        [1, 3, 4, 0, 0, 6, 0, 0, 2],
        [0, 0, 0, 0, 5, 1, 0, 0, 3],
        [7, 0, 8, 0, 6, 0, 0, 0, 0],
        [0, 0, 5, 0, 4, 0, 0, 0, 0]
    ]

    print("Original puzzle:")
    print_board(puzzle)
    print("\n")

    if solve_sudoku(puzzle):
        print("Solved puzzle:")
        print_board(puzzle)
    else:
        print("No solution exists")