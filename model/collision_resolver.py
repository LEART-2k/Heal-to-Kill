from attrs import frozen

from mathematics.rectangle import Rectangle
from mathematics.vector import Vector2
from model.protocols import Platform


@frozen
class CollisionResolver:
    _platform: Platform

    def resolve(self, previous: Rectangle, current: Rectangle,
                velocity: Vector2) -> tuple[Vector2, Vector2, bool]:
        *_, previous_bottom = previous.left_right_up_bottom
        left, right, _, bottom = current.left_right_up_bottom
        platform_left, platform_right, top, _ = self._platform.hitbox.left_right_up_bottom

        above_platform = left < platform_right and right > platform_left
        crossed_top = previous_bottom >= top >= bottom

        if velocity.y <= 0 and above_platform and crossed_top:
            center_y = top + current.shape.y * 0.5
            return current.center.with_y(center_y), velocity.with_y(0.0), True

        return current.center, velocity, False
