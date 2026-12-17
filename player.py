"""
Class Player - the player in the adventure game.

"Player" represents the player in the game. It stores the player's current location, inventory, stats, etc.
"""

class Player():
    """ This class holds all player relevant information"""
    def __init__(self):
        self.__current_room = None
        self.__inventory = []
        self.__health = 100
        self.__attack = 5
        self.__defense = 5
