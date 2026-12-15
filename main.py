from mathematics.vector import Vector2Int, Vector2
from model.player import Player
from model.rigidbody import RigidBody
from view.drawer import Drawer
from view.fullscreen_switcher import FullscreenSwitcher
from view.movable_direction_inputer import RigidBodyDirectionInputer
from view.window import Window

UPS = 60
TITLE = "Heal to Kill"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(1280, 720)


def main() -> None:
    window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)

    body = RigidBody(Vector2(640, 360), 240.0)
    player = Player(body)

    FullscreenSwitcher.make(window)
    RigidBodyDirectionInputer.make(window, player.rigid_body)
    window.update_started.subscribe(player.update)

    drawer = Drawer()
    window.draw_event.subscribe(lambda: drawer.draw(player))

    window.run()


if __name__ == '__main__':
    main()


# print("Hello World")
# print("Hello World")
# print("hi")