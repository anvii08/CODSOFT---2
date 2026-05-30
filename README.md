# CODSOFT - 2
# Tic-Tac-Toe AI - CodSoft Internship Task 2

An unbeatable Tic-Tac-Toe game built with Python. This project demonstrates the implementation of the Minimax algorithm, utilizing core computer science concepts like recursion and backtracking to create an AI opponent that never loses.

## Features
- Unbeatable AI: The bot explores all possible future moves to ensure it either wins or forces a draw.
- Minimax Algorithm: Directly implements decision theory and game theory logic.
- Command Line Interface: Simple, easy-to-use terminal board for gameplay.

## How It Works
The AI uses the Minimax algorithm to evaluate the board state. It simulates every possible sequence of moves until the game ends. 
- A win for the AI scores `+10`.
- A win for the human scores `-10`.
- A tie scores `0`.
The AI will always choose the path that maximizes its score, while assuming the human will choose the path that minimizes it.

## How to Run
1. Clone this repository to your local machine.
2. Ensure you have Python installed.
3. Open a terminal in the project folder and run:
   ```bash
   python tictactoe.py
