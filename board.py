"""Canvas widget that draws the 10x10 board, snakes, ladders and tokens."""
import math
import tkinter as tk

from game_logic import LADDERS, SNAKES

TILE_COLORS = ("#fff3b0", "#bde0fe", "#ffc8dd", "#caffbf", "#e2cfff")
SNAKE_COLORS = ("#2e7d32", "#c62828", "#6a1b9a", "#ef6c00")


class BoardCanvas(tk.Canvas):
    def __init__(self, master, players, **kwargs):
        super().__init__(master, highlightthickness=0, **kwargs)
        self.players = players
        self.positions = [p.position for p in players]
        self.cell = 60
        self.left = self.top = 0
        self.bind("<Configure>", lambda _event: self.redraw())

    def cell_center(self, square):
        """Pixel centre of a square. Rows alternate direction (zig-zag)."""
        row, col = divmod(square - 1, 10)
        if row % 2:
            col = 9 - col
        return (self.left + (col + .5) * self.cell,
                self.top + (9 - row + .5) * self.cell)

    def redraw(self):
        width, height = self.winfo_width(), self.winfo_height()
        # 10 rows of tiles plus 0.7 of a row for the start area.
        self.cell = max(10, min(width / 10, height / 10.7))
        self.left = (width - 10 * self.cell) / 2
        self.top = (height - 10.7 * self.cell) / 2
        self.delete("all")
        self._draw_tiles()
        for start, end in LADDERS.items():
            self._draw_ladder(start, end)
        for index, (head, tail) in enumerate(SNAKES.items()):
            self._draw_snake(head, tail, SNAKE_COLORS[index % 4])
        self.draw_tokens()

    def _draw_tiles(self):
        half = self.cell / 2
        font = ("Segoe UI", -max(8, int(self.cell * .2)), "bold")
        for square in range(1, 101):
            x, y = self.cell_center(square)
            self.create_rectangle(x - half, y - half, x + half, y + half,
                                  fill=TILE_COLORS[square % 5], outline="white",
                                  width=2)
            self.create_text(x - half + 4, y - half + 3, anchor="nw",
                             text=str(square), font=font, fill="#263238")
        self.create_text(self.left + 4, self.top + 10.35 * self.cell,
                         anchor="w", text="Start", fill="white",
                         font=("Segoe UI", -max(9, int(self.cell * .28)), "bold"))

    def _draw_ladder(self, start, end):
        x1, y1 = self.cell_center(start)
        x2, y2 = self.cell_center(end)
        length = math.hypot(x2 - x1, y2 - y1)
        # (ox, oy) is a sideways offset that separates the two rails.
        ox = -(y2 - y1) / length * self.cell * .17
        oy = (x2 - x1) / length * self.cell * .17
        rungs = max(3, int(length / (self.cell * .35)))
        for i in range(1, rungs):
            x = x1 + (x2 - x1) * i / rungs
            y = y1 + (y2 - y1) * i / rungs
            self.create_line(x + ox, y + oy, x - ox, y - oy,
                             fill="#a1662f", width=max(2, self.cell * .06))
        for side in (1, -1):
            self.create_line(x1 + side * ox, y1 + side * oy,
                             x2 + side * ox, y2 + side * oy,
                             fill="#6d3f14", width=max(2, self.cell * .08),
                             capstyle="round")

    def _draw_snake(self, head, tail, color):
        x1, y1 = self.cell_center(head)
        x2, y2 = self.cell_center(tail)
        length = math.hypot(x2 - x1, y2 - y1)
        nx, ny = -(y2 - y1) / length, (x2 - x1) / length
        points = []
        for i in range(31):  # a sine wave along the line gives the wiggle
            t = i / 30
            wave = math.sin(t * math.pi * 3) * self.cell * .22
            points.append((x1 + (x2 - x1) * t + nx * wave,
                           y1 + (y2 - y1) * t + ny * wave))
        for i in range(30):  # body gets thinner towards the tail
            width = self.cell * (.22 - .17 * i / 30)
            self.create_line(*points[i], *points[i + 1], fill=color,
                             width=width, capstyle="round")
        r = self.cell * .18
        self.create_oval(x1 - r, y1 - r, x1 + r, y1 + r, fill=color, outline="")
        for dx in (-r * .4, r * .4):
            self.create_oval(x1 + dx - r * .25, y1 - r * .45,
                             x1 + dx + r * .25, y1 + r * .05,
                             fill="white", outline="black")

    def draw_tokens(self):
        self.delete("token")
        r = self.cell * .2
        for index, (player, square) in enumerate(zip(self.players, self.positions)):
            if square == 0:
                x = self.left + (1.4 + index * .6) * self.cell
                y = self.top + 10.35 * self.cell
            else:
                x, y = self.cell_center(square)
                x += (index * 2 - 1) * r * .8  # side by side on a shared tile
                y += self.cell * .12
            self.create_oval(x - r, y - r, x + r, y + r, fill=player.color,
                             outline="white", width=3, tags="token")
            self.create_text(x, y, text=str(index + 1), fill="white", tags="token",
                             font=("Segoe UI", -max(8, int(r)), "bold"))

    def set_position(self, index, square):
        self.positions[index] = square
        self.draw_tokens()
