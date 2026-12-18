# Jimmy's Garden adventures

This is my adaptation of the text-based room game World of Zuul, into Jimmy's garden adventures. In it, little Jimmy will encounter different creepy crawlies around his house and garden, and have to navigate his way around to defend him self and get his mother's favourite garden gnome!

## How to play

Start the game by running 'main.py' with a python IDE, or other text editor that can run python files

# Game breakdown

## Overview

In Jimmy's garden adventures, you play as little Jimmy, who's been tasked by his endearing mother with bringing her her favourite garden gnome. "It's been a while since I've seen that gnome... it would really spruce up the garden. Do you think you could fetch it for me Jimmy? It was in the old shed last I remember". Little Jimmy is only 3 however, making all the normal and mundane wildlife in the garden a challenging task indeed, that will require wits, strategy, and many items around the garden to get through. On top of this, the garden is heavily over grown, it's like a forest to little Jimmy, navigating it won't be easy.

## Command list

- help
  - displays some help text, the room you're in, where you can go, and the list of commands
- go
  - attempt to go in the compass direction specified
- quit
  - quits the game
- save
  - saves the game's current state
- load
  - loads your save
- fight (not implemented)
  - attempt to enter into a fight
- take
  - attempt to take something
- inventory
  - view all items in your inventory
- use
  - attempt to use an item from your inventory
- flee (not implemented)
  - attempt to flee from a fight
- difficulty
  - changes difficulty
- stats (not implemented)
  - displays player level and health

## Cool features

Jimmy's garden adventures layer many cool features on top of the World of Zuul.

### Narrative dialogue

JGA features descriptive dialogue upon encounters with the world, new rooms, new items, to paint a picture of the world through text to the player. It has a simplistic story about a little kid sent on a simple mission to get a gnome from the garden for his mother, but on the way encounters obstacles only little Jimmy would be challenged with.

### Puzzle focused progression  
  
JGA features unique items that the player must figure where but also when to use. Certain items require different states at different rooms to be used, and many build upon each other in combination.

### Dynamic Rooms  
  
Rooms change in JGA as the player interacts with them, giving the player a feeling of really having an impact on the world around them. Rooms will react to what the player does, and remember what the player does when they come back.

### Room system

Each room is a subclass of the original room class in the world of zuul application, and is adapted to use shared methods of each child class that contain unique logic to keep the main game loop system clear and consice, but still allowing unique logic of each room in the game to be called at the right moment.

### Inventory system

JGA uses an inventory on the player, allowing them to carry around and view their different items. These items can go with the player to any and all rooms they go to, and allow the player to use their items from their inventory in different locations, creating a large amount of possibilities for the user to try.

### Saving and Loading

JGA makes use of the pickle library to allow the player to save their game and load that save, any time during their run. It is done incredibly simply by saving the game object, and all objects inside of it, and their current values, into a data file. To load, the game creates a new game object with value of the loaded game, clears the current game object, and then effectively sets the current game equal to that of the loaded game, restoring the game at the same previous state

### Difficulty

JGA has an easy setting and a hard setting, for those who want a true navigation challenge. On easy mode, asking for help and entering rooms tells you all available exits. On hard mode, the user is not told the exits. This means a lot more classic text based adventure guessing is involved, and once you start going somewhere you'll need to remember how to get back. The logic is implemented by passing in the game's difficulty attribute into the get_long_description method, where if the difficulty is easy, the room exits will be appended to the returned description.

## Classes

### Player Class

```python
class Player():
    def __init__(self):
        self.__inventory = []
        self.__max_health = 100
        self.__health = 100
        self.__water_running = True
        self.__unlocked_bottle = False
```

The player class is used to store and protect values tied to the user's character and progression.
Inventory stores a list of all items the player currently has on them.
Max health sets the upper limit of Health, while Health stores the players current health.
Water running and unlocked bottle are both game progression indicators, allowing knowledge of the player's room specific actions to be carried throughout the whole map.

### Room Class

```python
class Room():
    def __init__(self, description):
        self.__description = description
        self.__exits = {}
        self.__has_enemy = False
```

Given the games functionality is based off of unique occurences in each room from the same small script loop ran in the game system, I adapated world of zuul's room into a super class, allowing all room children created and used for the game's current room attribute, but allowing the same method to call different logic depending on the room the player was in. Since all rooms was unique, each child was only used once, and defined most of it's traits, including that inherited from Room in their own constructors.

The common attributes that all the rooms needed was:
- Description, flavour text about the room to better inform the player
- Exits, list of directions and corresponding rooms available to me moved into from this room
- Has Enemy, bool flag is the room has an enemy in it or not. Will be used in later implementation of the fight command

### SubRoom Subclass

```python
class SubRoom(Room):
    def __init__(self):
        super().__init__("description of the specific room type")
```

