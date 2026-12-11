import arcade as arc

from mathematics.vector import Vector2
from model.player import Player
from model.rigidbody import RigidBody
from view.game_window import GameWindow


def main() -> None:
    body = RigidBody(Vector2(640.0, 360.0), 240.0)
    player = Player(body)
    GameWindow(width=1280, height=720, title="Heal to Kill", player=player)
    arc.run()


if __name__ == "__main__":
    main()


# print("Hello World")
# print("Hello World")
# print("hi")