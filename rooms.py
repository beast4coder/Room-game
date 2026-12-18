"""
 * Class Room - a room in an adventure game.
 *
 * This class is part of the "World of Zuul" application,
 * and has been adapted to be part of "Jimmy's Adventure Game"
 * 
 * A "Room" represents one location of the game, however, each location requires it's own logic, most notably with item interactions.
 * Subclasses have been created for each room to allow for this logic to be implemented under one called method name within the game code to keep the code base clear.
"""

class Room():
    """ A "Room" represents one location in the scenery of the game.  It is 
    connected to other rooms via exits.  For each existing exit, the room 
    stores a reference to the neighboring room.
    """

    def __init__(self, description):
        """ Create a room described "description". Initially, it has
        no exits. "description" is something like "a kitchen" or
        "an open court yard".
        """
        self.__description = description
        self.__exits = {}
        self.__has_enemy = False

    def set_exit(self, direction, neighbour):
        """ Define an exit from this room.

        Parameters
        ----------
        direction: string
            The direction of the exit
        neighbour: Room
            The room to which the exit leads
        """
        self.__exits[direction] = neighbour

    def get_short_description(self):
        """ Returns The short description of the room
        (the one that was defined in the constructor).
        """
        return self.__description

    def get_long_description(self, difficulty):
        """ Return a description of the room in the form:
        You are in the kitchen.
        Exits: north west
        
        Returns A long description of this room.
        Witholds the exit string if the difficulty is hard
        """
        
        long_description = "You are " + self.__description
        if difficulty == "Easy":
            long_description += ".\n" + self.get_exit_string()
        return long_description

    def get_exit_string(self):
        """ Return a string describing the room's exits, for example
        "Exits: north west".
     
        Returns Details of the room's exits.
        """
        return_string = "Exits:"
        for room_exit in self.__exits.keys():
            return_string += " " + room_exit
        return return_string

    """
     * Return the room that is reached if we go from this room in direction
     * "direction". If there is no room in that direction, return None.
     *     direction The exit's direction.
     *     Returns The room in the given direction.
    """
    def get_exit(self, direction):
        """ Return the room that is reached if we go from this room in direction
        "direction". If there is no room in that direction, return None.

        Parameters
        ----------
        direction: string
            direction The exit's direction.
        
        Returns The room in the given direction.
        """
        if direction in self.__exits:
            return self.__exits[direction]
        else:
            return None        # None is a special Python value that says the variable contains nothing
    
    def has_enemy(self):
        """ Returns whether the room has an enemy in it or not. """
        return self.__has_enemy

    def set_description(self, description):
        """ Sets the room's description to the given description.

        Parameters
        ----------
        description: string
            The new description for the room.
        """
        self.__description = description
        
    
