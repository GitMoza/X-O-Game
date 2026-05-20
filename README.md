# ❌⭕ XO Game (Tic-Tac-Toe)
A terminal-based Tic-Tac-Toe game built with Python using Object-Oriented Programming.

## 🎮 How to Play

1. Clone the repository:
```bash
git clone https://github.com/GitMoza/XO-Game.git
cd XO-Game
```

2. Run the game:
```bash
python main.py
```

3. Players take turns entering a cell number (1-9):
```
7 | 8 | 9
---------
4 | 5 | 6
---------
1 | 2 | 3
```

## 🗂️ Project Structure
```
xo-game/
├── main.py        # Entry point
├── game.py        # Game logic and turn management
├── board.py       # Board display and validation
├── player.py      # Player attributes
└── menu.py        # Menu interface
```

## 🧱 OOP Structure
- **Board** — manages the grid, validates moves, displays the board
- **Player** — holds player name and symbol
- **Menu** — handles the main menu interface
- **Game** — ties everything together, manages turns and win conditions

## 🛠️ Built With
- Python 3
- No external libraries — standard library only
