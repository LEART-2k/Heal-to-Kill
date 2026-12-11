from attrs import define

import model.protocols as proto


@define
class Player(proto.Player):
    _rigid_body: proto.RigidBody

    @property
    def rigid_body(self) -> proto.RigidBody:
        return self._rigid_body

    def update(self, dt: float) -> None:
        self._rigid_body.update(dt)
