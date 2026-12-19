from mathematics.rectangle import Rectangle
from mathematics.vector import Vector2Int, Vector2
from model.collision_resolver import CollisionResolver
from model.gravity import Gravity
from model.platform import Platform
from model.player import Player
from model.player_body import PlayerBody
from view.drawer import Drawer
from view.fullscreen_switcher import FullscreenSwitcher
from view.movable_direction_inputer import RigidBodyDirectionInputer
from view.player_jump_inputer import PlayerJumpInputer
from view.window import Window

UPS = 60
TITLE = "Heal to Kill"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(1280, 720)
PLAYER_SHAPE = Vector2Int(36, 54)
FLOOR_HEIGHT = 80
GRAVITY = 1500.0


def main() -> None:
    window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)

    floor_shape = Vector2(SCREEN_SHAPE.x, FLOOR_HEIGHT)
    floor = Platform(Rectangle(Vector2.zero(), floor_shape))

    body = PlayerBody(position=Vector2(640, 360),
                      speed=240.0,
                      shape=PLAYER_SHAPE.as_vector2,
                      gravity=Gravity(GRAVITY),
                      collision_resolver=CollisionResolver(floor))
    player = Player(body)

    FullscreenSwitcher.make(window)
    RigidBodyDirectionInputer.make(window, player.rigid_body)
    PlayerJumpInputer.make(window, body)
    window.update_started.subscribe(player.update)

    drawer = Drawer(PLAYER_SHAPE)
    window.draw_event.subscribe(lambda: drawer.draw(player, floor))
    window.run()


if __name__ == '__main__':
    main()

# print("Hello World")
# print("Hello World")
# print("hi")
