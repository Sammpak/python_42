from abc import ABC, abstractmethod


class HealCapability(ABC):
    @abstractmethod
    def heal(self) -> str:
        pass


class TransformCapability(ABC):
    @abstractmethod
    def revert(self) -> str:
        pass

    @abstractmethod
    def transform(self) -> str:
        pass
