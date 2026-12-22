# Bonus Task: Mastermind (Graphical Interface with Tkinter)
# Supports both Auto mode (vs Computer) and Manual mode (2 Players).

import tkinter as tk
from tkinter import messagebox

from mastermind import (
    CODE_LENGTH,
    COLOR_CODES,
    COLORS,
    MAX_ATTEMPTS,
    evaluate_guess,
    generate_secret_code,
)

BG_DARK = "#1e272e"
BG_PANEL = "#2f3640"
BG_SLOT = "#3d4652"
FG_LIGHT = "#f5f6fa"
FG_MUTED = "#bdc3c7"
ACCENT = "#00a8ff"
EXACT_COLOR = "#111111"
MISPLACED_COLOR = "#f5f6fa"
EMPTY_CLUE = "#4b5563"


class MastermindApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mastermind - Lab 2 Bonus")
        self.root.configure(bg=BG_DARK)
        self.root.resizable(False, False)

        self.mode = tk.StringVar(value="auto")
        self.phase = "play"  # "setup" (manual secret entry), "play", or "over"
        self.secret = []
        self.current_row = 0
        self.current_input = []
        self.history = []

        self.secret_canvases = []
        self.row_peg_canvases = []
        self.row_clue_canvases = []
        self.row_clue_labels = []

        self._build_ui()
        self._bind_keys()
        self.start_new_game()

    def _build_ui(self):
        # Header & mode controls
        top_frame = tk.Frame(self.root, bg=BG_DARK, padx=16, pady=10)
        top_frame.pack(fill="x")

        tk.Label(
            top_frame,
            text="MASTERMIND",
            font=("Helvetica", 18, "bold"),
            bg=BG_DARK,
            fg=FG_LIGHT,
        ).pack(side="left")

        mode_frame = tk.Frame(top_frame, bg=BG_DARK)
        mode_frame.pack(side="right")

        tk.Radiobutton(
            mode_frame,
            text="Auto (vs CPU)",
            variable=self.mode,
            value="auto",
            command=self.start_new_game,
            bg=BG_DARK,
            fg=FG_LIGHT,
            selectcolor=BG_PANEL,
            activebackground=BG_DARK,
            activeforeground=FG_LIGHT,
            font=("Helvetica", 10, "bold"),
        ).pack(side="left", padx=4)

        tk.Radiobutton(
            mode_frame,
            text="Manual (2P)",
            variable=self.mode,
            value="manual",
            command=self.start_new_game,
            bg=BG_DARK,
            fg=FG_LIGHT,
            selectcolor=BG_PANEL,
            activebackground=BG_DARK,
            activeforeground=FG_LIGHT,
            font=("Helvetica", 10, "bold"),
        ).pack(side="left", padx=4)

        # Status bar
        self.status_label = tk.Label(
            self.root,
            text="",
            font=("Helvetica", 11),
            bg=BG_PANEL,
            fg=ACCENT,
            pady=8,
            padx=12,
        )
        self.status_label.pack(fill="x", padx=16, pady=(0, 8))

        # Secret code display row
        secret_frame = tk.Frame(self.root, bg=BG_PANEL, padx=12, pady=8)
        secret_frame.pack(fill="x", padx=16, pady=(0, 8))

        tk.Label(
            secret_frame,
            text="SECRET CODE:",
            font=("Helvetica", 10, "bold"),
            bg=BG_PANEL,
            fg=FG_MUTED,
            width=13,
            anchor="w",
        ).pack(side="left")

        for _ in range(CODE_LENGTH):
            cv = tk.Canvas(secret_frame, width=36, height=36, bg=BG_PANEL, highlightthickness=0)
            cv.pack(side="left", padx=6)
            self.secret_canvases.append(cv)

        # Board (10 rows)
        board_frame = tk.Frame(self.root, bg=BG_PANEL, padx=12, pady=8)
        board_frame.pack(fill="x", padx=16, pady=(0, 8))

        for r in range(MAX_ATTEMPTS):
            row_frame = tk.Frame(board_frame, bg=BG_PANEL)
            row_frame.pack(fill="x", pady=2)

            tk.Label(
                row_frame,
                text=f"{r + 1:2d}.",
                font=("Helvetica", 10, "bold"),
                bg=BG_PANEL,
                fg=FG_MUTED,
                width=3,
                anchor="e",
            ).pack(side="left", padx=(0, 6))

            peg_row = []
            for _ in range(CODE_LENGTH):
                cv = tk.Canvas(row_frame, width=32, height=32, bg=BG_PANEL, highlightthickness=0)
                cv.pack(side="left", padx=4)
                peg_row.append(cv)
            self.row_peg_canvases.append(peg_row)

            clue_cv = tk.Canvas(row_frame, width=36, height=32, bg=BG_PANEL, highlightthickness=0)
            clue_cv.pack(side="left", padx=(14, 6))
            self.row_clue_canvases.append(clue_cv)

            clue_lbl = tk.Label(
                row_frame,
                text="",
                font=("Helvetica", 9),
                bg=BG_PANEL,
                fg=FG_MUTED,
                width=14,
                anchor="w",
            )
            clue_lbl.pack(side="left")
            self.row_clue_labels.append(clue_lbl)

        # Color palette buttons
        palette_frame = tk.Frame(self.root, bg=BG_DARK, padx=16, pady=6)
        palette_frame.pack(fill="x")

        tk.Label(
            palette_frame,
            text="Pick colors (or press R/G/B/Y/O/P):",
            font=("Helvetica", 9),
            bg=BG_DARK,
            fg=FG_MUTED,
        ).pack(anchor="w", pady=(0, 4))

        btn_row = tk.Frame(palette_frame, bg=BG_DARK)
        btn_row.pack(fill="x")

        for code in COLOR_CODES:
            name, hex_color = COLORS[code]
            fg = "#111111" if code in ("Y", "G") else "#ffffff"
            btn = tk.Button(
                btn_row,
                text=f"{code}\n{name}",
                bg=hex_color,
                fg=fg,
                activebackground=hex_color,
                font=("Helvetica", 9, "bold"),
                width=7,
                relief="raised",
                bd=2,
                command=lambda c=code: self.add_color(c),
            )
            btn.pack(side="left", padx=3, expand=True, fill="x")

        # Action controls
        ctrl_frame = tk.Frame(self.root, bg=BG_DARK, padx=16, pady=10)
        ctrl_frame.pack(fill="x")

        self.submit_btn = tk.Button(
            ctrl_frame,
            text="Submit Guess",
            command=self.submit,
            bg="#27ae60",
            fg="#ffffff",
            font=("Helvetica", 10, "bold"),
            padx=10,
            pady=5,
        )
        self.submit_btn.pack(side="left", padx=(0, 6))

        tk.Button(
            ctrl_frame,
            text="Undo",
            command=self.undo_color,
            bg=BG_SLOT,
            fg=FG_LIGHT,
            font=("Helvetica", 10),
            padx=8,
            pady=5,
        ).pack(side="left", padx=4)

        tk.Button(
            ctrl_frame,
            text="Clear",
            command=self.clear_input,
            bg=BG_SLOT,
            fg=FG_LIGHT,
            font=("Helvetica", 10),
            padx=8,
            pady=5,
        ).pack(side="left", padx=4)

        tk.Button(
            ctrl_frame,
            text="New Game",
            command=self.start_new_game,
            bg=ACCENT,
            fg="#ffffff",
            font=("Helvetica", 10, "bold"),
            padx=10,
            pady=5,
        ).pack(side="right")

        tk.Button(
            ctrl_frame,
            text="Give Up",
            command=self.give_up,
            bg="#c0392b",
            fg="#ffffff",
            font=("Helvetica", 10),
            padx=8,
            pady=5,
        ).pack(side="right", padx=6)

        # Clue legend footer
        footer = tk.Label(
            self.root,
            text="Clues: Black dot = Exact (right color & spot)   |   White dot = Right color, wrong spot",
            font=("Helvetica", 8),
            bg=BG_DARK,
            fg=FG_MUTED,
            pady=4,
        )
        footer.pack(fill="x", padx=16, pady=(0, 6))

    def _bind_keys(self):
        for code in COLOR_CODES:
            self.root.bind(code.lower(), lambda _e, c=code: self.add_color(c))
            self.root.bind(code.upper(), lambda _e, c=code: self.add_color(c))
        self.root.bind("<BackSpace>", lambda _e: self.undo_color())
        self.root.bind("<Return>", lambda _e: self.submit())

    def _draw_peg(self, canvas, color_code=None, hidden=False, highlight=False):
        canvas.delete("all")
        w = int(canvas["width"])
        h = int(canvas["height"])
        pad = 3

        if hidden:
            canvas.create_oval(pad, pad, w - pad, h - pad, fill="#222a33", outline=ACCENT, width=2)
            canvas.create_text(w // 2, h // 2, text="?", fill=ACCENT, font=("Helvetica", 12, "bold"))
        elif color_code is None:
            outline = ACCENT if highlight else "#576574"
            canvas.create_oval(pad, pad, w - pad, h - pad, fill=BG_SLOT, outline=outline, width=2 if highlight else 1)
        else:
            _, hex_color = COLORS[color_code]
            canvas.create_oval(pad, pad, w - pad, h - pad, fill=hex_color, outline="#ffffff", width=1)
            fg = "#111111" if color_code in ("Y", "G") else "#ffffff"
            canvas.create_text(w // 2, h // 2, text=color_code, fill=fg, font=("Helvetica", 9, "bold"))

    def _draw_clues(self, canvas, exact=0, misplaced=0, active=False):
        canvas.delete("all")
        pegs = [EXACT_COLOR] * exact + [MISPLACED_COLOR] * misplaced
        while len(pegs) < CODE_LENGTH:
            pegs.append(EMPTY_CLUE)

        coords = [(4, 3, 15, 14), (20, 3, 31, 14), (4, 18, 15, 29), (20, 18, 31, 29)]
        for (x1, y1, x2, y2), fill in zip(coords, pegs):
            outline = "#95a5a6" if fill == EXACT_COLOR else "#2c3e50"
            if not active and fill == EMPTY_CLUE:
                fill = BG_SLOT
            canvas.create_oval(x1, y1, x2, y2, fill=fill, outline=outline, width=1)

    def _refresh_board(self):
        # Secret row
        if self.phase == "setup":
            for i in range(CODE_LENGTH):
                code = self.current_input[i] if i < len(self.current_input) else None
                self._draw_peg(self.secret_canvases[i], color_code=code, highlight=(i == len(self.current_input)))
        elif self.phase == "play":
            for i in range(CODE_LENGTH):
                self._draw_peg(self.secret_canvases[i], hidden=True)
        else:
            for i in range(CODE_LENGTH):
                code = self.secret[i] if i < len(self.secret) else None
                self._draw_peg(self.secret_canvases[i], color_code=code)

        # Guess rows
        for r in range(MAX_ATTEMPTS):
            if r < len(self.history):
                guess, exact, misplaced = self.history[r]
                for c in range(CODE_LENGTH):
                    self._draw_peg(self.row_peg_canvases[r][c], color_code=guess[c])
                self._draw_clues(self.row_clue_canvases[r], exact, misplaced, active=True)
                self.row_clue_labels[r].config(text=f"{exact} exact, {misplaced} color", fg=FG_LIGHT)
            elif r == self.current_row and self.phase == "play":
                for c in range(CODE_LENGTH):
                    code = self.current_input[c] if c < len(self.current_input) else None
                    self._draw_peg(
                        self.row_peg_canvases[r][c],
                        color_code=code,
                        highlight=(c == len(self.current_input)),
                    )
                self._draw_clues(self.row_clue_canvases[r], active=False)
                self.row_clue_labels[r].config(text="<- current", fg=ACCENT)
            else:
                for c in range(CODE_LENGTH):
                    self._draw_peg(self.row_peg_canvases[r][c], color_code=None)
                self._draw_clues(self.row_clue_canvases[r], active=False)
                self.row_clue_labels[r].config(text="", fg=FG_MUTED)

    def start_new_game(self):
        self.current_row = 0
        self.current_input = []
        self.history = []

        if self.mode.get() == "auto":
            self.secret = generate_secret_code()
            self.phase = "play"
            self.submit_btn.config(text="Submit Guess")
            self.status_label.config(
                text=f"Auto Mode: Crack the {CODE_LENGTH}-color code in {MAX_ATTEMPTS} attempts!",
                fg=ACCENT,
            )
        else:
            self.secret = []
            self.phase = "setup"
            self.submit_btn.config(text="Lock Secret")
            self.status_label.config(
                text="Manual Mode — Player 1: Choose 4 secret colors and click 'Lock Secret'.",
                fg="#f1c40f",
            )

        self._refresh_board()

    def add_color(self, code):
        if self.phase == "over":
            return
        if len(self.current_input) < CODE_LENGTH:
            self.current_input.append(code)
            self._refresh_board()

    def undo_color(self):
        if self.phase == "over":
            return
        if self.current_input:
            self.current_input.pop()
            self._refresh_board()

    def clear_input(self):
        if self.phase == "over":
            return
        self.current_input = []
        self._refresh_board()

    def submit(self):
        if self.phase == "over":
            return

        if len(self.current_input) != CODE_LENGTH:
            self.status_label.config(
                text=f"Please pick all {CODE_LENGTH} colors before submitting.",
                fg="#e74c3c",
            )
            return

        if self.phase == "setup":
            self.secret = list(self.current_input)
            self.current_input = []
            self.phase = "play"
            self.submit_btn.config(text="Submit Guess")
            self.status_label.config(
                text="Secret locked! Player 2: Try to crack the code!",
                fg=ACCENT,
            )
            self._refresh_board()
            return

        guess = list(self.current_input)
        exact, misplaced = evaluate_guess(self.secret, guess)
        self.history.append((guess, exact, misplaced))
        self.current_input = []
        self.current_row += 1

        if exact == CODE_LENGTH:
            self.phase = "over"
            self.status_label.config(
                text=f"YOU WIN! Cracked {' '.join(self.secret)} in {self.current_row} attempt(s)!",
                fg="#2ecc71",
            )
            self._refresh_board()
            messagebox.showinfo(
                "Victory!",
                f"Congratulations! You cracked the secret code {' '.join(self.secret)} in {self.current_row} attempt(s)!",
            )
            return

        if self.current_row >= MAX_ATTEMPTS:
            self.phase = "over"
            self.status_label.config(
                text=f"GAME OVER! Secret code was: {' '.join(self.secret)}",
                fg="#e74c3c",
            )
            self._refresh_board()
            messagebox.showinfo(
                "Game Over",
                f"Out of attempts! The secret code was: {' '.join(self.secret)}",
            )
            return

        self.status_label.config(
            text=f"Attempt {self.current_row}: {exact} exact, {misplaced} right color wrong spot.",
            fg=FG_LIGHT,
        )
        self._refresh_board()

    def give_up(self):
        if self.phase != "play":
            return
        self.phase = "over"
        self.status_label.config(
            text=f"Revealed! Secret code was: {' '.join(self.secret)}",
            fg="#e67e22",
        )
        self._refresh_board()


def main():
    root = tk.Tk()
    MastermindApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
