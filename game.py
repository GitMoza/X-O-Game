from menu import Menu
from board import Board
from player import Player
from feature import clear_screen


class Game:
    def __init__(self):
        self.players = [Player(), Player()]
        self.board = Board()
        self.menu = Menu()
        self.current_player_index = 0

    def setup_players(self):
        for index, player in enumerate(self.players, start=1):
            print(f"Player {index}")
            player.choose_name()
            player.choose_symbol()

    def start_game(self):
        choice = self.menu.display_main_menu()
        if choice == '1':
            self.setup_players()
            self.play_game()
        else:
            self.quit_game()

    def play_game(self):
        while True:
            self.play_turn()
            clear_screen()
            if self.check_win():
                print(
                    f"Congartulations {self.get_current_player()}! YOU WON!")
                choice = self.menu.display_endgame_menu()
                if choice == '1':
                    self.restart_game()
                else:
                    self.quit_game()
                break
            elif self.check_draw():
                print("XXX DRAW! XXX")
                choice = self.menu.display_endgame_menu()
                if choice == '1':
                    self.restart_game()
                else:
                    self.quit_game()
                    break
            self.switch_player()

    def play_turn(self):
        self.board.show_board()
        current_player = self.get_current_player()
        current_symbol = self.get_current_symbol()
        print(f"{current_player}, IT'S YOUR TURN! ")
        print("Choose cell: ")
        while True:
            choice = int(input(""))
            if not (1 <= choice <= 9):
                clear_screen()
                self.board.show_board()
                print(
                    f"Out of range, {current_player}, please choose cell between 1 and 9")
                continue
            if not (self.board.modify_board(choice, current_symbol)):
                clear_screen()
                self.board.show_board()
                print(
                    f"Invalid cell, {current_player}, please choose valid cell")
                continue
            break

    def switch_player(self):
        self.current_player_index ^= 1

    def check_win(self):
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        for combo in win_combinations:
            if (self.board.get_board()[combo[0]] == self.board.get_board()[combo[1]] == self.board.get_board()[combo[2]]):
                return True
        return False

    def check_draw(self):
        return all(not cell.isdigit() for cell in self.board.get_board())
    # general expression (loop on the fly)

    def restart_game(self):
        self.board.reset_board()
        self.current_player_index = 0
        self.play_game()

    def quit_game(self):
        print("Thank you for playing! ")

    def get_current_player(self):
        return self.players[self.current_player_index].get_name()

    def get_current_symbol(self):
        return self.players[self.current_player_index].get_symbol()
