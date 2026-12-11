import arcade as arc

import model.protocols as proto
from mathematics.vector import Vector2


class GameWindow(arc.Window):
    def __init__(
        self,
        width: int,
        height: int,
        title: str,
        player: proto.Player,
    ) -> None:
        super().__init__(width=width, height=height, title=title)
        self.__player: proto.Player = player
        self.__pressed_keys: set[int] = set()

    def on_draw(self) -> None:
        self.clear()
        position = self.__player.rigid_body.position
        rectangle = arc.rect.XYWH(position.x, position.y, 36, 54)
        arc.draw_rect_filled(rectangle, arc.color.WHITE)

    def on_key_press(self, symbol: int, modifiers: int) -> None:
        if symbol == arc.key.F11:
            self.set_fullscreen(not self.fullscreen)
        elif symbol in (arc.key.A, arc.key.D):
            self.__pressed_keys.add(symbol)

    def on_key_release(self, symbol: int, modifiers: int) -> None:
        self.__pressed_keys.discard(symbol)

    def on_update(self, dt: float) -> None:
        right = arc.key.D in self.__pressed_keys
        left = arc.key.A in self.__pressed_keys
        direction = Vector2(float(int(right) - int(left)), 0.0)

        self.__player.rigid_body.set_movement_direction(direction)
        self.__player.update(dt)
