# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.5-overdrive-2026.12.15.5/METEOR-X-Overdrive-4.0.5-build-2026.12.15.5-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.5-overdrive-2026.12.15.5/METEOR-X-Overdrive-4.0.5-build-2026.12.15.5-Portable-win64.zip)
- [Source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.5-overdrive-2026.12.15.5/METEOR-X-Overdrive-4.0.5-build-2026.12.15.5-Source.zip)

These packages contain version 4.0.5, build 2026.12.15.5. The installer preserves an existing `meteorrx.ini`. The portable ZIP includes the app, generic INI, drivers, and documentation. The public packages contain no personal station settings, receiver profiles, recordings, images, logs, or cache. New installations start with example coordinates 0, 0 and callsign `GROUND STATION`.

## What's new

- Received images and daily composites offer all RGB channel orderings supported by their channels, along with named image products.
- The weather header shows the nearby town beside the temperature. It uses station coordinates from the active INI, with an optional `town` override.
- Day view has a more readable Next passes table.
- TLEs refresh while the app stays open, and an older download cannot replace a newer cached TLE.
- When the install directory is read-only, the bundled INI is copied to the per-user configuration directory on first run. The startup log and status-bar tooltip identify the active INI path.

Read the [setup and first-reception tutorial](TUTORIAL.md) before receiving. See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md) for licensing and attribution.

## SHA-256

- Installer: `8A300E6108D8B6489025C2CF76DEBB1A645B279E21AB4B467A829FA17B474144`
- Portable ZIP: `2ADBB2100C4A8186B00404F973B7BD3DF55525847A116384B7897F25CAE238B1`
- Source ZIP: `7199E421629DFE5D568AEC2D0B85AABB88F96E1D10084362B06DF46BBC50C28A`

