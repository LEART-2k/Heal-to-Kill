from abc import ABC, ABCMeta, abstractmethod

from mathematics.rectangle import Rectangle
from mathematics.vector import Vector2


class Collider(ABC):
    @abstractmethod
    def is_colliding_with(self, other: "Collider", self_position: Vector2, other_position: Vector2) -> bool:
        ...


class ColliderRectangle(Collider, metaclass=ABCMeta):
    @property
    @abstractmethod
    def shape(self) -> Vector2:
        ...


class RigidBody(ABC):
    @property
    @abstractmethod
    def position(self) -> Vector2:
        ...

    @property
    @abstractmethod
    def velocity(self) -> Vector2:
        ...

    @abstractmethod
    def set_movement_direction(self, direction: Vector2) -> None:
        ...

    @abstractmethod
    def update(self, dt: float) -> None:
        ...


class PlayerBody(RigidBody):
    @abstractmethod
    def try_jump(self) -> bool:
        ...


class Player(ABC):
    @property
    @abstractmethod
    def rigid_body(self) -> RigidBody:
        ...

    @abstractmethod
    def update(self, dt: float) -> None:
        ...


class Platform(ABC):
    @property
    @abstractmethod
    def hitbox(self) -> Rectangle:
        ...
