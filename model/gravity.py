from attrs import frozen
from mathematics.vector import Vector2


@frozen
class Gravity:
    _acceleration: float

    def apply(self, velocity: Vector2, dt: float) -> Vector2:
        return velocity.with_y(velocity.y - self._acceleration * dt)