""" Subclass House - A subclass of room that contains logic for the house location in the game. """
class House(Room):
    """ A subclass of Room that represents the house location in the game. """
    def __init__(self):
        super().__init__("in the house with your mother. You can see the garden through the backdoor")
    
    def room_entered(self, player):
        """ This method is called when the player enters the house room.It can be used to trigger events or actions specific to this room. """
        print("You're back to the safety of your house.")
        print("You go and sit next to your mother.")
        
        if player.get_health() < player.get_max_health():
            print("Your mother notices the mud on your face")
            print("'Have you been playing in the mud again Jimmy? Come on, let's get you cleaned up.'")
            print("You feel much better now. Your health is fully restored.")
            
            player.full_heal()
        
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the house room. """
        if not player.has_item(item):
            print("You don't have that!")
            return
        # Carrot triggers dialogue and gives the player the keys to the sheds
        if item == "Carrot":
            input("You give the baby carrot to your mother.")
            input("'Where did you find that Jimmy? Did you get that out the old greenhouse?'")
            input("'...Gosh I haven't tended to that greenhouse in a long time.'")
            input("'If you like you could grab the fertiliser and try and revive what's left of the plants in there.'")
            input("'I think the fertiliser is in the tool shed next to the hose.'")
            input("She hands you a a key ring with a small key, a large key, and an old piece of paper with the word 'Shed' written on it.")
            input("She hands it to you holding the small key. 'This should let you in'")
            input("You got the keys to the shed!")
            
            player.remove_from_inventory(item)
            player.add_to_inventory("Keys")
            
        # Bottle triggers dialogue and gives the player the map to the old shed
        elif item == "Bottle":
            input("You give the bottle with a picture to your mother.")
            input("'Oh Jimmy, where did you find this?' Takes it from you and taps the paper out the bottle to show it to you")
            input("'This is a picture of your father and I when we were young and building the garden.'")
            input("'We'd built it into the fountain as a time capsule of sorts. I can't believe you found it!'")
            input("'We had to build all sorts when we moved in, the garden was worse than it is now!'")
            input("'Here, look at this...' She starts rummaging around on a bookshelf for a photoalbum.")
            input("'She takes out a picture. 'This is your father and I building the first shed, before it got buried behind all those weeds.'")
            input("You reach toward her. 'Oh, here!' She hands you the photo. 'Take good care of it!'")
            input("The picture shows you the path through the weeds to the old shed. You can use it to find your way there!")
            input("You got the map!")
            
            player.remove_from_inventory(item)
            player.add_to_inventory("Map")
            
        # Gnome triggers dialogue and serves as an endpoint for the game
        elif item == "Gnome":
            input("You show the gnome to your mother.")
            input("'Jimmy! You finally found it! I was getting worried for a second there!'")
            input("'Did you have fun playing in the garden? Good lad, why don't you rest now, I'll put the kettle on.'")
            input("'You've earned it Jimmy!'")
            input("...you have earned it!")
            print("Congratulations! You have completed the game!")
            input("Thank you for playing Jimmy's Adventure Game!")
            # player can continue wandering and exploring on their own, but the main content is completed here
            # the gnome is left in the inventory deliberatley, allowing the player to get the full ending dialogue again if they wish to
        else:
            print("You can't use that here.")
        
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the house room. """
        # The house has no items to be taken
        print("That isn't something you can take.")
        

""" Subclass Patio - A subclass of room that contains logic for the patio location in the game. """
class Patio(Room):
    """ A subclass of Room that represents the patio location in the game. """
    def __init__(self):
        super().__init__("on the patio. You can see the garden through the backdoor")
    
    def room_entered(self, player):
        """ This method is called when the player enters the patio room. It can be used to trigger events or actions specific to this room. """
        # The patio has no specific events upon entering
        pass
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the patio room. """
        # The patio has no specific item use interactions
        if not player.has_item(item):
            print("You don't have that!")
            return
        else:
            print("You can't use that here.")
    
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the patio room. """
        # The patio has no items to be taken
        print("That isn't something you can take.")

""" Subclass Lawn - A subclass of room that contains logic for the lawn location in the game. """
class Lawn(Room):
    """ A subclass of Room that represents the lawn location in the game. """
    def __init__(self):
        super().__init__("on the lawn. The grass is tall and wet, it's like navigating through a jungle!")
    
    def room_entered(self, player):
        """ This method is called when the player enters the lawn room. It can be used to trigger events or actions specific to this room. """
        # The lawn has a random chance of spawning enemies
        # implement his along with the fight system
        pass
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the lawn room. """
        # The lawn has no specific item interactions
        if not player.has_item(item):
            print("You don't have that!")
            return
        else:
            print("You can't use that here.")
    
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the lawn room. """
        # The lawn has no items to be taken
        print("That isn't something you can take.")
        

""" Subclass Greenhouse - A subclass of room that contains logic for the greenhouse location in the game. """
class GreenHouse(Room):
    """ A subclass of Room that represents the greenhouse location in the game. """
    def __init__(self):
        super().__init__("in the greenhouse. It's hot and humid. It doesn't seem like it's been tended in a long time. \nMost vegetables are rotting, the carrots look tiny, only the lettuce is untouched and it's barely enough to feed a rabbit.")
        # initialises bool used to check if the room's items can be taken
        self.__has_carrot = True
        self.__grown_lettuce = False
        self.__has_lettuce = False
        
    def room_entered(self, player):
        """ This method is called when the player enters the greenhouse room. It can be used to trigger events or actions specific to this room. """
        # The greenhouse has no specific events upon entering
        pass
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the greenhouse room. """
        # The greenhouse has no specific item interactions
        if not player.has_item(item):
            print("You don't have that!")
            return
        if item == "Fertiliser":
            input("You sprinkle the fertiliser over the lettuce.")
            input("The lettuce looks healthier already!")
            input("You sprinkled more than you thought, the fertiliser is empty.")
            
            self.__grown_lettuce = True
            self.__has_lettuce = True
            player.remove_from_inventory(item)
            
        else:
            print("You can't use that here.")
    
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the greenhouse room. """
        # The greenhouse has the carrot and the lettuce to be taken
        if item == "Carrot":
            if self.__has_carrot:
                input("You take the baby carrot from the greenhouse.")
                input("You got the carrot!")
                
                player.add_to_inventory(item)
                self.__has_carrot = False
                
            else:
                input("There are no more carrots to take.")
        elif item == "Lettuce":
            if self.__has_lettuce:
                input("You take the grown lettuce from the greenhouse.")
                input("You got the lettuce!")
                
                player.add_to_inventory(item)
                self.__has_lettuce = False
                
            elif not self.__grown_lettuce:
                input("It can't feed anything like this, maybe I should let it grow a bit more.")
            else:
                input("There is no more lettuce to take.") 
        else:
            print("That isn't something you can take.")
            

