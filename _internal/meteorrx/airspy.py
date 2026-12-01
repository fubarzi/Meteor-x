"""Airspy Mini / R2 receiver through libairspy's float IQ callback API."""
from __future__ import annotations

import ctypes as C
import os
import time

import numpy as np

from . import drivers
from .sdr import SdrError, StreamSource

LIB_NAMES = ("airspy.dll", "libairspy.dll") if os.name == "nt" else ("libairspy.so.0", "libairspy.so")
REQUIRED = (
    "airspy_list_devices", "airspy_open_sn", "airspy_close", "airspy_get_samplerates",
    "airspy_set_samplerate", "airspy_set_sample_type", "airspy_set_freq",
    "airspy_set_sensitivity_gain", "airspy_set_rf_bias", "airspy_start_rx",
    "airspy_stop_rx", "airspy_error_name",
)


class _Transfer(C.Structure):
    _fields_ = [("device", C.c_void_p), ("ctx", C.c_void_p), ("samples", C.c_void_p),
                ("sample_count", C.c_int), ("dropped_samples", C.c_uint64),
                ("sample_type", C.c_int)]


_RX_CB = C.CFUNCTYPE(C.c_int, C.POINTER(_Transfer))
_loaded = {}


def _candidate_dirs(configured_dir: str):
    if configured_dir:
        yield configured_dir
    if os.name == "nt":
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        for name in ("SatDump", "sdrpp_windows_x64", "SDRSharp"):
            yield os.path.join(desktop, name)
    yield from (folder for folder, _ in drivers.installed_dirs())
    if os.name != "nt":
        yield from ("/usr/local/lib", "/usr/lib", "/usr/lib/x86_64-linux-gnu")


def find_library(configured_dir: str = "") -> str | None:
    seen = set()
    for folder in _candidate_dirs(configured_dir):
        for name in LIB_NAMES:
            path = os.path.abspath(os.path.join(folder, name))
            if path.lower() in seen or not os.path.isfile(path):
                continue
            seen.add(path.lower())
            if os.name == "nt":
                try:
                    with open(path, "rb") as f:
                        pe = drivers.parse_pe(f.read())
                except (OSError, ValueError):
                    continue
                if pe.machine != 0x8664 or not set(REQUIRED).issubset(pe.exports):
                    continue
                if any(not drivers._import_resolvable(name, folder) for name in pe.imports):
                    continue
            return path
    return None


def load(configured_dir: str = ""):
    path = find_library(configured_dir)
    if path is None:
        raise SdrError("Airspy library not found. Install SatDump or SDR++ with airspy.dll, "
                       "or set [sdr] airspy_dll_dir to its folder.")
    if path in _loaded:
        return _loaded[path], path
    if os.name == "nt":
        # Keep the search handle alive for the library's libusb/pthread dependencies.
        _loaded[path + ":dir"] = os.add_dll_directory(os.path.dirname(path))
    try:
        lib = C.CDLL(path)
    except OSError as exc:
        raise SdrError(f"Airspy: cannot load {path}: {exc}") from exc
    lib.airspy_list_devices.argtypes = [C.POINTER(C.c_uint64), C.c_int]
    lib.airspy_list_devices.restype = C.c_int
    lib.airspy_open_sn.argtypes = [C.POINTER(C.c_void_p), C.c_uint64]
    lib.airspy_open_sn.restype = C.c_int
    lib.airspy_close.argtypes = [C.c_void_p]
    lib.airspy_close.restype = C.c_int
    lib.airspy_get_samplerates.argtypes = [C.c_void_p, C.POINTER(C.c_uint32), C.c_uint32]
    lib.airspy_get_samplerates.restype = C.c_int
    lib.airspy_set_samplerate.argtypes = [C.c_void_p, C.c_uint32]
    lib.airspy_set_sample_type.argtypes = [C.c_void_p, C.c_int]
    lib.airspy_set_freq.argtypes = [C.c_void_p, C.c_uint32]
    lib.airspy_set_sensitivity_gain.argtypes = [C.c_void_p, C.c_uint8]
    lib.airspy_set_rf_bias.argtypes = [C.c_void_p, C.c_uint8]
    lib.airspy_start_rx.argtypes = [C.c_void_p, _RX_CB, C.c_void_p]
    lib.airspy_stop_rx.argtypes = [C.c_void_p]
    for name in ("airspy_set_samplerate", "airspy_set_sample_type", "airspy_set_freq",
                 "airspy_set_sensitivity_gain", "airspy_set_rf_bias", "airspy_start_rx", "airspy_stop_rx"):
        getattr(lib, name).restype = C.c_int
    lib.airspy_error_name.argtypes = [C.c_int]
    lib.airspy_error_name.restype = C.c_char_p
    _loaded[path] = lib
    return lib, path


def _error(lib, code: int) -> str:
    try:
        return f"{lib.airspy_error_name(code).decode(errors='replace')} ({code})"
    except Exception:
        return str(code)


