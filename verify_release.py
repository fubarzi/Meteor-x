"""Audit the exact files shipped in a METEOR-X release stage or portable ZIP."""
from __future__ import annotations

import configparser
import io
import sys
import zipfile
from pathlib import Path

ROOT_FILES = {"METEOR-X.exe", "meteorrx.ini", "README.md", "START-HERE.txt", "LICENSE"}
DRIVER_FILES = {
    "drivers/README.txt",
    "drivers/rtlsdr/SOURCE.txt",
    "drivers/rtlsdr/rtlsdr.dll",
    "drivers/zadig/SOURCE.txt",
    "drivers/zadig/zadig.exe",
    "drivers/zadig/zadig.ini",
}
EXPECTED = ROOT_FILES | DRIVER_FILES


def files_at(path: Path) -> dict[str, bytes]:
    if path.is_dir():
        return {p.relative_to(path).as_posix(): p.read_bytes()
                for p in path.rglob("*") if p.is_file()}
    with zipfile.ZipFile(path) as archive:
        return {name: archive.read(name) for name in archive.namelist()
                if not name.endswith("/")}


def verify(path: Path) -> None:
    files = files_at(path)
    assert set(files) == EXPECTED, (
        f"Missing: {sorted(EXPECTED - set(files))}; unexpected: {sorted(set(files) - EXPECTED)}")
    ini = configparser.ConfigParser(interpolation=None)
    ini.read_file(io.StringIO(files["meteorrx.ini"].decode("utf-8")))
    assert ini.get("station", "callsign").strip() == ""
    assert ini.getfloat("station", "latitude") == 35.88
    assert ini.getfloat("station", "longitude") == 14.45
    assert ini.getfloat("station", "altitude_m") == 50
    assert ini.get("recording", "output_dir") == r"{documents}\MeteorRX"
    for section in ini.sections():
        for key, value in ini.items(section):
            if "serial" in key or "dll_dir" in key or key == "sdrplay_api_dll":
                assert not value.strip(), f"Personal receiver setting: {section}.{key}"
    for name in ("meteorrx.ini", "README.md", "START-HERE.txt"):
        content = files[name].decode("utf-8").lower()
        assert "c:/users/" not in content and "c:\\users\\" not in content, name
        assert "150.7773" not in content and "34.5822" not in content, name
    print(f"Clean release package: {path} ({len(files)} files)")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
