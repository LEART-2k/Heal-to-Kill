import arcade as arc
from attrs import define

from view.window import Window


@define
class FullscreenSwitcher:
    @classmethod
    def make(cls, window: Window) -> "FullscreenSwitcher":
        self = cls(window)
        window.keyboard_state_changed.subscribe(self._update)
        return self

    _window: Window
    _was_pressed: bool = False

    def _update(self, keys: set[int]) -> None:
        is_pressed = arc.key.F11 in keys
        should_switch = is_pressed and not self._was_pressed
        self._was_pressed = is_pressed

        if should_switch:
            self._window.set_fullscreen(not self._window.fullscreen)