def _serials(lib) -> list[int]:
    serials = (C.c_uint64 * 16)()
    n = lib.airspy_list_devices(serials, len(serials))
    if n < 0:
        raise SdrError(f"Airspy detection: {_error(lib, n)}")
    return [int(serials[i]) for i in range(min(n, len(serials)))]


def enumerate_airspy(configured_dir: str = "") -> list:
    from .profiles import DeviceId
    try:
        lib, _ = load(configured_dir)
        serials = _serials(lib)
    except SdrError:
        return []
    return [DeviceId("airspy", "Airspy", "Airspy Mini / R2", f"{serial:016X}", index=i)
            for i, serial in enumerate(serials)]


class AirspySource(StreamSource):
    def __init__(self, sample_rate: float, center_hz: float, gain: int = 10,
                 bias_tee: bool = False, serial: str = "", dll_dir: str = ""):
        from .profiles import DeviceId

        self.lib, self.lib_path = load(dll_dir)
        lib = self.lib
        found = _serials(lib)
        if not found:
            raise SdrError("No Airspy Mini / R2 found. Check the USB connection, WinUSB driver, "
                           "and whether another SDR program is using it.")
        try:
            wanted = int(serial, 16) if serial else 0
        except ValueError as exc:
            raise SdrError(f"Invalid Airspy serial '{serial}'") from exc
        selected = wanted if wanted in found else found[0]
        self.warning = (f"Airspy serial {serial} is unavailable; using {selected:016X}"
                        if wanted and selected != wanted else "")
        self.dev = C.c_void_p()
        code = lib.airspy_open_sn(C.byref(self.dev), selected)
        if code != 0:
            raise SdrError(f"Airspy open: {_error(lib, code)} (device busy or USB driver unavailable)")
        try:
            count = C.c_uint32()
            self._check(lib.airspy_get_samplerates(self.dev, C.byref(count), 0), "sample rates")
            if not 0 < count.value <= 64:
                raise SdrError("Airspy returned no usable sample rates")
            rates = (C.c_uint32 * count.value)()
            self._check(lib.airspy_get_samplerates(self.dev, rates, count.value), "sample rates")
            available = [int(x) for x in rates if x]
            if not available:
                raise SdrError("Airspy returned no usable sample rates")
            requested = int(round(sample_rate))
            actual = requested if requested in available else min(available)
            self.sample_rate = float(actual)
            self.center_hz = float(center_hz)
            self.identity = DeviceId("airspy", "Airspy", "Airspy Mini / R2", f"{selected:016X}")
            self.name = f"Airspy Mini / R2 {selected:016X} ({self.lib_path})"
            self._check(lib.airspy_set_sample_type(self.dev, 0), "float IQ sample type")
            self._check(lib.airspy_set_samplerate(self.dev, actual), "sample rate")
            self._check(lib.airspy_set_freq(self.dev, int(round(center_hz))), "frequency")
            self.gain = max(0, min(21, int(gain)))
            self._check(lib.airspy_set_sensitivity_gain(self.dev, self.gain), "sensitivity gain")
            self._bias = bool(bias_tee)
            self._check(lib.airspy_set_rf_bias(self.dev, int(self._bias)), "Bias-T")
            self.gain_desc = f"sensitivity {self.gain}/21"
            self._init_stream()
            self._cb = _RX_CB(self._on_rx)
            self.running = False
        except Exception:
            lib.airspy_close(self.dev)
            raise

    def _check(self, code: int, what: str):
        if code != 0:
            raise SdrError(f"Airspy {what}: {_error(self.lib, code)}")

    def _on_rx(self, transfer):
        try:
            t = transfer.contents
            if t.sample_count > 0 and t.samples and not self._stop_evt.is_set():
                iq = np.ctypeslib.as_array(C.cast(t.samples, C.POINTER(C.c_float)),
                                           shape=(2 * t.sample_count,)).view(np.complex64)
                self.ring.put(iq)
                if t.dropped_samples:
                    with self.ring.cond:
                        self.ring.dropped += int(t.dropped_samples)
        except Exception as exc:
            self.error = str(exc)
            return -1
        return 0

    def start(self):
        self._t_start = time.monotonic()
        try:
            self._check(self.lib.airspy_start_rx(self.dev, self._cb, None), "start")
        except Exception:
            self.stop()
            raise
        self.running = True

    def set_gain(self, gain: int) -> str:
        value = max(0, min(21, int(gain)))
        self._check(self.lib.airspy_set_sensitivity_gain(self.dev, value), "sensitivity gain")
        self.gain = value
        self.gain_desc = f"sensitivity {value}/21"
        return self.gain_desc

    def stop(self):
        self._stop_evt.set()
        if getattr(self, "dev", None):
            try:
                if self.running:
                    self.lib.airspy_stop_rx(self.dev)
                if self._bias:
                    self.lib.airspy_set_rf_bias(self.dev, 0)
            finally:
                self.lib.airspy_close(self.dev)
                self.dev = None
        self.running = False
