import unittest
from types import SimpleNamespace
from haptic import Feedback, confirmed_click, ADDRESS, GO


class Bus:
    def __init__(self):
        self.reg = {0: 0xe0}
        self.cal_failed = False

    def read_byte_data(self, address, reg):
        assert address == ADDRESS
        return self.reg.get(reg, 0)

    def write_byte_data(self, address, reg, value):
        assert address == ADDRESS
        self.reg[reg] = value
        if reg == GO and value and self.reg[1] == 7:
            self.reg[GO] = 0
            if self.cal_failed:
                self.reg[0] |= 8


class TestFeedback(unittest.TestCase):
    def test_single(self):
        b = Bus()
        f = Feedback(b)
        f.calibrate()
        self.assertEqual([b.reg[i] for i in (3, 4, 5)], [6, 6, 0])
        self.assertTrue(f.click())
        self.assertFalse(f.click())
        f.stop()
        self.assertEqual(b.reg[GO], 0)
        self.assertEqual(b.reg[1], 0x40)

    def test_filter(self):
        events = [(1, 0x14a, 1), (2, 0, 2), (1, 0x110, 0), (1, 0x110, 2), (1, 0x110, 1)]
        self.assertEqual([confirmed_click(SimpleNamespace(type=t, code=c, value=v))
                          for t,c,v in events], [False]*4 + [True])

    def test_fault(self):
        b = Bus()
        b.cal_failed = True
        f = Feedback(b)
        with self.assertRaises(RuntimeError):
            f.calibrate()
        with self.assertRaises(RuntimeError):
            f.click()

    def test_wrong_device(self):
        b = Bus()
        b.reg[0] = 0
        f = Feedback(b)
        with self.assertRaises(RuntimeError):
            f.calibrate()
        f.stop()
        self.assertEqual(b.reg, {0: 0})
