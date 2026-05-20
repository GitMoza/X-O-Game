from feature import clear_screen


class Menu:

    def display_main_menu(self):
        print("Welcome to the X0 game ")
        self.startgame_options()
        while True:
            choice = input("Enter your choice (1 or 2): ")
            if choice == '1' or choice == '2':
                clear_screen()
                break
            clear_screen()
            print("Invalid choice")
            self.startgame_options()

        return choice

    def display_endgame_menu(self):
        print("Game over!  ")
        self.endgame_options()
        while True:
            choice = input("Enter your choice (1 or 2): ")
            if choice == '1' or choice == '2':
                clear_screen()
                break
            clear_screen()
            print("Invalid choice")
            self.endgame_options()
        return choice

    def endgame_options(self):
        print("1. Restart the game")
        print("2. End game")

    def startgame_options(self):
        print("1. Start the game")
        print("2. Quit the game")

    def validate_choice():
        pass
