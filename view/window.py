import arcade as arc

from mathematics.vector import Vector2Int
from observer import Event, OnEventSubscriber


class Window(arc.Window):
    def __init__(self, ups: float, is_fullscreen: bool, title: str, screen_shape: Vector2Int) -> None:
        dt = 1 / ups
        super().__init__(screen_shape.x,
                         screen_shape.y,
                         title,
                         vsync=True,
                         samples=2,
                         fullscreen=is_fullscreen,
                         center_window=True,
                         update_rate=dt,
                         fixed_rate=dt,
                         draw_rate=dt)
        self.background_color = arc.color.BLACK
        self._pressed_keys = set[int]()
        self._update_started = Event[float, None]()
        self._draw = Event[None]()
        self._keyboard_state_changed = Event[set[int], None]()

    @property
    def update_started(self) -> OnEventSubscriber[float, None]:
        return self._update_started.subscriber

    @property
    def draw_event(self) -> OnEventSubscriber[None]:
        return self._draw.subscriber

    @property
    def keyboard_state_changed(self) -> OnEventSubscriber[set[int], None]:
        return self._keyboard_state_changed.subscriber

    @property
    def pressed_keys(self) -> set[int]:
        return self._pressed_keys.copy()

    def on_update(self, dt: float) -> None:
        self._update_started.invoke(dt)

    def on_draw(self) -> None:
        self.clear()
        self._draw.invoke()

    def on_key_press(self, symbol: int, modifiers: int) -> None:
        self._pressed_keys.add(symbol)
        self._keyboard_state_changed.invoke(self.pressed_keys)

    def on_key_release(self, symbol: int, modifiers: int) -> None:
        self._pressed_keys.discard(symbol)
        self._keyboard_state_changed.invoke(self.pressed_keys)

    def on_deactivate(self) -> None:
        self._pressed_keys.clear()
        self._keyboard_state_changed.invoke(self.pressed_keys)
