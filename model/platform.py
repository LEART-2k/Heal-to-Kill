from attrs import frozen

import model.protocols as proto
from mathematics.rectangle import Rectangle


@frozen
class Platform(proto.Platform):
    _hitbox: Rectangle

    @property
    def hitbox(self) -> Rectangle:
        return self._hitbox
