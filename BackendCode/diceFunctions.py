# move dice functions from functions.py to here

import random
import csv
from dataclasses import dataclass
from structs import Effects, Player


# Dice Rolling Functions

# Rolls a random number between 1 and the number of effects
def rollRng(numEffects):
    rngValue = random.randint(1, numEffects)
    return rngValue

# ( void type function )
# Reads the effect from the list depending on rngNum
def readEffect(effectsList, rngNum):
    #format print statement
    print('[%2d] %s' % (rngNum, effectsList[rngNum -1][1]))
    print(effectsList[rngNum -1][2])

# Assigns the effect to the player
def assignEffect(playerList, effectsMaster, rngValue, curPlayer):
    # check if the effect affects all players
    if effectsMaster[rngValue - 1][4] == "all":
        for player in playerList:
            # Create a new instance of the effect for each player
            myEffect = Effects(
                int(effectsMaster[rngValue - 1][0]),
                effectsMaster[rngValue - 1][1],
                effectsMaster[rngValue - 1][2],
                int(effectsMaster[rngValue - 1][3]),
                effectsMaster[rngValue - 1][4]
            )
            player.effectsContained.append(myEffect)
    else:
        # Create a new instance of the effect for the current player
        myEffect = Effects(
            int(effectsMaster[rngValue - 1][0]),
            effectsMaster[rngValue - 1][1],
            effectsMaster[rngValue - 1][2],
            int(effectsMaster[rngValue - 1][3]),
            effectsMaster[rngValue - 1][4]
        )
        curPlayer.effectsContained.append(myEffect)

# Handles special dice rolls using cases
# # For now, this only applies for "Math!" events
def doSpecialEvent(effect, playerList):

        # User rolls the math event, do the doMath
        if effect.name == "Math!":
            print ("[ SPECIAL EVENT ]\n")
            doMathEvent(playerList)