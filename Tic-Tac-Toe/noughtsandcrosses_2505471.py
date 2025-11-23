import random
import os.path
import json
random.seed()

def draw_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def welcome(board):
    print("Welcome to Noughts and Crosses!")
    draw_board(board)

def initialise_board(board):
    return [[' ' for _ in range(3)] for _ in range(3)]

def get_player_move(board):
    while True:
        try:
            move = int(input("Enter a cell number (1-9): ")) - 1
            row, col = divmod(move, 3)
            if board[row][col] == ' ':
                return row, col
            else:
                print("Cell occupied! Choose another.")
        except (ValueError, IndexError):
            print("Invalid input! Choose a number between 1 and 9.")

def choose_computer_move(board):
    empty_cells = [(r, c) for r in range(3) for c in range(3) if board[r][c] == ' ']
    return random.choice(empty_cells)

def check_for_win(board, mark):
    return any(
        all(board[r][c] == mark for c in range(3)) or
        all(board[c][r] == mark for c in range(3)) for r in range(3)
    ) or all(board[i][i] == mark for i in range(3)) or all(board[i][2 - i] == mark for i in range(3))

def check_for_draw(board):
    return all(board[r][c] != ' ' for r in range(3) for c in range(3))

def play_game(board):
    board = initialise_board(board)
    draw_board(board)
    
    while True:
        row, col = get_player_move(board)
        board[row][col] = 'X'
        draw_board(board)
        if check_for_win(board, 'X'):
            print("You win!")
            return 1
        if check_for_draw(board):
            print("It's a draw!")
            return 0

        row, col = choose_computer_move(board)
        board[row][col] = 'O'
        draw_board(board)
        if check_for_win(board, 'O'):
            print("Computer wins!")
            return -1
        if check_for_draw(board):
            print("It's a draw!")
            return 0

def menu():
    while True:
        choice = input("Choose an option (1-Play, 2-Save, 3-Load, q-Quit): ")
        if choice in ('1', '2', '3', 'q'):
            return choice
        print("Invalid choice! Try again.")

def load_scores():
    if not os.path.exists("leaderboard.txt"):
        return {}
    with open("leaderboard.txt", "r") as file:
        return json.load(file)

def save_score(score):
    name = input("Enter your name: ")
    scores = load_scores()
    scores[name] = scores.get(name, 0) + score
    with open("leaderboard.txt", "w") as file:
        json.dump(scores, file)

def display_leaderboard(leaders):
    print("Leaderboard:")
    for name, score in sorted(leaders.items(), key=lambda x: x[1], reverse=True):
        print(f"{name}: {score}")
