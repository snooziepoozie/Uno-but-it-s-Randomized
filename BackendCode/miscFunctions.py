import random
import csv
from structs import Effects, Player
from dataclasses import dataclass

# from diceFunctions import assignEffect, rollRng, readEffect

# Reads the csv file and places it into a list
def readFile(fileName):

    with open(fileName, 'r') as file:

        #skip the header
        next(file)

        reader = csv.reader(file)
        effects = list(reader)


    # close the file
    file.close()
    
    # This is the number of effects that are in the effects.csv file
    return effects

# Displays all the effects in the list
def listEffects(effectsList, curPlayer):
    whichOption = input("Would you like to list all effects or just your own? [A/O]: ")
    if whichOption == "A":

        # Display a list of effects depending on if they affect one, all, or both
        whichType = input("Would you like to list all, player-specific, all-player effects?, or a specific number? [A/P/AP/Number]: ")

        if whichType == "A":
            print ("\n[ THE ENTIRE CATALOGUE: ]\n")
            for effect in effectsList:
                print('[%2d] %s' % (int(effect[0]), effect[1]))
                print(effect[2])
                print()
        
        elif whichType == "P":
            print("\n[ PLAYER-SPECIFIC CATALOGUE: ]\n")
            for effect in effectsList:
                if effect[4] == "player":
                    print('[%2d] %s' % (int(effect[0]), effect[1]))
                    print(effect[2])
                    print()

        elif whichType == "AP":
            print("\n[ ALL-PLAYER CATALOGUE: ]\n")
            for effect in effectsList:
                if effect[4] == "all":
                    print('[%2d] %s' % (int(effect[0]), effect[1]))
                    print(effect[2])
                    print()

        elif whichType == int(whichType):
            print("\n[ EFFECT #" + str(whichType) + " ]\n")
            print('[%2d] %s' % (int(effectsList[whichType - 1][0]), effectsList[whichType - 1][1]))
            

    elif whichOption == "O":
        print("\n[ " + curPlayer.plrName + "'s EFFECTS: ]\n")
        for effect in curPlayer.effectsContained:
            print('[%2d] %s' % (int(effect.rngValue), effect.name))
            print(effect.description)
            print()

    else:
        print("Invalid input. Please try again.")
        listEffects(effectsList, curPlayer)

def listPlayers(playerList):
    for player in playerList:
        # format like:
        #  9. Jolyne
        # 10. Johnny
        print("%2d. %s" % (player.number, player.plrName))

        # List the active effects of the player
        for effect in player.effectsContained:
            print("\t[%-2d] %s [%d Turn(s) Left]" % (effect.rngValue, effect.name, effect.duration))

def showMenu(playerList, turnCount, curPlayer, debugMenu):
    # Make a menu with a leaderboard and options to roll the rng or exit
    # Concept menu:
    # [ TURN 7 ]
    #
    # [ PLAYERS ]
    # 1. Jonathan
    #   [10] Pot of Greed [5 Turn(s) Left]
    #   [47] Slow [3 Turn(s) Left]
    # 2. Joseph 
    # 2. Joseph
    #   [3] Speed [1 Turn(s) Left]
    # 3. Jotaro
    # 4. Josuke
    #
    # [ CURRENT PLAYER: Jotaro ]
    # [ ENTER INPUT ]
    # Roll the Dice [D]
    # Move to Next Player [NP]
    # Move to Next Turn [NT]
    # List Abilities [L]
    # End Game [E]

    print("\n[ TURN " + str(turnCount + 1) + " ]\n")
    print("[ PLAYERS ]\n")
    listPlayers(playerList)
    print()

    print("[ CURRENT PLAYER: " + curPlayer.plrName + " ]")
    print("[ ENTER INPUT ]\n")
    print("Roll the Dice [R]")
    print("Move to a Player [P]")
    print("Go to Next Turn [T]")
    print("List Abilities [L]")
    print("End Game [E]")
    if debugMenu:
        print("DEVELOPER Menu [~]")
    print()


    