Each room type I have (listed below) have unique attributes to measure their own 'goings on' in the room, as well as their own events that can occur. The 2 most used ways to interact with an event are by attempting to use an item, or to take an item

```python
class SubRoom(Room):
    def __init__(self):
        super().__init__("description of the specific room type")
        self.__item_takeable = True
        
    def take_item(self, player, item):
        if item == "Item_Name" and self.__item_takeable:
            player.add_to_inventory(item)
            self.__item_takeable = False
```

The use Item method works very similar, however it will check if the player has that item or if the item is in the room to be used as well. Both methods across all Subclasses take the player object and name of the item in as parameters, allowing the code in the main game file to stay consistent, while long, dialogue inclusive story code can stay separate. It also allows each rooms specific logic to run by calling the same name method.

## Rooms

- House
  - Jimmy's mum waits here
  - Neighbours
    - North: Patio
  - Events
    - Restore full hp on entering
    - Use Rotten Carrot (player item), Get shed keys
    - Use bottle with picture (player item), get Garden map
- Patio
  - Area next to the house
  - Neighbours:
    - North: Lawn
    - East: Tool Shed
    - South: House
    - West: Pond
  - Events:
    - None
- Lawn
  - Overgrown grass in the middle of the garden, contains random creature encounters
  - Events
    - 1/3 chance nothing
    - 1/4 chance worm
    - 1/4 chance beetle
    - 1/6 chance spider
  - Neighbours:
    - North: Green house
    - East: 
    - South: Patio
    - West: Fire pit
- Green house
  - In a rotting state when entering. the carrots look so tiny, the lettuce looks like the only salvagable vegetable
  - Neighbours
    - South: Lawn
  - Events
    - Take rotten carrot
    - Use fertilizer (player item), grows lettuce
      - Take Lettuce
- Tool shed
  - The new tool shed, anything i need should be here. The hose pipe is on the by the door
  - Events
      - Use hose pipe (room item), shut off the water
      - Use shed keys (player item), unlocks shed
        - Take fertilizer
        - Use Log (player item)
          - Take matches
        - Take Log
  - Neighbours
    - West: Patio
- Pond
  - The garden pond, stale with algae when found, but if the water pipe is on without the bottle in the fountain, clears up the water to see the fishes
  - Events
    - If water clear
      - Take raw fish
  - Neighbours
    - East: Patio
    - West: Fountain
- Fountain
  - A water fountain of a rabbit, it should be flowing into the pond but theres something in it's mouth spraying water everywhere
  - Events
    - If water pipe is off, Take bottle with picture
  - Neighbours
    - East: Pond
- Fire Pit
  - Already has some paper in the bottom, could do with some kindling and a cut log if we wanted a fire
  - Events
    - Use kindling (player item) and cut log (player item), place on fire pit
    - Use matches (player item), lights fire
    - Use stick (player item) while having fish (player item) and fire is lit, Get cooked carp
  - Neighbours
    - East: Lawn
    - West: Wood Shed
- Wood Shed
  - Has kindling for starting fires, cut logs to keep fires going, and big logs, probably arent too good for fires
  - Events
    - Take Kindling
    - Take Big log
  - Neighbours
    - East: Fire Pit
- Overgrown
  - An overgrown patch of the garden, can't be navigated without some guide to show you through
  - Events
    - Use map, unlocks exit to old shed
  - Neighbours
    - West: Lawn
    - South: Old Shed
- Old Shed
  - The old shed, almost forgotten to time
  - Events
    - Guarded by a rabbit, needs lettuce to get passed (or fight in future implementation)
    - Locked, needs shed keys
    - Lock needs big log to reach
    - Garden gnome inside
  - Neighbours
    - North: Overgrown

## Walkthrough

!!! Major spoilers ahead !!!

The goal is to bring the garden gnome back to Jimmy's mum, but to do that, you need to navigate the garden and find the items needed to get through the garden and into the shed. The walkthrough below will give you a step by step guide on how to do that.

The old shed is guarded by a rabbit, locked, and the lock is too high to reach.
The log can be found in the wood shed, which is west of the fire pit.
The go to the green house, which is north of the lawn, and take the carrot.
Using the carrot at the house will give you the shed keys, which can unlock both the tool shed and the old shed.
Before going back to the house, go to the tool shed, which is east of the patio, and use the hose pipe to turn off the water.
Then go all the way east to the fountain, and take the bottle.
The Bottle can be used at the house to get the garden map, which is needed to navigate the overgrown patch of the garden between the lawn and the old shed.
Now go back to the house and use both carrot and the bottle to get the shed keys and garden map.
Go to the tool shed and use the shed keys to unlock it, then take the fertilizer.
Leave the tool shed and go all the way north back to the green house and use the fertilizer to grow the lettuce, then take the lettuce.
Now go back to the lawn, go east to the overgrown patch, and use the garden map to unlock the exit to the old shed.
Go south from the overgrown patch to the old shed, and use the lettuce to get past the rabbit guarding the shed.
Use the log to reach the lock, and use the shed keys to unlock the shed.
Now take the gnome, and go back to the house to give it to Jimmy's mum.

