"""Snake & Ladder Game - run this file. Developer: Anayat Ali Khan."""
import tkinter as tk
from tkinter import messagebox, ttk

from board import BoardCanvas
from game_logic import Game

BG, PANEL, TEXT, ACCENT = "#14213d", "#ffffff", "#14213d", "#fca311"
# Pip positions on a 3x3 grid for every dice face.
PIPS = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)],
        4: [(0, 0), (2, 0), (0, 2), (2, 2)],
        5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)],
        6: [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)]}


class SnakeLadderApp:
    def __init__(self, root):
        self.root = root
        self.job = None  # pending animation callback, cancelled on restart
        root.title("Snake & Ladder - Pynexia Tech")
        root.geometry("1000x720")
        root.minsize(820, 640)
        root.configure(bg=BG)
        self._build_ui()
        self.new_game()
        root.bind("<space>", lambda _event: self.roll())

    def _build_ui(self):
        style = ttk.Style()
        style.theme_use("clam")
        for name, color in (("Roll.TButton", ACCENT), ("New.TButton", "#e5e5e5")):
            style.configure(name, background=color, foreground=TEXT,
                            font=("Segoe UI", 13, "bold"), padding=8)
            style.map(name, background=[("disabled", "#bbbbbb"),
                                        ("active", "#ffd166")])

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.board = BoardCanvas(self.root, Game().players, bg=BG,
                                 width=600, height=640)
        self.board.grid(row=0, column=0, sticky="nsew", padx=16, pady=16)

        side = tk.Frame(self.root, bg=PANEL, width=310, padx=16, pady=12)
        side.grid(row=0, column=1, sticky="ns", padx=(0, 16), pady=16)
        side.grid_propagate(False)
        side.columnconfigure(0, weight=1)
        side.rowconfigure(8, weight=1)  # history panel takes the spare space

        def label(row, size=11, weight="normal", **options):
            widget = tk.Label(side, bg=PANEL, fg=TEXT,
                              font=("Segoe UI", size, weight), **options)
            widget.grid(row=row, column=0, sticky="ew", pady=2)
            return widget

        label(0, 19, "bold", text="Snake & Ladder")
        self.turn_label = label(1, 14, "bold")
        self.position_labels = [label(2, anchor="w"), label(3, anchor="w")]
        self.dice = tk.Canvas(side, width=120, height=120, bg=PANEL,
                              highlightthickness=0)
        self.dice.grid(row=4, column=0, pady=6)
        self.roll_button = ttk.Button(side, text="Roll Dice", style="Roll.TButton",
                                      command=self.roll)
        self.roll_button.grid(row=5, column=0, sticky="ew")
        self.status = label(6, wraplength=270, height=2)
        label(7, 11, "bold", text="Game history", anchor="w")
        self.history = tk.Listbox(side, font=("Segoe UI", 10), fg=TEXT,
                                  bg="#f1f3f5", relief="flat", height=4)
        self.history.grid(row=8, column=0, sticky="nsew")
        ttk.Button(side, text="Restart Game", style="New.TButton",
                   command=self.new_game).grid(row=9, column=0, sticky="ew",
                                               pady=(10, 0))

    def new_game(self):
        if self.job:
            self.root.after_cancel(self.job)
            self.job = None
        self.game = Game()
        self.board.players = self.game.players
        self.board.positions = [0, 0]
        self.board.redraw()
        self.draw_dice(1)
        self.history.delete(0, "end")
        self.status.config(text="Press Roll Dice or the space bar to begin.")
        self.roll_button.state(["!disabled"])
        self.refresh_panel()

    def refresh_panel(self):
        player = self.game.current_player
        self.turn_label.config(text=f"{player.name}'s turn", fg=player.color)
        for label, p in zip(self.position_labels, self.game.players):
            where = p.position or "Start"
            label.config(text=f"●  {p.name}:  {where}", fg=p.color)

    def draw_dice(self, value):
        self.dice.delete("all")
        self.dice.create_rectangle(8, 8, 112, 112, fill="white",
                                   outline=TEXT, width=4)
        for col, row in PIPS[value]:
            x, y = 33 + col * 27, 33 + row * 27
            self.dice.create_oval(x - 9, y - 9, x + 9, y + 9,
                                  fill=TEXT, outline="")

    def roll(self):
        if self.roll_button.instate(["disabled"]):
            return  # a turn is animating, or the game has ended
        self.roll_button.state(["disabled"])
        self.status.config(text="Rolling...")
        self.animate_dice(10)

    def animate_dice(self, frames):
        value = self.game.roll_dice()
        self.draw_dice(value)
        if frames:
            self.job = self.root.after(60, self.animate_dice, frames - 1)
            return
        # The last face shown is the value that is actually played.
        index = self.game.current
        result = self.game.play_turn(value)
        path = list(range(result["start"] + 1, result["landed"] + 1))
        self.animate_token(index, path, result)

    def animate_token(self, index, path, result):
        if path:
            self.board.set_position(index, path.pop(0))
            self.job = self.root.after(170, self.animate_token, index, path, result)
        else:
            self.job = self.root.after(250, self.finish_turn, index, result)

    def finish_turn(self, index, result):
        self.job = None
        self.board.set_position(index, result["final"])
        name, roll = result["player"].name, result["roll"]
        start, landed, final = result["start"], result["landed"], result["final"]
        messages = {
            "move": f"{name} rolled {roll}: {start or 'Start'} to {final}",
            "snake": f"{name} rolled {roll}: snake! {landed} down to {final}",
            "ladder": f"{name} rolled {roll}: ladder! {landed} up to {final}",
            "blocked": f"{name} rolled {roll}: needs exactly {100 - start}",
        }
        message = messages[result["event"]]
        self.status.config(text=message)
        self.history.insert(0, message)  # newest entry on top
        self.refresh_panel()

        if self.game.winner:
            self.turn_label.config(text=f"{name} wins!")
            if messagebox.askyesno("We have a winner",
                                   f"{name} reached 100 and wins!\n\nPlay again?"):
                self.new_game()
        else:
            self.roll_button.state(["!disabled"])


def main():
    root = tk.Tk()
    SnakeLadderApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
