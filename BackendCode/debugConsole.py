from miscFunctions import listEffects
from structs import Effects, Player

def debugAddEffect(player, effectArray, effectMaster):
    for effect in effectArray:
        try:
            effectIndex = int(effect) - 1  # Convert to 0-based index
            if effectIndex < 0 or effectIndex >= len(effectMaster):
                print(f"ERROR: Invalid effect ID '{effect}'")
                continue
            myEffect = Effects(
                int(effectMaster[effectIndex][0]),
                effectMaster[effectIndex][1],
                effectMaster[effectIndex][2],
                int(effectMaster[effectIndex][3]),
                effectMaster[effectIndex][4]
            )
            player.effectsContained.append(myEffect)
            print(f"Effect {myEffect.name} added to player {player.plrName}.")
        except ValueError:
            print(f"ERROR: '{effect}' is not a valid effect ID.")
        except IndexError:
            print(f"ERROR: Invalid effect ID '{effect}'.")

def debugRemoveEffect(player, effectArray):
    removed = False
    for effect in effectArray:
        try:
            effectID = int(effect)
            for playerEffect in player.effectsContained:
                if playerEffect.id == effectID:
                    player.effectsContained.remove(playerEffect)
                    print(f"Effect {playerEffect.name} removed from player {player.plrName}.")
                    removed = True
                    break
            else:
                print(f"ERROR: Effect ID '{effect}' not found for player {player.plrName}.")
        except ValueError:
            print(f"ERROR: '{effect}' is not a valid effect ID.")
    if not removed:
        print(f"No effects were removed from player {player.plrName}.")

# Add a new player to the player list
def debugAddPlayer(playerList, playerName):
    try:
        # Automatically assign the next player number
        playerNumber = len(playerList) + 1
        newPlayer = Player(playerNumber, playerName, [])
        playerList.append(newPlayer)
        print(f"Player '{playerName}' with number {playerNumber} added successfully.")
    except ValueError:
        print(f"ERROR: Player '{playerName}' already exists.")

# Remove an existing player from the player list
def debugRemovePlayer(playerList, playerIndex, currentPlayerIndex):
    # Ensure there are more than 2 players before allowing removal
    if len(playerList) <= 2:
        print("ERROR: There must be at least 2 players in the game.")
        return currentPlayerIndex

    try:
        removedPlayer = playerList.pop(playerIndex)
        print(f"Player '{removedPlayer.plrName}' removed successfully.")
        
        # Adjust the current player index
        if currentPlayerIndex >= len(playerList):
            # If the current player was the last one, move to the first player
            currentPlayerIndex = 0
        elif currentPlayerIndex == playerIndex:
            # If the removed player was the current player, move to the next player
            currentPlayerIndex %= len(playerList)
        
        return currentPlayerIndex
    except IndexError:
        print(f"ERROR: No player found at index {playerIndex}.")
        return currentPlayerIndex

def dynamicDebugMenu(effectMaster, playerList):
    while True:
        debugInput = input("Enter a command: ").strip()
        if not debugInput:
            print("ERROR: No input provided.")
            continue
        
        splitDebug = debugInput.split(" ")

        if splitDebug[0].lower() == "addeffect":
            # addeffect <playerIndex> <effectID1,effectID2,...>
            if len(splitDebug) < 3:
                print("ERROR: Insufficient arguments for 'addeffect'.")
                continue
            try:
                playerIndex = int(splitDebug[1])
                if playerIndex < 0 or playerIndex >= len(playerList):
                    print("ERROR: Invalid player index!")
                    continue
                myPlayer = playerList[playerIndex]

                effectsArray = splitDebug[2].split(",")
                debugAddEffect(myPlayer, effectsArray, effectMaster)
            except ValueError:
                print("ERROR: Player index must be an integer.")

        elif splitDebug[0].lower() == "removeeffect":
            # removeeffect <playerIndex> <effectID1>,<effectID2>,...
            if len(splitDebug) < 3:
                print("ERROR: Insufficient arguments for 'removeeffect'.")
                continue
            try:
                playerIndex = int(splitDebug[1])
                if playerIndex < 0 or playerIndex >= len(playerList):
                    print("ERROR: Invalid player index!")
                    continue
                myPlayer = playerList[playerIndex]

                effectsArray = splitDebug[2].split(",")
                debugRemoveEffect(myPlayer, effectsArray)
            except ValueError:
                print("ERROR: Player index must be an integer.")

        elif splitDebug[0].lower() == "help":
            # Displays all available commands
            print("Available commands:")
            print("addeffect <playerIndex> <effectID1,effectID2,...> - Add effects to a player.")
            print("removeeffect <playerIndex> <effectID1,effectID2,...> - Remove effects from a player.")
            print("removeplayer <playerIndex> - Remove a player from the game.")
            print("addplayer <playerName> - Appends a player to the game.")
            print("help - Display this help message.")
            print("exit - Exit the debug console.")

        elif splitDebug[0].lower() == "removeplayer":
            # removeplayer <playerIndex>
            if len(splitDebug) < 2:
                print("ERROR: Insufficient arguments for 'removeplayer'.")
                continue
            try:
                playerIndex = int(splitDebug[1])
                debugRemovePlayer(playerList, playerIndex, 0)
            except ValueError:
                print("ERROR: Player index must be an integer.")
        
        elif splitDebug[0].lower() == "addplayer":
            # addplayer <playerName>
            if len(splitDebug) < 2:
                print("ERROR: Insufficient arguments for 'addplayer'.")
                continue
            playerName = " ".join(splitDebug[1:])
            debugAddPlayer(playerList, playerName)

        elif splitDebug[0].lower() == "exit":
            print("Exiting debug console.")
            break

        else:
            print(f"ERROR: Unknown command '{splitDebug[0]}'.\nPlease type in \"help\" for the full list of commands.")



