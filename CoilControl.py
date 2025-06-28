import time
import board
import busio

from adafruit_motorkit import MotorKit
from smbus2 import SMBus


I2C_BUS_NUM = 1  # default on rpi
MOTOR_HAT_ADDRS = [0x60, 0x61, 0x62, 0x63]  # common ones, might have to change later


class CoilController:
    def __init__(self):
        self._i2c_bus = busio.I2C(board.SCL, board.SDA)
        self._hats = self._detect_motor_hats()

    def _detect_motor_hats(self):
        detected = []
        devices = self._scan_bus()

        for addr in MOTOR_HAT_ADDRS:
            if addr in devices:
                try:
                    hat = MotorKit(addr, i2c=busio.I2C(board.SCL, board.SDA))
                    detected.append((addr, hat))
                    print(f"Motor HAT found at 0x{addr:X}")
                except Exception as e:
                    print(f"Could not connect to HAT at addr 0x{addr:X}: {e}")

        return detected  # list of tuples of addr, hat
    
    def power_on_coil(self, hat_index, motor_number, throttle=1.0, duration=1.0):
        if hat_index >= len(self._hats):
            raise IndexError("Invalid hat index", hat_index)
        
        addr, hat = self._hats[hat_index]

        motor_obj = getattr(hat, f"motor{motor_number}")
        print(f"powering on coil of HAT: 0x{addr:X}, coil number: {motor_number}")

        motor_obj.throttle = throttle
        time.sleep(duration)
        motor_obj.throttle = 0.0

    def test_all_coils(self, duration=1.0):
        for idx, (addr, hat) in enumerate(self._hats):
            for motor_num in [1, 2, 3, 4]:
                self.power_on_coil(hat_index=idx, motor_number=motor_num, duration=duration)
                time.sleep(1.0)

    def _scan_bus(self):
        devices = []
        with SMBus(I2C_BUS_NUM) as bus:
            for addr in range(0x03, 0x77 + 1):
                try:
                    bus.write_quick(addr)
                    devices.append(addr)
                except Exception as e:
                    pass # Ignore Missing

        return devices 


if __name__ == "__main__":
    controller = CoilController()
    controller.test_all_coils(2.0)