""" Subclass ToolShed - A subclass of room that contains logic for the tool shed location in the game. """
class ToolShed(Room):
    """ A subclass of Room that represents the tool shed location in the game. """
    def __init__(self):
        super().__init__("at the new tool shed. It's locked. You remember your dad struggling to build it around that hose pipe now on the wall. \nHe always came in drenched, at least until he put that shut off wheel on it")
        
        self.__locked = True
        self.__has_fertiliser = False
        self.__has_matches = False
        self.__has_log_step = False
        
    
    def room_entered(self, player):
        """ This method is called when the player enters the tool shed room. It can be used to trigger events or actions specific to this room. """
        # The tool shed has no specific events upon entering
        pass
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the tool shed room. """
        # The tool shed has a water pipe to be interacted with, a lock for a key to be used on, and a log step to be placed
        if item == "Pipe":
            print("You turn the shut off wheel on the water pipe.")
            if player.is_water_running():     
                input("You hear the water under the ground stop flowing.")
                player.set_water_running(False)
            else:
                input("You hear the water under the ground start flowing again.")
                player.set_water_running(True)
        elif not player.has_item(item):
            print("You don't have that!")
            return
        elif item == "Keys":
            if self.__locked:
                input("You use the keys to unlock the tool shed.")
                print("The doors swing open.")
                input("It'simple, but bright and new. You notice a more aged and rotten wooden wall through the far window...")
                input("You also notice some fertiliser on a low shelf and a box of matches on the shelf above, just out of reach...")
                
                self.__locked = False
                self.__has_fertiliser = True
                self.__has_matches = True
                self.set_description("in the tool shed. It's simple, but bright and new. You notice a more aged and rotten wooden wall through the far window...")
                
            else:
                input("The tool shed is already unlocked.")
        elif item == "Pipe":
            print("You turn the shut off wheel on the water pipe.")
            if player.is_water_running():     
                input("You hear the water under the ground stop flowing.")
                player.set_water_running()
            else:
                input("You hear the water under the ground start flowing again.")
                player.set_water_running(True)
        elif item == "Log":
            if not self.__has_log_step:
                input("You place the log step next to the shelf with the matches on it.")
                player.remove_from_inventory(item)
                self.__has_log_step = True
            else:
                input("The log step is already in place.")
        else:
            print("You can't use that here.")
            
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the tool shed room. """
        # The tool shed has the fertiliser and matches to be taken
        if item == "Fertiliser" and self.__has_fertiliser:
            if self.__has_fertiliser:
                input("You take the fertiliser from the shelf.")
                input("You got the fertiliser!")
                
                player.add_to_inventory(item)
                self.__has_fertiliser = False
                
            else:
                input("There is no more fertiliser to take.")
        elif item == "Matches":
            if self.__has_matches:
                if self.__has_log_step:
                    print("You climb on the big log and reach the box of matches.")
                    input("You take the box of matches from the shelf.")
                    input("You got the matches!")
                    
                    player.add_to_inventory(item)
                    self.__has_matches = False
                    
                else:
                    input("The matches are just out of reach...")
            else:
                input("There are no more matches to take.")
        elif item == "Log":
            if self.__has_log_step:
                input("You take the big log back from the floor.")
                input("You got the big log!")
                
                player.add_to_inventory(item)
                self.__has_log_step = False
                
            else:
                input("The log step is already in place.")
        else:
            print("That isn't something you can take.")
            

