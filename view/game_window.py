import arcade as arc

from model.protocols import HasPosition


class GameWindow(arc.Window):
    def __init__(
        self, width: int, height: int, title: str, player: HasPosition
    ) -> None:
        super().__init__(width=width, height=height, title=title)
        self.__player: HasPosition = player

    def on_draw(self) -> None:
        self.clear()
        position = self.__player.position
        rectangle = arc.rect.XYWH(position.x, position.y, 36, 54)
        arc.draw_rect_filled(rectangle, arc.color.WHITE)

    def on_key_press(self, symbol: int, modifiers: int) -> None:
        if symbol == arc.key.F11:
            self.set_fullscreen(not self.fullscreen)
