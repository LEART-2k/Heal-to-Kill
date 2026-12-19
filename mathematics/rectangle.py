from attrs import frozen

from mathematics.vector import Vector2


@frozen
class Rectangle:
    @classmethod
    def with_center_at(cls, center: Vector2, shape: Vector2) -> "Rectangle":
        position = center - shape * 0.5
        return cls(position, shape)

    _position: Vector2
    _shape: Vector2

    @property
    def position(self) -> Vector2:
        return self._position

    @property
    def shape(self) -> Vector2:
        return self._shape

    @property
    def center(self) -> Vector2:
        return self._position + self._shape * 0.5

    @property
    def left_right_up_bottom(self) -> tuple[float, float, float, float]:
        left = self._position.x
        bottom = self._position.y
        right = left + self._shape.x
        up = bottom + self._shape.y
        return left, right, up, bottom

    def overlaps(self, other: "Rectangle") -> bool:
        left, right, up, bottom = self.left_right_up_bottom
        other_left, other_right, other_up, other_bottom = other.left_right_up_bottom

        return (max(left, other_left) < min(right, other_right) and
                max(bottom, other_bottom) < min(up, other_up))
