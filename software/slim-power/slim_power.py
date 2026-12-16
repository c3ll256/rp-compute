"""Zero 2 W Slim S2. Poll the MAX17048 and request an orderly Linux halt."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import time

ADDRESS = 0x36
EXT, KEY = 24, 7  # physical header pins 18 and 26, BCM numbering


def announce(state, volts, soc):
    """Send one terminal alert on entry to an alarm state when available."""
    if state == "gauge_error":
        msg = "Slim: Battery gauge unavailable. Check external power."
    elif state in ("warning", "critical", "low"):
        action = "Connect power now" if state == "warning" else "Shutdown threshold reached"
        msg = f"Slim: {action}. Battery {soc:.0f}% ({volts:.2f} V)."
    else:
        return
    wall = shutil.which("wall")
    if wall:
        try:
            subprocess.Popen([wall, "-t", "1", msg], stdin=subprocess.DEVNULL)
        except OSError as exc:
            print(f"Terminal notification failed: {exc}", flush=True)


def sample(bus):
    def word(reg):
        return int.from_bytes(bytes(bus.read_i2c_block_data(ADDRESS, reg, 2)), "big")
    if word(8) & 0xFFF0 != 0x0010:
        raise ValueError("Unexpected gauge revision")
    if word(10):
        bus.write_i2c_block_data(ADDRESS, 10, [0, 0])  # active voltage sampling
    volts = word(2) * 78.125e-6
    soc = word(4) / 256
    if not (2.5 <= volts <= 4.5 and soc <= 110):
        raise ValueError("Gauge reading outside operating range")
    return round(volts, 4), min(round(soc, 2), 100)


class Monitor:
    def __init__(self):
        self.low = self.held = self.urgent = None
        self.released = False

    def update(self, now, volts, soc, external, pressed):
        if not pressed:
            self.released = True
            self.held = None
        elif self.released:
            if self.held is None:
                self.held = now
            if now - self.held >= 3:
                return "button"
        if external or volts is None or soc is None:
            self.low = self.urgent = None
            return "external" if external else "gauge_error"
        if volts <= 3.40:
            if self.urgent is None:
                self.urgent = now
            if now - self.urgent >= 0.5:
                return "critical"
        else:
            self.urgent = None
        if volts <= 3.50 or soc <= 10:
            if self.low is None:
                self.low = now
            if now - self.low >= 5:
                return "low"
        else:
            self.low = None
        return "warning" if volts <= 3.60 or soc <= 15 else "battery"


def main():
    import gpiod
    from gpiod.line import Direction, Value
    from smbus2 import SMBus
    parser = argparse.ArgumentParser()
    parser.add_argument("--enable-poweroff", action="store_true")
    parser.add_argument("--status", type=Path)
    args = parser.parse_args()
    if "Raspberry Pi Zero 2 W" not in Path("/proc/device-tree/model").read_text():
        raise SystemExit("Requires the Slim S2 carrier with Raspberry Pi Zero 2 W")
    settings = gpiod.LineSettings(direction=Direction.INPUT)
    state = Monitor()
    last = None
    with gpiod.request_lines("/dev/gpiochip0", consumer="slim-power",
                             config={(EXT, KEY): settings}) as lines, SMBus(1) as bus:
        time.sleep(1)
        while True:
            try:
                volts, soc = sample(bus)
                fault = None
            except (OSError, ValueError) as ex:
                volts = soc = None
                fault = str(ex)
            ext, key = lines.get_values([EXT, KEY])
            external, pressed = ext == Value.ACTIVE, key == Value.INACTIVE
            reason = state.update(time.monotonic(), volts, soc, external, pressed)
            data = json.dumps(dict(volts=volts, percent=soc, external=external,
                                   key=pressed, state=reason, fault=fault, time=time.time()))
            if args.status:
                temp = args.status.with_suffix(".tmp")
                temp.write_text(data+"\n")
                os.replace(temp, args.status)
            if last != (reason, fault) or not args.status:
                print(data, flush=True)
                if args.status and (last is None or last[0] != reason):
                    announce(reason, volts, soc)
                last = (reason, fault)
            if reason in ("critical", "low", "button") and args.enable_poweroff:
                if reason == "button" or lines.get_value(EXT) == Value.INACTIVE:
                    subprocess.run(["systemctl", "poweroff"], check=True)
                    return
            time.sleep(0.5)


if __name__ == "__main__":
    main()
