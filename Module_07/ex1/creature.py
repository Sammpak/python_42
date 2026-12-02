from .capabilities import HealCapability, TransformCapability
from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, creature_type: str) -> None:
        self._name = name
        self.creature_type = creature_type

    def describe(self) -> str:
        return f"{self._name} is a {self.creature_type} type Creature"

    @abstractmethod
    def attack(self) -> str:
        pass


class Sproutling(Creature, HealCapability):
    def heal(self) -> str:
        return f"{self._name} heals itself for a small amount"

    def attack(self) -> str:
        return f"{self._name} is using Vine Whip"


class Bloomelle(Creature, HealCapability):
    def heal(self) -> str:
        return f"{self._name} is healing"

    def attack(self) -> str:
        return f"{self._name} uses Petal Dance!"


class Shiftling(Creature, TransformCapability):
    def __init__(self, name: str, type_crea: str,
                 is_transformed: bool = False) -> None:
        super().__init__(name, type_crea)
        self._is_transformed = is_transformed

    def transform(self) -> str:
        self._is_transformed = True
        return f"{self._name} shifts into a sharper form!"

    def revert(self) -> str:
        self._is_transformed = False
        return f"{self._name} returns to normal."

    def attack(self) -> str:
        if self._is_transformed:
            return f"{self._name} performs a boosted strike"
        else:
            return f"{self._name} attacks normally"


class Morphagon(Creature, TransformCapability):
    def __init__(self, name: str, type_crea: str,
                 is_transformed: bool = False) -> None:
        super().__init__(name, type_crea)
        self._is_transformed = is_transformed

    def transform(self) -> str:
        self._is_transformed = True
        return f"{self._name} morphs into a dragonic battle form!"

    def revert(self) -> str:
        self._is_transformed = False
        return f"{self._name} stabilizes its form"

    def attack(self) -> str:
        if self._is_transformed:
            return f"{self._name} unleashes a devastating morph strike"
        else:
            return f"{self._name} attacks normally"