""" Subclass Pond - A subclass of room that contains logic for the pond location in the game. """
class Pond(Room):
    """ A subclass of Room that represents the pond location in the game. """
    def __init__(self):
        super().__init__("by the pond. The water has stopped flowing. It's green and murky. \nMum used to tell me about the fish... I bet the frogs love it though.")
        self.__is_clear = False
        self.__fish_taken = False
    
    def room_entered(self, player):
        """ This method is called when the player enters the pond room. It can be used to trigger events or actions specific to this room. """
        # The pond text will change depending on if the bottle has been taken and the water pipe is running or not
        if player.is_water_running() and player.is_bottle_unlocked():
            self.set_description("by the pond. The water is clear again through the pond. The green clears and you can see below the surface. \nThe fish are alive!! You see loads of them swimming just below the surface.")
            self.__is_clear = True
        
        if self.__fish_taken:
            self.set_description("by the pond. The water is clear again through the pond. The green clears and you can see below the surface. \nThe fish have all scattered away, you can't find any more.")
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the pond room. """
        # The pond has no specific item interactions
        if not player.has_item(item):
            print("You don't have that!")
            return
        else:
            print("You can't use that here.")
    
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the pond room. """
        # if the pond is clear, 1 fish can be taken
        if item == "Fish" and self.__is_clear:
            if not self.__fish_taken:
                input("Jimmy musters all his courage and reaches into the pond.")
                input("The water is cold and slimy, you close your eyes and keep going!")
                input("You feel something brush against your hand, you grab it and pull it out of the water.")
                input("You got the raw fish!")
                
                player.add_to_inventory(item)
                self.__fish_taken = True
                
            else:
                input("The fish have all scattered away, you can't find any more.")
        else:
            print("That isn't something you can take.")
        

""" Subclass Fountain - A subclass of room that contains logic for the fountain location in the game. """
class Fountain(Room):
    """ A subclass of Room that represents the fountain location in the game. """
    def __init__(self):
        super().__init__("by the fountain. The water is flowing, but it's splashing everywhere. It looks like something is blocking the water from flowing properly.")
        self.__has_bottle = True
    
    def room_entered(self, player):
        """ This method is called when the player enters the fountain room. It can be used to trigger events or actions specific to this room. """
        # Fountain description will change depending on if the water pipe is running or not and if the bottle has been taken or not
        if not player.is_water_running() and self.__has_bottle:
            self.set_description("by the fountain. The water has stopped flowing. You think you can see something shining in the sun by the mouth of the fountain. \nSomething glass... like a bottle...")
        # not water_running and not has_bottle is defined when the bottle is taken
        elif player.is_water_running() and not self.__has_bottle:
            self.set_description("by the fountain. The water is flowing smoothly again! All the way out into the pond. \nYou see why Mum and Dad worked so hard on their garden...")
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the fountain room. """
        # The fountain has no specific item interactions
        if not player.has_item(item):
            print("You don't have that!")
            return
        else:
            print("You can't use that here.")
    
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the fountain room. """
        # The fountain has the bottle to be taken
        if item == "Bottle":
            if self.__has_bottle:
                if not player.is_water_running():
                    print("You climb up the side of the water fountain")
                    input("You reach into the fountain and grab the bottle.")
                    input("You got the bottle!")
                    
                    player.add_to_inventory(item)
                    self.__has_bottle = False
                    player.set_bottle_unlocked(True)
                    self.set_description("by the fountain. The water has stopped flowing.")
                    
                else:
                    input("The water is flowing too fast to try and climb through it!!")
            else:
                print("You already took the bottle from the fountain.")
        else:
            print("That isn't something you can take.")
            

