import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")

# ==== WARNA ====
LIGHT_BG = "#f2f2f2"
DARK_BG = "#333333"
BTN_LIGHT = "#ffffff"
BTN_DARK = "#555555"
X_COLOR = "#007bff"   # biru
O_COLOR = "#ff3b3b"   # merah
WIN_COLOR = "#00cc66" # hijau

dark_mode = False

root.configure(bg=LIGHT_BG)

current_player = "X"
board = ["_"] * 9
buttons = [[None for _ in range(3)] for _ in range(3)]

score_x = 0
score_o = 0

# =================== MODE GELAP ====================
def toggle_mode():
    global dark_mode
    dark_mode = not dark_mode

    bg = DARK_BG if dark_mode else LIGHT_BG
    btn = BTN_DARK if dark_mode else BTN_LIGHT

    root.configure(bg=bg)
    score_frame.configure(bg=bg)
    control_frame.configure(bg=bg)

    for widget in score_frame.winfo_children():
        widget.configure(bg=bg, fg="white" if dark_mode else "black")

    for i in range(3):
        for j in range(3):
            buttons[i][j].configure(bg=btn)

# =================== UPDATE SKOR ====================
def update_score():
    label_score_x.config(text=f"X: {score_x}")
    label_score_o.config(text=f"O: {score_o}")

# =================== RESET GAME ====================
def reset_board():
    global board, current_player
    board = ["_"] * 9
    current_player = "X"

    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text="", bg=BTN_LIGHT if not dark_mode else BTN_DARK)

# =================== RESET SKOR ====================
def reset_score():
    global score_x, score_o
    score_x = 0
    score_o = 0
    update_score()
    reset_board()

# ================= CEK PEMENANG ====================
def check_winner():
    win_patterns = [
        (0,1,2), (3,4,5), (6,7,8),  # Horizontal
        (0,3,6), (1,4,7), (2,5,8),  # Vertikal
        (0,4,8), (2,4,6)            # Diagonal
    ]
    
    for a, b, c in win_patterns:
        if board[a] == board[b] == board[c] != "_":
            highlight_win(a, b, c)
            return board[a]
    return None

# =========== HIGHLIGHT GARIS KEMENANGAN ============
def highlight_win(a, b, c):
    for index in [a, b, c]:
        r = index // 3
        c = index % 3
        buttons[r][c].configure(bg=WIN_COLOR)

# ================= CEK SERI =======================
def check_draw():
    return "_" not in board

# ================= KETIKA TOMBOL DIKLIK ============
def on_click(i, j):
    global current_player, score_x, score_o

    index = i * 3 + j
    if board[index] != "_":
        return

    # Isi board + GUI
    board[index] = current_player
    buttons[i][j].config(
        text=current_player,
        fg=X_COLOR if current_player == "X" else O_COLOR
    )

    winner = check_winner()
    if winner:
        if winner == "X":
            score_x += 1
        else:
            score_o += 1
        update_score()
        root.after(800, reset_board)
        return

    if check_draw():
        messagebox.showinfo("Seri", "Game Berakhir Seri!")
        reset_board()
        return

    # Ganti pemain
    current_player = "O" if current_player == "X" else "X"


# =================== SCOREBOARD =====================
score_frame = tk.Frame(root, bg=LIGHT_BG)
score_frame.pack(pady=10)

label_score_x = tk.Label(score_frame, text="X: 0", font=("Arial", 16), bg=LIGHT_BG)
label_score_o = tk.Label(score_frame, text="O: 0", font=("Arial", 16), bg=LIGHT_BG)

label_score_x.grid(row=0, column=0, padx=20)
label_score_o.grid(row=0, column=1, padx=20)

# =================== TOMBOL KONTROL =================
control_frame = tk.Frame(root, bg=LIGHT_BG)
control_frame.pack(pady=10)

btn_reset = tk.Button(control_frame, text="Reset Game", command=reset_board, width=12)
btn_reset.grid(row=0, column=0, padx=5)

btn_reset_score = tk.Button(control_frame, text="Reset Skor", command=reset_score, width=12)
btn_reset_score.grid(row=0, column=1, padx=5)

btn_dark = tk.Button(control_frame, text="Mode Gelap", command=toggle_mode, width=12)
btn_dark.grid(row=0, column=2, padx=5)

# =================== GRID TOMBOL GAME ===============
frame = tk.Frame(root, bg=LIGHT_BG)
frame.pack()

for i in range(3):
    for j in range(3):
        btn = tk.Button(
            frame,
            text="",
            font=("Arial", 28),
            width=3,
            height=1,
            bg=BTN_LIGHT,
            command=lambda i=i, j=j: on_click(i, j)
        )
        btn.grid(row=i, column=j, padx=6, pady=6)
        buttons[i][j] = btn

root.mainloop()
