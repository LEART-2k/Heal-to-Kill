import arcade

from mathematics.vector import Vector2
from model.player import Player
from view.game_window import GameWindow


def main() -> None:
    player = Player(position=Vector2(640.0, 360.0))
    GameWindow(width=1280, height=720, title="Heal to Kill", player=player)
    arcade.run()


if __name__ == "__main__":
    main()


# print("Hello World")
# print("Hello World")
# print("hi")