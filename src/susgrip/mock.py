# src/susgrip/mock.py

import time

class MockSusGrip:
    """
    A fake SusGrip that behaves like a real gripper (but only in software).
    This lets you test your integration without hardware.
    """

    def __init__(self):
        self.activated = False
        self.position_mm = 0      # 0 = fully open, bigger = more closed (example)
        self.moving = False
        self.last_command = None

    def connect(self):
        # pretend to connect
        return True

    def activate(self):
        self.activated = True
        self.last_command = "ACTIVATE"
        return True

    def open(self):
        if not self.activated:
            raise RuntimeError("Gripper not activated yet")
        self._move_to(0)
        self.last_command = "OPEN"

    def close(self):
        if not self.activated:
            raise RuntimeError("Gripper not activated yet")
        # pick some “closed” value for testing
        self._move_to(60)
        self.last_command = "CLOSE"

    def set_position_mm(self, mm: int):
        if not self.activated:
            raise RuntimeError("Gripper not activated yet")
        self._move_to(mm)
        self.last_command = f"SET_POSITION {mm}"

    def read_status(self):
        """
        Return a simple status dictionary (easy to print / debug).
        """
        return {
            "activated": self.activated,
            "position_mm": self.position_mm,
            "moving": self.moving,
            "last_command": self.last_command,
        }

    def _move_to(self, target_mm: int):
        self.moving = True
        time.sleep(0.2)  # pretend it takes time to move
        self.position_mm = target_mm
        self.moving = False