from typing import Callable, Iterable

from attrs import frozen

import model.protocols as proto
from mathematics.rectangle import Rectangle
from mathematics.vector import Vector2


@frozen
class CollisionResolver:
    _get_platforms: Callable[[], Iterable[proto.Platform]]

    def resolve(self, previous: Rectangle, current: Rectangle,
                velocity: Vector2) -> tuple[Vector2, Vector2, bool]:
        if velocity.y > 0:
            return current.center, velocity, False

        top = self._get_landing_height(previous, current)

        if top is None:
            return current.center, velocity, False

        center_y = top + current.shape.y * 0.5
        return current.center.with_y(center_y), velocity.with_y(0.0), True

    def _get_landing_height(self, previous: Rectangle, current: Rectangle) -> float | None:
        *_, previous_bottom = previous.left_right_up_bottom
        left, right, _, bottom = current.left_right_up_bottom
        landing_height: float | None = None

        for platform in self._get_platforms():
            platform_left, platform_right, top, _ = platform.hitbox.left_right_up_bottom
            overlaps_x = left < platform_right and right > platform_left
            crossed_top = previous_bottom >= top >= bottom

            if overlaps_x and crossed_top:
                if landing_height is None or top > landing_height:
                    landing_height = top

        return landing_height