## Discovered Bugs

### Command word order

Commit #1

On class CommandWords, when the object is created in the constructor (some command words are commented as implementation of them is scheduled for future development at the time of this bug log):

```python
def __init__(self):
        """ Constructor - initialise the command words """
        self.__valid_commands = {
            "go",
            "quit",
            "help",
            #"save",
            #"load",
            "inventory",
            "take",
            "use",
            "fight",
            "flee",
            #"stats",
            #"difficulty",
        }
```

Upon calling the show all method

```python
def show_all(self):
        for command in self.__valid_commands:
            print( command + " ", end="" )
        print()
```
The command words come out in seemingly random orders per game instance, but consistent across that instance.

```
Welcome to the World of Zuul!
World of Zuul is a new, incredibly boring adventure game.
Type 'help' if you need help.

You are outside the main entrance of the university.
Exits: east south west
> help  
You are lost. You are alone. You wander
around at the university.

You are outside the main entrance of the university.
Exits: east south west

Your command words are:
use inventory take go fight help flee quit 
> 

--- NEW INSTANCE ---

Welcome to the World of Zuul!
World of Zuul is a new, incredibly boring adventure game.
Type 'help' if you need help.

You are outside the main entrance of the university.
Exits: east south west
> help
You are lost. You are alone. You wander
around at the university.

You are outside the main entrance of the university.
Exits: east south west

Your command words are:
go help use inventory quit flee take fight 
> 
```

This is a 'cosmetic' issue and doesn't actually affect the game's functionality. While I'm unsure why it is initiated in a random ot could simply be fixed by adding a sorting algorithm to the list of __valid_commands, that is technically unnecessary computing for a 'cosmetic' issue, but definetly low priority on the current work order, so the issue will be left for now.

### Difficulty Saving

Commit #8

Difficulty level in the context of this game feels like something that, if changed, should persist that value across loading games. As it is held in the game object as an attribute however, this is not how it works.  Here was my first attempt at remedying it. Notably the lines containing the temp_difficulty variable, which is used to store the current difficulty setting, and then restore it after the game object has been cleared and updated with the loaded game data.

```python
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

        # store the current difficulty setting
        temp_difficulty = self.__difficulty
        
        # wipes and replaces all data within the game object with the loaded game data, restoring saved game state
        self.__dict__.clear()
        self.__dict__.update(loaded_game.__dict__)
        self.__difficulty = temp_difficulty  # restore the difficulty setting to the current game instance
        print("Game loaded.")
        print(self.__current_room.get_long_description(self.__difficulty))
```

This version of load_game was tested and worked as inteded but there is a problem with the idea. While it allows the current instance to keep it's setting, because the difficulty is defaulted to easy upon game launch, a new issue arises. If a player were to set the difficulty to hard, close the game, reopen it, and load their save game, the difficulty would be set to easy again. I decided to leave it, as saving mid way through a game, changing difficulty, loading the save, and having to change the difficulty again is a minor inconvenience, and not a game breaking issue. Where as saving on hard and having to change the difficulty at launch every time sounds like a hassle. It will be left for now, but will be revisited if time allows. A config file could be used to store the difficulty setting, but feels like overkill for the scope of this project.

### The Carp

Commit #9

The carp is inteded to be a healing item for the player between fights. I was initially going to implement the way to get it at the same stage as adding enemies and a battle system, however I realised that that just leaves the player wandering with a stick and a fish. Now the player can get the carp but it can't be used anywhere. The player cannot take damage in the current iteration of the game so there is no reason to use it to heal. The timing ingame in which it would be inteded to be used would be during a fight regardless. So it has been added to game but has no logic behind it, and won't get any until a battle system is added.

### Missing implementation of battle system: Fight ,Flee, Lawn

Commit #9

The fight and flee commands are setup ready for a battle system, however no enemies have yet been implemented. The lawn too is inteded to be the 'spawn point' of enemies, allowing the player to grind and level up, and that is inteded to give the player an alternate way to get past the rabbit. However, due to time restrictions, the battle system has not currentsly been implemented, leaving lots of unused bits of code scattered around the program, and misleading commands such as Fight, Flee, Carp, healing at the house, etc. I may remove the fight and flee commands from the command words list, but I will leave all the code there, as given a little more time a battle system is fairly straight forward to implement and all the foundation is around it already in the codebase. Along with it, the player was inteded to have a level, that scales damage dealt, max health, harder enemy spawns on the lawn, and coulds be leveled up by defeating enemies.s

# Dev notes

order of things to implement
- enemy class
- enemy subclasses, e.g. rabbit, worm, etc.
- battle system
- player leveling system
