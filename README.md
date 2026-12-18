# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.13-overdrive-2026.12.19.1/METEOR-X-Overdrive-4.0.13-build-2026.12.19.1-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.13-overdrive-2026.12.19.1/METEOR-X-Overdrive-4.0.13-build-2026.12.19.1-Portable-win64.zip)
- [Source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.13-overdrive-2026.12.19.1/METEOR-X-Overdrive-4.0.13-build-2026.12.19.1-Source.zip)

These packages contain version 4.0.13, build 2026.12.19.1. The installer preserves an existing `meteorrx.ini`. The portable ZIP includes the app, generic INI, drivers, and documentation. The public packages contain no personal station settings, receiver profiles, recordings, images, logs, or cache. New installations start with example coordinates 0, 0 and callsign `GROUND STATION`.

## What's new

- Airspy Mini / R2 and HackRF One host libraries are included in the installer and portable ZIP. Detect finds connected receivers without requiring a separate SDR program installation. Airspy Mini starts at 3 MS/s; HackRF One at 2.4 MS/s.
- The two bundled receivers share compatible USB libraries so both can be detected in one session.
- Every Next passes table row uses its satellite's colour, including the selected row: green for M2-3 and blue for M2-4.
- The empty Received Image panel shows a larger METEOR satellite downlink scene with Australia, a dish, and RTL-SDR receivers. The “AWAITING IMAGE DOWNLINK” prompt remains below it.
- The tracker colours the next-pass preview green for M2-3 and blue for M2-4.
- Saved CADU files show decode progress and reuse existing decoded products.
- The spectrum view has a blue-to-red power trace and a subtle fill.
- Received imagery offers more RGB orderings and image products, with a city text size control.

Read the [setup and first-reception tutorial](TUTORIAL.md) before receiving. See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md) for licensing and attribution.

## SHA-256

- Installer: `8627E68AAADAC025FBED0B83EC68A45F35FAA9BAEDD4E6900F48A2D7C7E2D0D2`
- Portable ZIP: `62AD080B68BD903E0BC21600E345F8DC9053E536116E6DB5FFD99032AF5F57D1`
- Source ZIP: `6CBF613E6E0FE93C3C8BED8B534E205C4E32C8247954D4CDBA223C22C35D1ECD`