""" Subclass FirePit - A subclass of room that contains logic for the fire pit location in the game. """
class FirePit(Room):
    """ A subclass of Room that represents the fire pit location in the game. """
    def __init__(self):
        super().__init__("by the fire pit. Piled up with old paper and cardboard. \nThey look like they'd go up in flames in no time! But go out just as quick...")
        
        self.__sticks_placed = False
        self.__fire_lit = False
    
    def room_entered(self, player):
        """ This method is called when the player enters the fire pit room. It can be used to trigger events or actions specific to this room. """
        # The fire pit has no specific events upon entering
        pass   
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the fire pit room. """
        # The fire pit can be lit with matches if the sticks are placed
        if not player.has_item(item):
            print("You don't have that!")
            return
        if item == "Sticks":
            if not self.__sticks_placed:
                print("You place the sticks over the paper and cardboard.")
                input("The fire pit is ready to be lit!")
                input("You find a nice pointy one in the mix... you think you'll keep that one just in case... The fire already has enough.")
                
                self.set_description("by the fire pit. The sticks are piled up over the paper and it's ready to be lit. \nThis is going to roar!!!")
                self.__sticks_placed = True
                
            elif self.__fire_lit and player.has_item("Fish"):
                print("You get an idea.")
                input("You stab the fish with your last remaining pointy stick and hold it over the fire pit.")
                input("You wait a few minutes for the fish to cook...")
                print("You take the cooked carp out of the fire pit!")
                input("You got the cooked carp!")
                
                player.remove_from_inventory("Sticks")
                player.remove_from_inventory("Fish")
                player.add_to_inventory("Carp")
                
            else:
                input("The fire doesn't need any more sticks.")
        elif item == "Matches":
            if self.__sticks_placed:
                if not self.__fire_lit:
                    print("You strike the match and light the fire pit.")
                    input("The flames roar up high! The heat is intense, but it feels good.")
                    input("You dropped the rest of your matches into the fire pit. They go up in flames straight away!")
                    
                    self.set_description("by the fire pit. The fire is roaring and the flames are high! The heat is intense, but it feels good.")
                    self.__fire_lit = True
                    player.remove_from_inventory(item)
                    
            else:
                input("You could light this, but it'd go out straight away and just turn to ash... Maybe there is something around to keep it going...")
        elif item == "Fish" and self.__fire_lit:
            print("Cooking the fish over the fire pit is a good idea, but if you throw it in like that you'll never get it back out!")
        else:
            print("You can't use that here.")
    
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the fire pit room. """
        # The fire pit has no items to be taken
        print("That isn't something you can take.")
        

""" Subclass WoodShed - A subclass of room that contains logic for the wood shed location in the game. """
class WoodShed(Room):
    """ A subclass of Room that represents the wood shed location in the game. """
    def __init__(self):
        super().__init__("by the wood shed. It's got kindling, firewood, and some large logs. All nicely dried out.")
        self.__sticks_taken = False
        self.__log_taken = False
    
    def room_entered(self, player):
        """ This method is called when the player enters the wood shed room. It can be used to trigger events or actions specific to this room. """
        # The wood shed has no specific events upon entering
        pass
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the wood shed room. """
        # The wood shed has no specific item interactions
        if not player.has_item(item):
            print("You don't have that!")
            return
        else:
            print("You can't use that here.")
    
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the wood shed room. """
        # The wood shed has the sticks and a log to be taken
        if item == "Sticks":
            if self.__sticks_taken:
                input("You don't think you'll need any more sticks.")
            else:
                input("You take some sticks from the wood shed.")
                input("You got some sticks!")
                
                player.add_to_inventory(item)
                self.__sticks_taken = True
                
        elif item == "Log":
            if self.__log_taken:
                input("You don't think you could roll another log around the garden.")
            else:
                input("You get an idea.")
                input("You see a large round unsplit stump in the wood shed.")
                input("You roll it out the wood shed, tip it over, and climb ontop!")
                input("This is going to be useful you can feel it!")
                input("You got a large log!")
                
                player.add_to_inventory(item)
                self.__log_taken = True
                
        elif item == "Firewood":
            input("It looks too heavy for you to toss into the fire pit. Something a bit lighter might be more suitable for little you to make a fire with...")
            player.add_to_inventory(item)
            input("You got some firewood!")
        else:
            print("That isn't something you can take.")
        

""" Subclass Overgrown - A subclass of room that contains logic for the overgrown location in the game. """
class Overgrown(Room):
    """ A subclass of Room that represents the overgrown location in the game. """
    def __init__(self, old_shed_room):
        super().__init__("in the overgrown area. The weeds are tall and thick, and you can barely see where you're going! \nIt's way too scary to venture into right now...")
        # stores a reference to the old shed room so that the player can be directed there when they find the map
        self.__old_shed_room = old_shed_room
        self.__mapped = False
    
    def room_entered(self, player):
        """ This method is called when the player enters the overgrown room. It can be used to trigger events or actions specific to this room. """
        # The overgrown area has no specific events upon entering
        pass
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the overgrown room. """
        # The overgrown area becomes mapped when the player uses the map
        if not player.has_item(item):
            print("You don't have that!")
            return
        if item == "Map":
            if not self.__mapped:
                input("You unfold the picture of your parents building the garden and look at it.")
                input("You can see the path through the weeds to the old shed!")
                input("You can now find your way through the overgrown area to the old shed!")
                
                self.set_description("in the overgrown area. The weeds are tall and thick, but you know your way through them now!")
                self.__mapped = True
                self.set_exit("South", self.__old_shed_room)
                
            else:
                input("You already have the map, you know where you're going!")
        else:
            print("You can't use that here.")
    
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the overgrown room. """
        # The overgrown area has no items to be taken
        print("That isn't something you can take.")
        

