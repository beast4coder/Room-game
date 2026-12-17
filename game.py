from room import Room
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
        """ Create the game and initialise its internal map. """
        self.create_rooms()
        self.__parser = Parser()

    def create_rooms(self):
        """ Create all the rooms and link their exits together. """
        # create the rooms
        house = Room("in the house with your mother. You can see the garden through the backdoor")
        patio = Room("on the patio. The garden feels bigger out here.")
        lawn = Room("on the lawn. The grass is tall and wet, it's like navigating through a jungle!")
        green_house = Room("in the greenhouse. It's hot and humid. It doesn't seem like it's been tended in a long time. Most vegetables are rotting, the carrots look tiny, only the lettuce is untouched and it's barely enough to feed a rabbit.")
        tool_shed = Room("in at the new tool shed. It's locked. You remember your dad struggling to build that hose pipe on the wall. He always came in drenched.")
        pond = Room("by the pond. The water has stopped flowing. It's green and murky. I bet the frogs love it though.")
        fountain = Room("by the fountain. The water is flowing, but it's splashing everywhere. It looks like something is blocking the water from flowing properly.")
        fire_pit = Room("by the fire pit. Piled up with old paper and cardboard. They look like they'd go up in flames in no time.")
        wood_shed = Room("by the wood shed. It's got kindling, cut logs and large logs dad never cut. He always brought home more than he could use.")
        #overgrown_patch ?? tbd
        old_shed = Room("finally by the old shed. It's locked. And the lock looks out of reach.")
        
        
        # initialise room exits
        house.set_exit("north", patio)
        
        patio.set_exit("north", lawn)
        patio.set_exit("south", house)
        patio.set_exit("east", tool_shed)
        patio.set_exit("west", pond)
        
        lawn.set_exit("north", green_house)
        lawn.set_exit("south", patio)
        #lawn.set_exit("east", overgrown_patch)
        lawn.set_exit("west", fire_pit)
        
        green_house.set_exit("south", lawn)
        
        tool_shed.set_exit("west", patio)
        
        pond.set_exit("east", patio)
        pond.set_exit("west", fountain)
        
        fountain.set_exit("east", pond)
        
        fire_pit.set_exit("east", lawn)
        fire_pit.set_exit("west", wood_shed)
        
        wood_shed.set_exit("east", fire_pit)
        
        #overgrown_patch.set_exit("west", lawn)
        #overgrown_patch.set_exit("south", old_shed)
        
        #old_shed.set_exit("north", overgrown_patch)
        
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
        print("Welcome to Jimmy's Garden Adventures!")
        print("Something something, flavour text, jimmy's mum, get gnome, update later")
        print("Type 'help' if you need help.")
        print()
        print(self.__current_room.get_long_description())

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
        if command_word == "help":
            self.print_help()
        elif command_word == "go":
            self.go_room(command)
        elif command_word == "quit":
            want_to_quit = self.quit(command)
        elif command_word == "inventory":
            print("You are carrying:", self.__player.get_inventory())
        elif command_word == "take":
            self.__current_room.take_item(command.get_second_word())
        elif command_word == "use":
            if not command.has_second_word():
                print("Use what?")
            else:
                item_name = command.get_second_word()
                if item_name in self.__player.get_inventory():
                    self.__player.use_item(item_name)
                elif item_name in self.__current_room.get_useable_items():
                    self.__current_room.use_item(item_name)
                elif item_name in self.__current_room.get_takeable_items():
                    print("You need to take {} before you can use it.").format(item_name)
                else:
                    print("You don't have that!")
        elif command_word == "fight":
            if self.__current_room.has_enemy():
                # fight logic here
                pass
            else:
                print("There is nothing to fight here.")
        elif command_word == "flee":
            if self.__is_fighting:
                if randint(0, 1) == 1: # 50% chance to flee successfully
                    print("You flee the fight")
                    self.__is_fighting = False
                    self.move_to_room(self.__previous_room)
                else:
                    print("You failed to flee!")
            else:
                print("There's nothing to flee.")

        
        
        return want_to_quit

    # implementations of user commands:

    def print_help(self):
        """ Print out some help information. """
        print("You are lost. You are alone. You wander")
        print("around at the university.")
        print()
        print(self.__current_room.get_long_description())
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
            
            print(self.__current_room.get_long_description())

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
        
        print(self.__current_room.get_long_description())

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
    
    # def is_loading_saved_game(self):
    #     """ Asks if the user wants to load a saved game, returns true if yes.

    #     Returns true if the game is loading a saved game, false otherwise.
    #     """
    #     valid_input = False
    #     while valid_input == False:
    #         user_input = input("Do you want to load a saved game? (yes/no) \n > ")
    #         if user_input.lower() == "yes":
    #             self.__loading_saved_game = True
    #             valid_input = True
    #         elif user_input.lower() == "no":
    #             double_check = input("Are you sure you want to start a new game? (yes/no): \n >")
    #             if double_check.lower() == "yes":
    #                 self.__loading_saved_game = False
    #                 valid_input = True
    #             elif double_check.lower() == "no":
    #                 print("Game not started.")
    #             else:
    #                 print("Please enter 'yes' or 'no'.")
    #         else:
    #             print("Please enter 'yes' or 'no'.")
            
            
    #     return self.__loading_saved_game
