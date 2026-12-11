from abc import ABC, abstractmethod

from mathematics.vector import Vector2


class HasPosition(ABC):
    @property
    @abstractmethod
    def position(self) -> Vector2:
        ...
