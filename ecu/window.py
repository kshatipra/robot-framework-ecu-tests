"""A simulated control unit (ECU) for one electric car window.

Position 0 is closed and 100 is fully open. The time is simulated: step() moves it on by 10 ms.
"""

from enum import Enum

STEP = 0.01             # seconds
SPEED = 25.0            # percent of the way per second
MIN_VOLTAGE = 9.0       # below this the motor stays off
NORMAL_CURRENT = 5.0    # ampere
BLOCKED_CURRENT = 18.0  # the motor pushes against something
PINCH_CURRENT = 12.0    # above this, something is in the way
PINCH_TIME = 0.05       # seconds the current must be that high, so that a short peak is ignored
OPEN_AFTER_PINCH = 20.0  # percent


class Motor(Enum):
    OFF = "off"
    OPENING = "opening"
    CLOSING = "closing"


class WindowEcu:
    def __init__(self, pinch_protection: bool = True):
        # What the outside world does. The tests change these.
        self.ignition = True
        self.voltage = 12.0
        self.button: Motor = Motor.OFF
        self.obstacle_at: float | None = None

        self.position = 0.0
        self.motor = Motor.OFF
        self.fault_code: str | None = None
        self._pinch_protection = pinch_protection
        self._high_current_time = 0.0
        self._open_until: float | None = None  # set while the window backs off from an obstacle
        self._wait_for_release = False

    @property
    def current(self) -> float:
        """Motor current in ampere."""
        if self.motor == Motor.OFF:
            return 0.0
        return BLOCKED_CURRENT if self._blocked() else NORMAL_CURRENT

    def _blocked(self) -> bool:
        return (self.motor == Motor.CLOSING and self.obstacle_at is not None
                and self.position <= self.obstacle_at)

    def step(self) -> None:
        self._decide()
        self._move()
        self._watch_current()

    def _decide(self) -> None:
        if self.button == Motor.OFF:
            self._wait_for_release = False

        if self.voltage < MIN_VOLTAGE:
            self.motor = Motor.OFF
            self.fault_code = "LOW_VOLTAGE"
            self._open_until = None
        elif self._open_until is not None:
            # Backing off goes first. Neither the button nor the ignition can stop it.
            self.motor = Motor.OPENING
        elif not self.ignition or self._wait_for_release:
            self.motor = Motor.OFF
        else:
            self.motor = self.button

    def _move(self) -> None:
        if self.motor == Motor.OPENING:
            self.position = min(100.0, self.position + SPEED * STEP)
        elif self.motor == Motor.CLOSING and not self._blocked():
            self.position = max(0.0, self.position - SPEED * STEP)

        if self._open_until is not None and self.position >= self._open_until:
            self._open_until = None
            self._wait_for_release = True  # otherwise a held button would close it right away
            self.motor = Motor.OFF
        elif (self.motor, self.position) in ((Motor.OPENING, 100.0), (Motor.CLOSING, 0.0)):
            self.motor = Motor.OFF

    def _watch_current(self) -> None:
        self._high_current_time = self._high_current_time + STEP if self.current > PINCH_CURRENT else 0.0
        if self._pinch_protection and self._high_current_time >= PINCH_TIME:
            self.fault_code = "PINCH"
            self._open_until = min(100.0, self.position + OPEN_AFTER_PINCH)
            self._high_current_time = 0.0
