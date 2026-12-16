import unittest
from unittest.mock import patch
from slim_power import Monitor, sample, announce


class Checks(unittest.TestCase):
    @patch("slim_power.shutil.which", return_value="/usr/bin/wall")
    @patch("slim_power.subprocess.Popen")
    def test_notification(self, popen, which):
        announce("external", None, None)
        popen.assert_not_called()
        announce("warning", 3.56, 14)
        self.assertIn("14% (3.56 V)", popen.call_args[0][0][-1])
        announce("gauge_error", None, None)
        self.assertIn("unavailable", popen.call_args[0][0][-1])

    def test_boot_and_recovery(self):
        m = Monitor()
        for t in (0, 8):
            self.assertEqual(m.update(t, None, None, False, True), "gauge_error")
        self.assertEqual(m.update(9, 3.4, 9, False, False), "warning")
        self.assertEqual(m.update(9.5, 3.4, 9, True, False), "external")
        self.assertEqual(m.update(10, 3.4, 9, False, False), "warning")
        self.assertEqual(m.update(10.5, 3.65, 15, False, False), "warning")
        self.assertEqual(m.update(16, 3.65, 16, False, False), "battery")

    def test_scale(self):
        class Gauge:
            def read_i2c_block_data(self, addr, reg, size):
                return {8:[0, 18], 10:[0, 0], 2:[190, 0], 4:[27, 128]}[reg]
        self.assertEqual(sample(Gauge()), (3.8, 27.5))

    def test_power(self):
        m = Monitor()
        for t, v, s, ext, expected in [
            (0, 3.8, 60, False, "battery"), (1, 3.59, 35, False, "warning"),
            (2, 3.45, 16, False, "warning"), (6, 3.3, 5, True, "external"),
            (7, 3.45, 16, False, "warning"), (10, None, None, False, "gauge_error"),
            (11, 3.6, 9, False, "warning"), (16, 3.6, 9, False, "low"),
            (17, 3.2, 1, True, "external"), (18, 3.3, 30, False, "warning"),
            (18.5, 3.3, 30, False, "critical")]:
            self.assertEqual(m.update(t, v, s, ext, False), expected)

    def test_key(self):
        m = Monitor()
        for t, pressed in [(0, True), (4, True), (5, False), (6, True), (8, True)]:
            self.assertEqual(m.update(t, 4, 80, True, pressed), "external")
        self.assertEqual(m.update(9, 4, 80, True, True), "button")
