import arcade as arc
from attrs import define

from model.protocols import PlayerBody
from view.window import Window


@define
class PlayerJumpInputer:
    @classmethod
    def make(cls, window: Window, body: PlayerBody) -> "PlayerJumpInputer":
        self = cls(body)
        window.keyboard_state_changed.subscribe(self._update)
        return self

    _body: PlayerBody
    _was_pressed: bool = False

    def _update(self, keys: set[int]) -> None:
        is_pressed = arc.key.SPACE in keys

        if is_pressed and not self._was_pressed:
            self._body.try_jump()

        self._was_pressed = is_pressed
