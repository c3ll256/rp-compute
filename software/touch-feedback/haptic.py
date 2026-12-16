"""Zero 3W E+IO bench helper. Only for DRV2605L with LD0832AA-0099F."""
import argparse
from contextlib import closing
import time

ADDRESS = 0x5A
MODE = 0x01
GO = 0x0C


class Feedback:
    def __init__(self, bus):
        self.bus = bus
        self.ready = False
        self.identified = False

    def read(self, reg):
        return self.bus.read_byte_data(ADDRESS, reg)

    def write(self, reg, value):
        self.bus.write_byte_data(ADDRESS, reg, value)

    def wait(self, seconds):
        until = time.monotonic() + seconds
        while self.read(GO) & 1:
            if time.monotonic() >= until:
                raise TimeoutError("DRV2605L busy")
            time.sleep(0.005)
        if self.read(0) & 0x0B:
            self.ready = False
            raise RuntimeError("Check LRA, temperature, current and calibration")

    def calibrate(self, effect=6):
        self.ready = False
        if effect not in (5, 6):
            raise ValueError("Use Sharp Click 5 or 6")
        status = self.read(0)
        if status >> 5 != 7 or status & 3:
            raise RuntimeError("Driver absent, incorrect ID or fault")
        self.identified = True
        self.write(GO, 0)
        self.write(MODE, 7)
        time.sleep(0.002)
        # TI SLOS854D sections 8.5.2, 8.5.6. Conservative first-unit levels.
        # 235 Hz, 300 us sampling. Eq 5 gives 1.18 Vrms, Eq 9 limits peak to 1.78 V.
        for reg, value in [(0x16, 46), (0x17, 84), (0x1A, 0xAA),
                           (0x1B, 0x90), (0x1C, 0xF5), (0x1D, 0x80),
                           (0x1E, 0x30), (0x1F, 0x80)]:
            self.write(reg, value)
        self.write(GO, 1)
        self.wait(2.0)
        self.write(MODE, 0)
        self.write(3, 6)  # LRA library
        self.write(4, effect)
        self.write(5, 0)  # terminate after one effect
        self.ready = True

    def click(self):
        if not self.ready:
            raise RuntimeError("Calibrate first")
        if self.read(GO) & 1:
            return False
        if self.read(0) & 3 or self.read(MODE) & 0x47:
            self.ready = False
            raise RuntimeError("Driver reset or fault")
        self.write(GO, 1)
        return True

    def stop(self):
        self.ready = False
        if self.identified:
            self.write(GO, 0)
            self.write(MODE, 0x40)


def confirmed_click(event):
    # Process a tap-to-click input node, never raw BTN_TOUCH or RDY.
    return (event.type, event.code, event.value) == (1, 0x110, 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bus', required=True, type=int)
    parser.add_argument('--effect', type=int, choices=[5, 6], default=6)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--test', action='store_true')
    mode.add_argument('--click-events', help='Linux input node with confirmed BTN_LEFT')
    args = parser.parse_args()
    from smbus2 import SMBus
    with SMBus(args.bus) as bus:
        motor = Feedback(bus)
        try:
            motor.calibrate(args.effect)
            if args.test:
                time.sleep(0.5)
                motor.click()
                motor.wait(0.5)
            else:
                from evdev import InputDevice
                with closing(InputDevice(args.click_events)) as device:
                    for event in device.read_loop():
                        if confirmed_click(event):
                            motor.click()
        finally:
            motor.stop()


if __name__ == '__main__':
    main()
