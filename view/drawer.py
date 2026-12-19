import arcade as arc
from attrs import define

from mathematics.vector import Vector2Int
from model.protocols import Platform, Player


@define
class Drawer:
    _player_shape: Vector2Int = Vector2Int(36, 54)

    def draw(self, player: Player, platform: Platform) -> None:
        self._draw_platform(platform)
        self._draw_player(player)

    def _draw_platform(self, platform: Platform) -> None:
        hitbox = platform.hitbox
        rectangle = arc.rect.LBWH(*hitbox.position.tuple, *hitbox.shape.tuple)
        arc.draw_rect_filled(rectangle, arc.color.GRAY)

    def _draw_player(self, player: Player) -> None:
        position = player.rigid_body.position
        rectangle = arc.rect.XYWH(position.x, position.y, *self._player_shape.tuple)
        arc.draw_rect_filled(rectangle, arc.color.WHITE)
