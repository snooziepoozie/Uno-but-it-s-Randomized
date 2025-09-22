from dataclasses import dataclass
import collections


@dataclass
# This class is used to store the effects of the cards
class Effects:
    rngValue: int
    name: str
    description: str
    duration: int
    affectsWho: str
    

@dataclass
# This class is used to store the players
class Player:
    number: int
    plrName: str
    effectsContained: list[Effects]




