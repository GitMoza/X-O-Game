from feature import clear_screen


class Player:
    def __init__(self):
        self.__name = ""
        self.__symbol = ""

    def choose_name(self):
        while True:
            self.__name = input(
                "Enter your name [ letters only ] [Max. length: 20 characters]: ")
            # if (not any(char.isdigit() for char in self.name)) and (len(self.name) <= 20):
            # We can also use this alternative line of code, where we used any() function with the string method isdigit() to return True as soon as it finds first digit.
            if self.__name.isalpha() and (len(self.__name) <= 20):
                # isalpha() is a string method that returns true if all characters in the string are letters
                clear_screen()
                break
            clear_screen()
            print("Invalid name")

    def choose_symbol(self):

        while True:
            self.__symbol = input(
                f"Mr./Mrs.{self.__name}, Please enter a symbol to play with [ single letter ]: ")
            if self.__symbol.isalpha() and len(self.__symbol) == 1:
                clear_screen()
                break
            clear_screen()
            print("Invalid symbol ")

    def get_name(self):
        return self.__name

    def get_symbol(self):
        return self.__symbol
