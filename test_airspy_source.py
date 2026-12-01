"""Exercise Airspy Mini setup and float IQ delivery without attached hardware."""
import ctypes as C
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "_internal"))
from meteorrx import airspy


class FakeAirspy:
    def __init__(self):
        self.calls = []

    def airspy_list_devices(self, serials, count):
        serials[0] = 0x1234ABCD
        return 1

    def airspy_open_sn(self, device, serial):
        assert serial == 0x1234ABCD
        C.cast(device, C.POINTER(C.c_void_p))[0] = C.c_void_p(123)
        return 0

    def airspy_get_samplerates(self, device, rates, count):
        if count == 0:
            C.cast(rates, C.POINTER(C.c_uint32))[0] = 2
        else:
            rates[0], rates[1] = 6000000, 3000000
        return 0

    def airspy_error_name(self, code):
        return b"fake error"

    def airspy_close(self, device):
        self.calls.append(("close",))
        return 0

    def __getattr__(self, name):
        if name.startswith("airspy_set_") or name in ("airspy_start_rx", "airspy_stop_rx"):
            def call(*args):
                self.calls.append((name, *args[1:]))
                return 0
            return call
        raise AttributeError(name)


def main():
    lib = FakeAirspy()
    real_load = airspy.load
    airspy.load = lambda _: (lib, "fake airspy.dll")
    try:
        source = airspy.AirspySource(3000000, 137500000, gain=10)
    finally:
        airspy.load = real_load
    assert source.sample_rate == 3000000
    assert source.identity.serial == "000000001234ABCD"
    source.start()
    samples = (C.c_float * 4)(0.25, -0.5, 0.75, 1.0)
    transfer = airspy._Transfer(source.dev, None, C.cast(samples, C.c_void_p), 2, 0, 0)
    assert source._on_rx(C.pointer(transfer)) == 0
    np.testing.assert_allclose(source.ring.get(2), [0.25 - 0.5j, 0.75 + 1j])
    assert source.set_gain(12) == "sensitivity 12/21"
    source.stop()
    assert ("close",) in lib.calls
    print("PASS: Airspy Mini configuration, float IQ callback, gain and shutdown")


if __name__ == "__main__":
    main()
