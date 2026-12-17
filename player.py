"""
Class Player - the player in the adventure game.

Stores the player's inventory and health.
"""

class Player():
    """ This class holds all player relevant information"""
    def __init__(self):
        self.__inventory = []
        self.__max_health = 100
        self.__health = 100

    def get_inventory(self):
        """ Returns the player's inventory
        If None, returns a message saying the inventory is empty.
        """
        
        if self.__inventory is None:
            return "Your inventory is empty."
        else:
            return ", ".join(self.__inventory)  # joins the items in the inventory list into a string with ", " as the separator
        
    def add_to_inventory(self, item):
        """ Adds an item to the player's inventory"""
        self.__inventory.append(item)
    
    def remove_from_inventory(self, item):
        """ Removes an item from the player's inventory"""
        if item in self.__inventory:    # if statement should catch an error. any error occuring here should be harmless
            self.__inventory.remove(item)
    
    def full_heal(self):
        """ Fully heals the player"""
        self.__health = self.__max_health
        
    def heal(self, amount):
        """ Heals the player by a certain amount"""
        self.__health += amount
        if self.__health > self.__max_health:
            self.__health = self.__max_health
    
    def take_damage(self, damage):
        """ Reduces the player's health by the damage amount"""
        self.__health -= damage
        if self.__health < 0:
            self.__health = 0
    
    def get_health(self):
        """ Returns the player's current health"""
        return self.__health