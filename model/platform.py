from attrs import frozen

import model.protocols as proto
from mathematics.rectangle import Rectangle
from mathematics.vector import Vector2


@frozen
class Platform(proto.Platform):
    @classmethod
    def make(cls, *, position: Vector2, shape: Vector2) -> "Platform":
        return cls(Rectangle(position, shape))

    _hitbox: Rectangle

    @property
    def hitbox(self) -> Rectangle:
        return self._hitbox
