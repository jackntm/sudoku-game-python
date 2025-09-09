import tkinter as tk
import random
from typing import List
import tkinter.messagebox as messagebox

# ================= SUDOKU SOLVER ==================   

class SudokuSolver:
    def solveSudoku(self, board: List[List[str]]) -> None:
        rows = [[False]*10 for _ in range(9)]
        cols = [[False]*10 for _ in range(9)]
        boxes = [[False]*10 for _ in range(9)]

        for i in range(9):
            for j in range(9):
                if board[i][j] != '.':
                    num = int(board[i][j])
                    rows[i][num] = True
                    cols[j][num] = True
                    boxes[(i//3)*3 + j//3][num] = True

        def backtrack(i, j):
            if i == 9: return True
            if j == 9: return backtrack(i+1, 0)
            if board[i][j] != '.': return backtrack(i, j+1)

            nums = list(range(1, 10))
            random.shuffle(nums)  

            b = (i//3)*3 + j//3
            for num in nums:
                if not rows[i][num] and not cols[j][num] and not boxes[b][num]:
                    board[i][j] = str(num)
                    rows[i][num] = cols[j][num] = boxes[b][num] = True
                    if backtrack(i, j+1): return True
                    board[i][j] = '.'
                    rows[i][num] = cols[j][num] = boxes[b][num] = False
            return False

        backtrack(0, 0)

# ================= VALIDATOR ==================
class SudokuValidator:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            rows = set()
            for j in range(9):
                num = board[i][j]
                if num != ".":
                    if num in rows: return False
                    rows.add(num)

        for i in range(9):
            cols = set()
            for j in range(9):
                num = board[j][i]
                if num != ".":
                    if num in cols: return False
                    cols.add(num)

        for bi in range(0, 9, 3):
            for bj in range(0, 9, 3):
                seen = set()
                for i in range(3):
                    for j in range(3):
                        num = board[bi+i][bj+j]
                        if num != ".":
                            if num in seen: return False
                            seen.add(num)
        return True

# ================= GUI GAME ==================
class SudokuGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Game")
        self.solver = SudokuSolver()
        self.validator = SudokuValidator()
        self.board = [["." for _ in range(9)] for _ in range(9)]
        self.cells = [[None]*9 for _ in range(9)]

        frame = tk.Frame(root)
        frame.pack()

        for i in range(9):
            for j in range(9):
                e = tk.Entry(frame, width=2, font=("Arial",18), justify="center")
                e.grid(row=i, column=j, padx=1, pady=1)
                self.cells[i][j] = e

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Full Board", command=self.generate_full_board).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Puzzle", command=self.generate_puzzle).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Solve", command=self.solve).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Check", command=self.check_valid).grid(row=0, column=3, padx=5)

    def update_gui(self):
        for i in range(9):
            for j in range(9):
                val = self.board[i][j]
                self.cells[i][j].delete(0, tk.END)
                if val != '.':
                    self.cells[i][j].insert(0, val)

    def generate_full_board(self):
        self.board = [["." for _ in range(9)] for _ in range(9)]
        self.solver.solveSudoku(self.board)
        self.update_gui()

    def generate_puzzle(self, clues=30):
        self.generate_full_board()
        cells = [(i, j) for i in range(9) for j in range(9)]
        random.shuffle(cells)
        removed = 81 - clues
        for (i, j) in cells:
            if removed == 0: break
            self.board[i][j] = "."
            removed -= 1
        self.update_gui()

    def solve(self):
        for i in range(9):
            for j in range(9):
                val = self.cells[i][j].get()
                self.board[i][j] = val if val else "."
        self.solver.solveSudoku(self.board)
        self.update_gui()

    def check_valid(self):
        for i in range(9):
            for j in range(9):
                val = self.cells[i][j].get()
                self.board[i][j] = val if val else "."
        if self.validator.isValidSudoku(self.board):
            messagebox.showinfo("Check", "Board is valid")
        else:
            messagebox.showerror("Check", "Board is invalid")

if __name__ == "__main__":
    root = tk.Tk()
    game = SudokuGame(root)
    root.mainloop()
