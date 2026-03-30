import tkinter as tk
from tkinter import messagebox
import copy


# ========================== SUDOKU SOLVER LOGIC ==========================
def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None


def is_valid(board, num, pos):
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
    find = find_empty(board)
    if not find:
        return True
    row, col = find
    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num
            if solve_sudoku(board):
                return True
            board[row][col] = 0
    return False


# ========================== EXAMPLE PUZZLE ==========================
EXAMPLE_PUZZLE = [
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


# ========================== FULLY RESIZABLE TKINTER GUI ==========================
class SudokuGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sudoku Solver")
        self.root.resizable(True, True)          # Fully adjustable
        self.root.minsize(650, 750)
        self.root.configure(bg="#f0f0f0")

        self.entries = [[None for _ in range(9)] for _ in range(9)]

        self.create_widgets()
        self.root.bind("<Configure>", self.on_resize)
        self.root.after(100, self.load_example)   # auto-load puzzle

    def create_widgets(self):
        main_frame = tk.Frame(self.root, padx=30, pady=20, bg="#f0f0f0")
        main_frame.pack(fill="both", expand=True)

        tk.Label(main_frame, text="Sudoku Solver", font=("Arial", 28, "bold"),
                 bg="#f0f0f0", fg="#0066cc").pack(pady=10)

        self.grid_frame = tk.Frame(main_frame, bd=10, relief="ridge", bg="#222")
        self.grid_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Make grid expand evenly in both directions
        for i in range(9):
            self.grid_frame.rowconfigure(i, weight=1)
            self.grid_frame.columnconfigure(i, weight=1)

        for i in range(9):
            for j in range(9):
                bg_color = "#ffffff" if (i // 3 + j // 3) % 2 == 0 else "#e8e8e8"
                entry = tk.Entry(self.grid_frame, width=3, font=("Arial", 26, "bold"),
                                 justify="center", bg=bg_color, relief="solid", bd=2)
                entry.grid(row=i, column=j, padx=(2 if j % 3 != 0 else 5),
                           pady=(2 if i % 3 != 0 else 5), sticky="nsew")
                vcmd = (self.root.register(self.validate_input), "%P")
                entry.config(validate="key", validatecommand=vcmd)
                self.entries[i][j] = entry

        btn_frame = tk.Frame(main_frame, bg="#f0f0f0")
        btn_frame.pack(pady=20)
        tk.Button(btn_frame, text="Load Example", command=self.load_example,
                  width=15, height=2, font=("Arial", 11, "bold"), bg="#2196F3", fg="white").grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="Solve", command=self.solve,
                  width=15, height=2, font=("Arial", 11, "bold"), bg="#4CAF50", fg="white").grid(row=0, column=1, padx=10)
        tk.Button(btn_frame, text="Clear", command=self.clear,
                  width=15, height=2, font=("Arial", 11, "bold"), bg="#f44336", fg="white").grid(row=0, column=2, padx=10)
        tk.Button(btn_frame, text="Quit", command=self.root.quit,
                  width=15, height=2, font=("Arial", 11, "bold"), bg="#666").grid(row=0, column=3, padx=10)

    def validate_input(self, value):
        return value == "" or (value.isdigit() and 1 <= int(value) <= 9)

    def load_example(self):
        self.clear()
        for i in range(9):
            for j in range(9):
                if EXAMPLE_PUZZLE[i][j] != 0:
                    self.entries[i][j].insert(0, str(EXAMPLE_PUZZLE[i][j]))

    def clear(self):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)

    def solve(self):
        board = [[int(self.entries[i][j].get() or 0) for j in range(9)] for i in range(9)]
        board_to_solve = copy.deepcopy(board)
        if solve_sudoku(board_to_solve):
            for i in range(9):
                for j in range(9):
                    self.entries[i][j].delete(0, tk.END)
                    self.entries[i][j].insert(0, str(board_to_solve[i][j]))
            messagebox.showinfo("Solved!", "Sudoku solved successfully!")
        else:
            messagebox.showerror("No Solution", "This puzzle has no valid solution.")

    def on_resize(self, event=None):
        """Scale grid perfectly when resizing horizontally OR vertically"""
        if event and event.widget != self.root:
            return

        width = self.root.winfo_width()
        height = self.root.winfo_height()

        # Calculate available space (accounting for padding, title, buttons)
        available_w = width - 160
        available_h = height - 300

        cell_size = max(45, min(available_w // 9, available_h // 9))
        font_size = max(18, cell_size // 3)

        for i in range(9):
            for j in range(9):
                self.entries[i][j].config(
                    font=("Arial", font_size, "bold"),
                    width=cell_size // 12 + 1
                )

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = SudokuGUI()
    app.run()