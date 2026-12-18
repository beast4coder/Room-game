import pickle

from rooms import *
from command_parser import Parser
from random import randint
from player import Player

"""
 *  This class is the main class of the "World of Zuul" application. 
 *  "World of Zuul" is a very simple, text based adventure game.  Users 
 *  can walk around some scenery. That's all. It should really be extended 
 *  to make it more interesting!
 * 
 *  To play this game, create an instance of this class and call the "play"
 *  method.
 * 
 *  This main class creates and initialises all the others: it creates all
 *  rooms, creates the parser and starts the game.  It also evaluates and
 *  executes the commands that the parser returns.
"""

class Game():
    """ To play this game, create an instance of this class and call the "play"  method.
    This main class creates and initialises all the others: it creates all
    rooms, creates the parser and starts the game.  It also evaluates and
    executes the commands that the parser returns.
    """
    
    def __init__(self):
        """ Create the game and initialise its internal map, player. """
        self.setup()
        self.__parser = Parser()
        self.__difficulty = "Easy"  # default difficulty level

    def setup(self):
        """ Create all the rooms and link their exits together. """
        # create the rooms
        house = House()
        patio = Patio()
        lawn = Lawn()
        green_house = GreenHouse()
        tool_shed = ToolShed()
        pond = Pond()
        fountain = Fountain()
        fire_pit = FirePit()
        wood_shed = WoodShed()
        old_shed = OldShed()
        overgrown = Overgrown(old_shed)
        
        
        # initialise room exits, must be done after all rooms are created
        house.set_exit("North", patio)
        
        patio.set_exit("North", lawn)
        patio.set_exit("South", house)
        patio.set_exit("East", tool_shed)
        patio.set_exit("West", pond)
        
        lawn.set_exit("North", green_house)
        lawn.set_exit("South", patio)
        lawn.set_exit("East", overgrown)
        lawn.set_exit("West", fire_pit)
        
        green_house.set_exit("South", lawn)
        
        tool_shed.set_exit("West", patio)
        
        pond.set_exit("East", patio)
        pond.set_exit("West", fountain)
        
        fountain.set_exit("East", pond)
        
        fire_pit.set_exit("East", lawn)
        fire_pit.set_exit("West", wood_shed)
        
        wood_shed.set_exit("East", fire_pit)
        
        overgrown.set_exit("West", lawn)
        
        old_shed.set_exit("North", overgrown)
        
        self.__previous_room = None
        self.__current_room = house
        
        # create the player
        self.__player = Player()
        self.__is_fighting = False

    def play(self):
        """ Main play routine.  Loops until end of play """
        self.print_welcome()

        # Enter the main command loop.  Here we repeatedly read commands and
        # execute them until the game is over.
        
        finished = False
        while finished == False:
            command = self.__parser.get_command()
            finished = self.process_command(command)
        print("Thank you for playing.  Good bye.")

    def print_welcome(self):
        """ Print out the opening message for the player """
        print()
        input("Welcome to Jimmy's Garden Adventures!")
        print("'Hey Jimmy! I need a favour please!'")
        print("Your mother leads you through the house to back room by the garden.")
        print("'I used to have this old gnome that I loved, but I can't find it anywhere!'")
        print("'It should be out in the garden somewhere, could you be a dear and get it for me? It should really spruce up the garden!'")
        input("'I know how much you love playing in the garden! Don't worry, I'll be right here if you need me!'")
        print()
        print("Type 'help' if you need help.")
        print()
        print(self.__current_room.get_long_description(self.__difficulty))

    def process_command(self, command):
        """ Given a command, process (that is: execute) the command.

        Parameters
        ----------
        command: Command
            The command to be processed
        
        Returns true If the command ends the game, false otherwise.
        """
        want_to_quit = False

        if command.is_unknown():
            print("I don't know what you mean...")
            return False

        command_word = command.get_command_word()
        if command_word == "Help":
            self.print_help()
        elif command_word == "Go":
            self.go_room(command)
        elif command_word == "Quit":
            want_to_quit = self.quit(command)
        elif command_word == "Inventory":
            print(self.__player.get_inventory())
        elif command_word == "Take":
            if not command.has_second_word():
                print("Take what?")
            else:
                self.__current_room.take_item(command.get_second_word(),  self.__player)
        elif command_word == "Use":
            if not command.has_second_word():
                print("Use what?")
            else:
                self.__current_room.use_item(command.get_second_word(), self.__player)
        elif command_word == "Fight":           # unimplemented, currently not a recognised command
            if self.__current_room.has_enemy():
                # fight logic here
                pass
            else:
                print("There is nothing to fight here.")
        elif command_word == "Flee":            # unimplemented, currently not a recognised command
            if self.__is_fighting:
                if randint(0, 1) == 1: # 50% chance to flee successfully
                    print("You flee the fight")
                    self.__is_fighting = False
                    self.move_to_room(self.__previous_room)
                else:
                    print("You failed to flee!")
            else:
                print("There's nothing to flee.")
        elif command_word == "Save":
            print("Are you sure you want to save the game? (Y/N)")
            if input("> ").strip().capitalize() == "Y":
                print("Saving game...")
                self.save_game()
            else:
                print("Game not saved.")
        elif command_word == "Load":
            print("Are you sure you want to load the game? (Y/N)")
            if input("> ").strip().capitalize() == "Y":
                print("Loading game...")
                self.load_game()
            else:
                print("Game not loaded.")
        elif command_word == "Difficulty":
            if not command.has_second_word():
                print("Your current difficulty level is:", self.__difficulty)
                print("To change the difficulty level, type 'Difficulty Easy' or 'Difficulty Hard'.")
            else:
                self.change_difficulty(command.get_second_word())

        
        
        return want_to_quit

    # implementations of user commands:

    def print_help(self):
        """ Print out some help information. """
        print("You're determined to find the gnome!")
        print()
        print(self.__current_room.get_long_description(self.__difficulty))
        print()
        print("Your command words are:")
        self.__parser.show_commands()

    """
     * Try to in to one direction. If there is an exit, enter the new
     * room, otherwise print an error message.
    """
    def go_room(self, command):
        """ Try to in to one direction. If there is an exit, enter the new
        room, otherwise print an error message.

        Parameters
        ----------
        command: Command
            The command to be processed
        """
        if command.has_second_word() == False:
            # if there is no second word, we don't know where to go...
            print("Go where?")
            return
        
        direction = command.get_second_word()

        # Try to leave current room.
        next_room = self.__current_room.get_exit(direction)
        
        if next_room == None:           # None is a special Python value that says the variable contains nothing
            print("You can't go that way!")
        else:
            self.__previous_room = self.__current_room
            self.__current_room = next_room
            
            self.__current_room.room_entered(self.__player)
            print(self.__current_room.get_long_description(self.__difficulty))
            
    
    def move_to_room(self, room):
        """ Move to the specified room.

        Parameters
        ----------
        room: Room
            The room to move to.
            
        Implemented to allow fleeing from combat.
        """
        
        self.__previous_room = self.__current_room
        self.__current_room = room
        
        self.__current_room.room_entered(self.__player)
        print(self.__current_room.get_long_description(self.__difficulty))

    def quit(self, command):
        """ "Quit" was entered. Check the rest of the command to see whether we really quit the game.

        Parameters
        ----------
        command: Command
            The command to be processed
        
        Returns true, if this command quits the game, false otherwise.
        """
        if command.has_second_word():
            print("Quit what?")
            return False
        else:
            return True  # signal that we want to quit
    
    def save_game(self):
        """Save the current game and connected room objects."""
        with open("saved_game.dat", "wb") as save_file:
            pickle.dump(self, save_file, protocol=pickle.HIGHEST_PROTOCOL)
        print("Game saved.")

    def load_game(self):
        """Load a previously saved game into this Game instance."""
        # if the file doesn't exist, return message and don't crash the game
        try:
            with open("saved_game.dat", "rb") as save_file:             # closes the file automatically outside of the block
                loaded_game = pickle.load(save_file)
        except FileNotFoundError:
            print("No saved game found.")
            return

        # if file is wrong type, return error message and don't crash the game
        if not isinstance(loaded_game, Game):
            raise TypeError("The save file does not contain a Game instance.")

        # wipes and replaces all data within the game object with the loaded game data, restoring saved game state
        self.__dict__.clear()
        self.__dict__.update(loaded_game.__dict__)
        print("Game loaded.")
        print(self.__current_room.get_long_description(self.__difficulty))
    
    def change_difficulty(self, command):
        """ Changes the difficulty level of the game. """
        if command in ["Easy", "Hard"]:
            self.__difficulty = command
            if command == "Easy":
                print("Litte Jimmy needs some help getting around!")
            else:
                print("Jimmy is a big boy now, he can navigate the garden on his own!")
            print("Difficulty changed!")
        else:
            print("That's not a difficulty!")