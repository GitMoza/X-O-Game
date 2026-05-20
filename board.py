class Board:

    def __init__(self):
        self.__board = [str(i) for i in range(1, 10)]
        # list comprehension

    def show_board(self):
        for i in range(0, 9, 3):
            print('|'.join(self.__board[i:i+3]))
            # join() method is a string method that concatenate iterables into a single string, using a specific separator between each element
            # The iterables must be iterables of strings.
            if (i < 6):
                print("-"*5)

    def modify_board(self, cell, value):
        if self.is_valid_move(cell):
            self.__board[cell-1] = value
            return True
        return False

    def is_valid_move(self, cell):
        return self.__board[cell-1].isdigit()
    # solid principles, single responsibility principle

    def reset_board(self):
        self.__init__()

    def get_board(self):
        return self.__board
