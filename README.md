# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.14-overdrive-2026.12.19.2/METEOR-X-Overdrive-4.0.14-build-2026.12.19.2-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.14-overdrive-2026.12.19.2/METEOR-X-Overdrive-4.0.14-build-2026.12.19.2-Portable-win64.zip)
- [Source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.14-overdrive-2026.12.19.2/METEOR-X-Overdrive-4.0.14-build-2026.12.19.2-Source.zip)

These packages contain version 4.0.14, build 2026.12.19.2. The installer preserves an existing `meteorrx.ini`. The portable ZIP includes the app, generic INI, drivers, and documentation. The public packages contain no personal station settings, receiver profiles, recordings, images, logs, or cache. New installations start with example coordinates 0, 0 and callsign `GROUND STATION`.

## What's new

- The empty Received Image panel draws a globe centred on the station latitude and longitude in `meteorrx.ini`, wherever the station is in the world. It marks the station and retains the “AWAITING IMAGE DOWNLINK” prompt.
- Airspy Mini / R2 and HackRF One host libraries are included in the installer and portable ZIP. Detect finds connected receivers without requiring a separate SDR program installation. Airspy Mini starts at 3 MS/s; HackRF One at 2.4 MS/s.
- The two bundled receivers share compatible USB libraries so both can be detected in one session.
- Every Next passes table row uses its satellite's colour, including the selected row: green for M2-3 and blue for M2-4.
- The Received Image panel keeps the METEOR satellite, dish, and RTL-SDR receivers around the globe.
- The tracker colours the next-pass preview green for M2-3 and blue for M2-4.
- Saved CADU files show decode progress and reuse existing decoded products.
- The spectrum view has a blue-to-red power trace and a subtle fill.
- Received imagery offers more RGB orderings and image products, with a city text size control.

Read the [setup and first-reception tutorial](TUTORIAL.md) before receiving. See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md) for licensing and attribution.

## SHA-256

- Installer: `AC41A567507DD04364561AC7A35B8835E8B162CA3C5B4D4BF5D5BFE187243AB6`
- Portable ZIP: `AA1C20902DB1475441CA4D9B2C5BC15D765932321B8BF59100B18826FAD2FBF2`
- Source ZIP: `020A668F9CBCAB0DB3A214A4BF92B5502A8553F6B8198AE32558CF41D55E3F7C`

