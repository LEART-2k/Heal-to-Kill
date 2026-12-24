from typing import Callable, Iterable
import arcade as arc
from attrs import define

from mathematics.vector import Vector2Int
from model.protocols import Platform, Player

PlatformsGetter = Callable[[], Iterable[Platform]]


@define
class Drawer:
    _player: Player
    _get_platforms: PlatformsGetter
    _player_shape: Vector2Int

    def draw(self) -> None:
        for platform in self._get_platforms():
            self._draw_platform(platform)

        self._draw_player()

    @staticmethod
    def _draw_platform(platform: Platform) -> None:
        hitbox = platform.hitbox
        rectangle = arc.rect.LBWH(*hitbox.position, *hitbox.shape)
        arc.draw_rect_filled(rectangle, arc.color.GRAY)

    def _draw_player(self) -> None:
        position = self._player.rigid_body.position
        rectangle = arc.rect.XYWH(*position, *self._player_shape.tuple)
        arc.draw_rect_filled(rectangle, arc.color.WHITE)
