# read effects.csv and list the effects

import sys

# Import the functions from the BackendCode directory
sys.path.append("BackendCode")

from structs import Player, Effects
from playerFunctions import moveToPlayer, updateEffectTimer
from miscFunctions import listEffects, readFile, showMenu
from diceFunctions import assignEffect, rollRng, readEffect
from debugConsole import dynamicDebugMenu

# Cosmetic; clears terminal for readability
def clearTerminal():
    print("\033[H\033[J")

# Initialize the values

# turns and such
curTurn = 0
playerList = []

# This is the number of effects that are in the effects.csv file
# Note: it should be located in the Assets directory
numEffects = 0
effectMaster = readFile("Assets/effects.csv")

for effect in effectMaster:
    numEffects += 1
    #DEBUG: print(effect)

# Setup game

numPlayers = int(input("Enter the number of players: "))

for i in range(int(numPlayers)):
    playerName = input("Enter player #" + str(i+1) + "'s name: ")
    player = Player(i+1, playerName, [])

    # Place players inside a list
    playerList.append(player)

    # Initialize the first player
    curPlayer = playerList[0]

# Enable Debug Menu
debugMenuEnable = input("Enable the Developer Menu? (Y/N): ")

if debugMenuEnable == str.upper("Y"):
    debugMenu = True
else:
    debugMenu = False

# Make a menu with a leaderboard and options to roll the rng or exit, refer to functions.py
while True:
    showMenu(playerList, curTurn, curPlayer, debugMenu)

    
    # Get the player's choice
    choice = input("")

    if debugMenu:
        if choice == "~":
            dynamicDebugMenu(effectMaster, playerList)

    if choice == str.upper("R"):
        # Roll the dice
        myDiceVal = rollRng(numEffects)
        readEffect(effectMaster, myDiceVal)

        # Assign the effect to the player

        # Create a copy of the effect to prevent weirdness
        assignEffect(playerList, effectMaster, myDiceVal, curPlayer)

    elif choice == str.upper("P"):
        # Move to a player
        curPlayer = moveToPlayer(playerList)
        

    elif choice == str.upper("T"):
        # Move to the next turn
        curTurn += 1

        playerList = updateEffectTimer(playerList)
        

    elif choice == str.upper("L"):
        # List the effects
        listEffects(effectMaster, curPlayer)
        
    elif choice == str.upper("E"):
        # End the game
        print("Game Over!")
        exit()
    else:
        print("Invalid choice. Please try again.")

    
        