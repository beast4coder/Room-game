# Jimmy's Garden adventures

This is my adaptation of the text-based room game World of Zuul, into Jimmy's garden adventures. In it, little Jimmy will encounter different creepy crawlies around his house and garden, and have to navigate his way around to defend him self and get his mother's favourite garden gnome!

## How to play

Start the game by running 'main.py' with a python IDE, or other text editor that can run python files

# Game breakdown

## Overview

In Jimmy's garden adventures, you play as little Jimmy, who's been tasked by his endearing mother with bringing her her favourite garden gnome. "It's been a while since I've seen that gnome... it would really spruce up the garden. Do you think you could fetch it for me Jimmy? It was in the old shed last I remember". Little Jimmy is only 3 however, making all the normal and mundane wildlife in the garden a challenging task indeed, that will require wits, strategy, and many items around the garden to get through. Ontop of this, the garden is heavily over grown, it's like a forest to little Jimmy, navigating it won't be easy.

## Command list

- help
  - displays some help text, the room you're in, where you can go, and the list of commands
- go
  - attempt to go in the compass direction specified
- quit
  - quits the game
- save
  - save's the game's current state
- load
  - loads your save
- fight
  - attempt to enter into a fight
- take
  - attempt to take something
- inventory
  - view all items in your inventory
- use
  - attempt to use an item from your inventory
- flee
  - attempt to flee from a fight
- difficulty
  - changes difficutly

## Cool features

Jimmy's garden adventures layer many cool features ontop of the World of Zuul.

### Difficulty

JGA has an easy setting and a hard setting, for those who want a true navigation challenge or for those who prefer reminders of where they are and where they're going.  
- Easy
  - when asking for help and entering new places, you will be told where you can go
- Hard
  - asking for help and entering new rooms no longer tells you what exits are valid, you have to guess and remember. Especially difficult in the long grass

## Classes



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
    - Use raw fish (player item) on lit fire, Get cooked fish
  - Neighbours
    - East: Lawn
    - West: Wood Shed
- Wood Shed
  - Has kindling for starting fires, cut logs to keep fires going, and big logs, probably arent too good for fires
  - Events
    - Take Kindling
    - Take cut log
    - Take Big log
  - Neighbours
    - East: Fire Pit
- Old Shed
  - The old shed, almost forgotten to time
  - Events
    - Guarded by a rabbit, effectively the games boss
    - Locked, needs shed keys
    - Lock needs big log to reach
    - Garden gnome inside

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

# Dev notes

order of things to implement
- player class with inventory and health
- map layout/ room delaraction
- room function, e.g. rooms specific events and items (not including encounters)
- enemy class
- enemy subclasses, e.g. rabbit, worm, etc.
- battle system
- player leveling system
- save feature
- difficulty feature
- finalise readme for submitting
