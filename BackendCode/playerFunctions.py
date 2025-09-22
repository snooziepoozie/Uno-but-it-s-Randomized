from structs import Effects, Player
from dataclasses import dataclass

# Updates the effect timer by decrementing it. If it goes below 0, remove the effect from the list
# try to use the turnAt variable to determine if the effect is still active
def updateEffectTimer(playerList):

    #FIX ME: This function is not working as intended
    # it only removes one at a time per turn
    # it should remove all effects (i.e, if there are 2 or more) that are expired in one turn
    # how it happened: the code cannot differentiate between effects that belong to multiple players
    # this is prevalent for effects that affect all players
    # this means that if one player has...
    # DEBUG: A's Effect The Cheese Touch has 0 , from 1, turns left.
    # then B's Cheese Touch will have...
    # DEBUG: B's Effect The Cheese Touch has -1 , from 0, turns left.
    # The code is supposed to be:
    # DEBUG: A's Effect The Cheese Touch has 0 , from 1, turns left.
    # DEBUG: B's Effect The Cheese Touch has 0 , from 1, turns left.
    # in other words, A and B's Cheese Touch should expire at the same time

    for player in playerList:
        effects_to_remove = []  # Initialize as an empty list

        for effect in player.effectsContained:

            effect.duration -= 1

            if effect.duration <= 0:
                effects_to_remove.append(effect)

        for effect in effects_to_remove:
            player.effectsContained.remove(effect)

    return playerList



# This function is used to decrement the duration of an effect
# and remove it from the list if the duration is less than 0
def decrementEffectDuration(curPlayer):
    for effect in curPlayer.effectsContained:
        
        if effect.duration < 0:
            curPlayer.effectsContained.remove(effect)

        else:
            effect.duration -= 1

def moveToPlayer(playerList):
    # Essentially, manually move to another player
    # Check if the player exists
    # This returns the player who the user wants to move to

    print("Enter the player number you want to move to: ")
    myPlayerNumber = int(input())

    # Check for incorrect input
    if myPlayerNumber > len(playerList) or myPlayerNumber < 1:
        print("Invalid Input: Player does not exist.")
        moveToPlayer(playerList)

    return playerList[myPlayerNumber - 1]



