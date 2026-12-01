from ..elements import create_air                # relatif
from alchemy.potions import strength_potion      # absolu
from elements import create_fire                 # absolu (racine)


def lead_to_gold() -> str:
    return ("Recipe transmuting Lead to Gold: "
            f"brew '{create_air()}' and '{strength_potion()}' "
            f"mixed with '{create_fire()}'")
