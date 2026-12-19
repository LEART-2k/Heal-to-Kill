from attrs import define, field

import model.protocols as proto
from mathematics.rectangle import Rectangle
from mathematics.vector import Vector2
from model.collision_resolver import CollisionResolver
from model.gravity import Gravity
from model.rigidbody import RigidBody


@define(kw_only=True)
class PlayerBody(RigidBody, proto.PlayerBody):
    _shape: Vector2
    _gravity: Gravity
    _collision_resolver: CollisionResolver
    _jump_speed: float = 600.0
    _is_grounded: bool = field(init=False, default=False)

    @property
    def _hitbox(self) -> Rectangle:
        return Rectangle.with_center_at(self._position, self._shape)

    def set_movement_direction(self, direction: Vector2) -> None:
        assert direction.y == 0 and abs(direction.x) <= 1

        self._velocity = self._velocity.with_x(direction.x * self._speed)

    def try_jump(self) -> bool:
        if not self._is_grounded:
            return False

        self._velocity = self._velocity.with_y(self._jump_speed)
        self._is_grounded = False
        return True

    def update(self, dt: float) -> None:
        previous = self._hitbox
        self._velocity = self._gravity.apply(self._velocity, dt)
        super().update(dt)
        self._position, self._velocity, self._is_grounded = self._collision_resolver.resolve(
            previous, self._hitbox, self._velocity
        )
