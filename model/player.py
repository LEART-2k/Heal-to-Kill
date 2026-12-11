from mathematics.vector import Vector2
from model.protocols import HasPosition


class Player(HasPosition):
    def __init__(self, position: Vector2) -> None:
        self.__position: Vector2 = position

    @property
    def position(self) -> Vector2:
        return self.__position

    def move(self, offset: Vector2) -> None:
        self.__position = self.__position + offset