""" Subclass OldShed - A subclass of room that contains logic for the old shed location in the game. """
class OldShed(Room):
    """ A subclass of Room that represents the old shed location in the game. """
    def __init__(self):
        super().__init__("finally by the old shed, but the rabbit still stands guard. It's much more aged than the last one, but you can still see the effort that went into it! \nIt's locked. And the lock looks out of reach.")
        # ideas for a rabbit boss, implement later
        self.__has_rabbit = True
        self.__has_log_step = False
        self.__locked = True
        self.__has_gnome = True
        self.__has_enetered = False
    
    def room_entered(self, player):
        """ This method is called when the player enters the old shed room. It can be used to trigger events or actions specific to this room. """
        # The old shed writes dialogue upon first encounter aboutr the rabbit
        if not self.__has_enetered:
            print("You finally have made it to the old shed!")
            input("But wait...")
            input("*Crunch* *Crunch* *Crunch*")
            input("You slow your pace through the weeds...")
            print("Right in front of the shed door")
            input("A huge rabbit stands guard, it's ears twitching and it's eyes staring right at you!")
            print("You'd rather not tangle with it right now, maybe you can find a way to get past it...")
            self.__has_enetered = True
    
    def use_item(self, item, player):
        """ This method is called when the player uses an item in the old shed room. """
        # The old shed can be interacted with using the log and the keys
        if not player.has_item(item):
            print("You don't have that!")
            return
        if self.__has_rabbit and item == "Lettuce":
            input("You throw the lettuce into the weeds.")
            print("The rabbit hops over and starts munching on it.")
            input("It looks like it likes it!")
            print("The coast is clear!")
            
            player.remove_from_inventory(item)
            self.__has_rabbit = False
            
        elif not self.__has_rabbit:
            if item == "Log" and self.__locked:
                if not self.__has_log_step:
                    player.remove_from_inventory(item)
                    input("You place the log step next to the lock on the old shed.")
                    self.__has_log_step = True
                else:
                    input("The log step is already in place.")
            elif item == "Keys":
                if self.__has_log_step:
                    if self.__locked:
                        input("You use the keys to unlock the old shed.")
                        print("The doors swing open.")
                        input("It's dark and dusty, but you can see a gnome sitting on a shelf in the corner...")
                        
                        self.__locked = False
                        self.set_description("finally by the old shed. It's much more aged than the last one, but you can still see the effort that went into it! \nThe doors are open and you can see a gnome sitting on a shelf in the corner...")
                    else:
                        input("The old shed is already unlocked.")
                else:
                    input("You can't reach the lock on the old shed. Maybe there is something in the garden to help you reach it...")
            else:
                print("You can't use that here.")
        else:
            print("You can't use that right now! The rabbit is the biggest issue")
    
    def take_item(self, item, player):
        """ This method is called when the player takes an item in the old shed room. """
        # The old shed has the gnome and log to be taken
        if item == "Gnome" and not self.__locked:
            if self.__has_gnome:
                input("You take the gnome from the shelf.")
                input("You notice the hand painted care through the chips and the fading...")
                input("And the little fingerprints from where your mother must have imprinted when making it...")
                input("You can't wait to bring it back to her! She'll be so happy to see it again!")
                input("You got the gnome!")
                
                player.add_to_inventory(item)
                self.__has_gnome = False
                
            else:
                input("You've already taken the gnome.")
        elif item == "Log":
            if self.__has_log_step:
                input("You take the log step back from the floor.")
                player.add_to_inventory(item)
                input("You got the log step!")
                self.__has_log_step = False
            else:
                input("The log step is already in place.")
        else:
            print("That isn't something you can take.")