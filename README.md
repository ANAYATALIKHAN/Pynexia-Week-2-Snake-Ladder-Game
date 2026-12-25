# Snake & Ladder Game — Python Board Game Simulation

A two-player desktop version of Snake & Ladder built with Python and Tkinter.

**Developer:** Anayat Ali Khan
**Program:** Pynexia Tech — Python Programming, Cohort 12
**Assignment:** Week 2 — Snake & Ladder Game

## Features
- Colorful, resizable 10×10 board numbered 1–100
- 8 snakes and 9 ladders
- Two players with distinct tokens
- Animated dice (1–6) and step-by-step token movement
- Exact roll needed to reach 100
- Turn indicator, live positions and game history
- Winner popup and restart option

## Technologies
Python 3, Tkinter, `random`, `unittest`

## Installation
1. Install Python 3.8 or newer from python.org (on Windows, tick "Add Python to PATH").
2. Linux only: `sudo apt install python3-tk`
3. Get the code: `git clone https://github.com/YOUR-USERNAME/Snake-Ladder-Game.git`

No `pip install` is needed.

## How to run
```bash
cd Snake-Ladder-Game
python main.py        # use python3 on macOS/Linux
```

## How to play
Players take turns pressing **Roll Dice** (or the space bar). Land at the foot of a ladder to climb; land on a snake's head to slide down. A roll that would pass 100 is skipped. The first to reach exactly 100 wins. A 6 does not give an extra turn.

## Project files
| File | What it does |
|---|---|
| `main.py` | Opens the window, handles buttons, animation, history and the winner popup |
| `game_logic.py` | The rules: players, dice, snakes, ladders, turns and winning |
| `board.py` | Draws the squares, snakes, ladders and player tokens |
| `test_game_logic.py` | Automatically checks the rules |
| `requirements.txt` | States that no extra packages are needed |

## Testing
Automated: `python -m unittest -v`

Manual:
1. Start the app and roll; the turn should pass to the other player.
2. Check that a ladder moves you up and a snake moves you down.
3. Press **Restart Game** during an animation; both players should return to Start.
4. Finish a game; the popup should appear and offer a new game.
5. Resize the window; the board should scale.

## Screenshots
![Game board](screenshots/gameplay.png)

## Upload to GitHub
1. Create a **public** repository named `Snake-Ladder-Game` on github.com, without a README.
2. In the project folder run:
```bash
git init
git add .
git commit -m "Add Snake and Ladder game"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Snake-Ladder-Game.git
git push -u origin main
```

## Developer
Anayat Ali Khan — Islamabad, Pakistan
