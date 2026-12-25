"""Game rules only (no GUI code), so they can be tested on their own."""
import random

BOARD_SIZE = 100

# Dictionaries map a start square to the square the player is moved to.
SNAKES = {16: 6, 47: 26, 49: 11, 62: 19, 87: 24, 93: 73, 95: 75, 98: 78}
LADDERS = {1: 38, 4: 14, 9: 31, 21: 42, 28: 84, 36: 44, 51: 67, 71: 91, 80: 100}


class Player:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.position = 0  # 0 means "at start, not on the board yet"


class Game:
    def __init__(self, names=("Player 1", "Player 2"), rng=None):
        colors = ("#1565c0", "#d81b60")
        self.players = [Player(n, c) for n, c in zip(names, colors)]
        self.rng = rng or random.Random()
        self.current = 0
        self.winner = None

    @property
    def current_player(self):
        return self.players[self.current]

    def roll_dice(self):
        return self.rng.randint(1, 6)

    def play_turn(self, value):
        """Move the current player by `value` and report what happened."""
        if self.winner:
            raise RuntimeError("The game is over. Start a new game.")
        if not 1 <= value <= 6:
            raise ValueError("Dice value must be from 1 to 6.")

        player = self.current_player
        start = player.position
        landed = start + value
        event = "move"

        if landed > BOARD_SIZE:  # exact roll needed: stay where you are
            landed, final, event = start, start, "blocked"
        elif landed in SNAKES:
            final, event = SNAKES[landed], "snake"
        elif landed in LADDERS:
            final, event = LADDERS[landed], "ladder"
        else:
            final = landed

        player.position = final
        if final == BOARD_SIZE:
            self.winner = player
        else:
            self.current = (self.current + 1) % len(self.players)

        return {"player": player, "roll": value, "start": start,
                "landed": landed, "final": final, "event": event}
