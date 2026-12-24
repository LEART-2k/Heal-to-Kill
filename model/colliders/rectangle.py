from attrs import frozen

import model.protocols as proto
from mathematics.rectangle import Rectangle
from mathematics.vector import Vector2


@frozen
class ColliderRectangle(proto.ColliderRectangle):
    _shape: Vector2

    @property
    def shape(self) -> Vector2:
        return self._shape

    def is_colliding_with(self, other: proto.Collider, self_position: Vector2, other_position: Vector2) -> bool:
        if not isinstance(other, proto.ColliderRectangle):
            return False

        first = Rectangle(self_position, self._shape)
        second = Rectangle(other_position, other.shape)
        return first.overlaps(second)
