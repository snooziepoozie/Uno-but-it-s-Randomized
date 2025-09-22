import random
import time

# Set seed based on time
random.seed(int(time.time()))

def doMathEvent(playerList):

    numQuestions = 5
    rngValue = random.randint(1, numQuestions)

    print("\n[ MATH EVENT ]\n")
    print("Generating math question...\n(seed = " + int(time.time()) + ")\n\n")
    
    pullQuestion(rngValue, playerList)


def pullQuestion(rngValue, playerList):
    # Get a list of random numbers
    # trueAnswer is the answer to the question

    intA = random.randint(1, 1000)
    intB = random.randint(1, 1000)
    intC = random.randint(1, 1000)
    intD = random.randint(1, 1000)
    intE = random.randint(1, 1000)

    # initialize a list of correct and incorrect players
    correctPlayers = []
    incorrectPlayers = []

    if rngValue == 1:
        trueAnswer = bankA(intA, intB, playerList)
    elif rngValue == 2:
        trueAnswer = bankA(intC, intD, playerList)

    for player in playerList:
        print(player.plrName + ", enter your answer: ")
        userAnswer = int(input(""))

        if userAnswer == trueAnswer:
            correctPlayers.append(player)
        else:
            incorrectPlayers.append(player)

    # Display the results
    print("\n[ RESULTS ]\n")
    print("Correct Players: ")
    if len(correctPlayers) == 0:
        print("None of you got it right?!?")
    else:
        for player in correctPlayers:
            print(player.plrName)

# Question Bank

# A + B = answer
def bankA(A, B):
    trueAnswer = A + B
    print("\n%d + %d = [ ? ]\n" % (A, B))

    return trueAnswer

def bankB(A, B, C, D, E):
    x = A + A + B
    y = (C * D) - A
    z = (E * B) - C
    trueAnswer = x + (y * z)
    print("\n%d + %d + %d = x\n" % (A, A, B))
    print("y = (%d * %d) - %d" % (C, D, A))
    print("z = (%d * %d) - %d" % (E, B, C))
    print("x + (y * z) = [ ? ]\n")

    return trueAnswer


def bankC(A, B, C):
    trueAnswer = ( A + B + C ) - B
    print("\n(%d + %d + %d) - %d = [ ? ]\n" % (A, B, C, B))

    return trueAnswer

# x + y = answer
def bankD(A, B):
    x =  (A - B) - B
    y = B * A
    trueAnswer = x + y

    print("\n(%d - %d) - %d = x\n" % (A, B, B))
    print("y = %d * %d" % (B, A))
    print("x + y = [ ? ]\n")

    return trueAnswer



    

    



