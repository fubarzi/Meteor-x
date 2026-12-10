# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.10.6/METEOR-X-Overdrive-4.0.3-build-2026.12.10.6-Mosaic-Label-Size-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.10.6/METEOR-X-Overdrive-4.0.3-build-2026.12.10.6-Mosaic-Label-Size-Portable-win64.zip)

These packages contain build 2026.12.10.6. The portable ZIP contains the app, placeholder settings, a setup tutorial, licence files, and bundled drivers. It contains no personal station settings, receiver profiles, received images, CADU recordings, logs, or cache. The example station coordinates are 0, 0 and the callsign is `GROUND STATION`.

A **new installation** starts with those example settings. When the installer upgrades an existing installation, it preserves that installation's `meteorrx.ini`.

## Image updates

- A cyan dot marks the configured station location on geolocated received images and mosaics when it falls inside coverage. The configured callsign appears beside the dot.
- **Image enhancements > Display home location** shows or hides the dot and callsign. **Rotate image 180 degrees** rotates the preview and saved enhanced copy.
- City and callsign labels use clearer text with a dark outline. The callsign follows the city label size, including the mosaic viewer's city size setting.
- Image-gap repair from build 2026.12.10.1 is included. Repaired pixels are estimates; the original CADU data is the source for reprocessing.

Read the [setup and first-reception tutorial](TUTORIAL.md) before receiving.

## SHA-256

- Installer: `557390674954B77357CFF690F4F0416F89A4BE0EEECB598E0BC5CCC3B0DC5DB2`
- Portable ZIP: `B10C930556C76D404813C51F5767157327FA49A1992882D3F2957E4FA90A1CEC`

See [LICENSE](LICENSE), [third-party notices](THIRD_PARTY_NOTICES.md), and the driver `SOURCE.txt` files included with the downloads for licensing and attribution.
