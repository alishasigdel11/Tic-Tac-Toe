from noughtsandcrosses_studentID import *

def main():
    board = [['1', '2', '3'],
             ['4', '5', '6'],
             ['7', '8', '9']]

    welcome(board)
    total_score = 0
    while True:
        choice = menu()
        if choice == '1':
            score = play_game(board)
            total_score += score
            print(f'Your current score is: {total_score}')
        elif choice == '2':
            save_score(total_score)
        elif choice == '3':
            leader_board = load_scores()
            display_leaderboard(leader_board)
        elif choice == 'q':
            print('Thank you for playing Noughts and Crosses!')
            print('Goodbye!')
            break

if __name__ == '__main__':
    main()
