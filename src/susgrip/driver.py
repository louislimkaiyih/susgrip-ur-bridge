# src/susgrip/driver.py


class RealSusGripModbus:
    """
    Placeholder for the real SusGrip driver (office work).
    Same interface as MockSusGrip, but internally uses Modbus RTU.
    """

    def __init__(self, port: str, slave_id: int, baudrate: int = 115200):
        self.port = port
        self.slave_id = slave_id
        self.baudrate = baudrate
        self.client = None  # later: ModbusSerialClient

    def connect(self) -> bool:
        # TODO (office): create ModbusSerialClient and connect
        raise NotImplementedError

    def activate(self) -> bool:
        # TODO (office): write command register to activate
        raise NotImplementedError

    def open(self):
        # TODO (office): write position register to "open"
        raise NotImplementedError

    def close(self):
        # TODO (office): write position register to "close"
        raise NotImplementedError

    def set_position_mm(self, mm: int):
        # TODO (office): convert mm -> register value and write
        raise NotImplementedError

    def read_status(self) -> dict:
        # TODO (office): read status registers and return dict
        raise NotImplementedError
