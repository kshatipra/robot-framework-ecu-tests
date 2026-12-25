"""The keywords that the .robot files use to talk to the simulated ECU."""

from robot.api.deco import keyword, library

from ecu.window import STEP, Motor, WindowEcu

BUTTONS = {"open": Motor.OPENING, "close": Motor.CLOSING}


@library(scope="TEST")  # every test gets a new ECU
class WindowLibrary:
    def __init__(self, pinch_protection: bool = True):
        self.ecu = WindowEcu(pinch_protection)

    @keyword("The window is ${position:\\d+} percent open")
    def set_position(self, position: float):
        self.ecu.position = position

    @keyword("The ignition is ${state:on|off}")
    def set_ignition(self, state: str):
        self.ecu.ignition = state == "on"

    @keyword("The battery has ${voltage} volts")
    def set_voltage(self, voltage: float):
        self.ecu.voltage = voltage

    @keyword("Something is in the way at ${position} percent")
    def put_obstacle(self, position: float):
        self.ecu.obstacle_at = position

    @keyword("The way is free again")
    def remove_obstacle(self):
        self.ecu.obstacle_at = None

    @keyword("The ${button:open|close} button is held for ${seconds} seconds")
    def hold_button(self, button: str, seconds: float):
        self.ecu.button = BUTTONS[button]
        self.wait(seconds)

    @keyword("The button is released")
    def release_button(self):
        self.ecu.button = Motor.OFF
        self.ecu.step()

    @keyword("${seconds} seconds pass")
    def wait(self, seconds: float):
        """Simulated time, so the tests don't really wait."""
        for _ in range(round(seconds / STEP)):
            self.ecu.step()

    @keyword("The window should be ${expected:[\\d.]+} percent open")
    def check_position(self, expected: float):
        if abs(self.ecu.position - expected) > 0.5:
            raise AssertionError(f"The window is {self.ecu.position:.1f} percent open, expected {expected}.")

    @keyword("The motor should be ${expected:off|opening|closing}")
    def check_motor(self, expected: str):
        if self.ecu.motor.value != expected:
            raise AssertionError(f"The motor is {self.ecu.motor.value}, expected {expected}.")

    @keyword("The fault code should be ${expected}")
    def check_fault(self, expected: str):
        actual = self.ecu.fault_code or "none"
        if actual != expected:
            raise AssertionError(f"The fault code is {actual}, expected {expected}.")
