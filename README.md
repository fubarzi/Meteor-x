# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.11.10/METEOR-X-Overdrive-4.0.3-build-2026.12.11.10-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.11.10/METEOR-X-Overdrive-4.0.3-build-2026.12.11.10-Portable-win64.zip)
- [Source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.11.10/METEOR-X-Overdrive-4.0.3-build-2026.12.11.10-Source.zip)

These packages contain build 2026.12.11.10. The portable ZIP contains the app, placeholder settings, a setup tutorial, licence files, and bundled drivers. It contains no personal station settings, receiver profiles, received images, CADU recordings, logs, or cache. The example station coordinates are 0, 0 and the callsign is `GROUND STATION`.

A **new installation** starts with those example settings. When the installer upgrades an existing installation, it preserves that installation's `meteorrx.ini`.

## Build updates

- A readable text report is saved in `Measurements` for each decoded pass. Measurement text files open in Notepad.
- The image viewer includes channel views and composites for decoded CADU recordings.
- The earlier image updates remain included.

## Image updates

- A cyan dot marks the configured station location on geolocated received images and mosaics when it falls inside coverage. The configured callsign appears beside the dot.
- **Image enhancements > Display home location** shows or hides the dot and callsign. **Rotate image 180 degrees** rotates the preview and saved enhanced copy.
- City and callsign labels use clearer text with a dark outline. The callsign follows the city label size, including the mosaic viewer's city size setting.
- Image-gap repair from build 2026.12.10.1 is included. Repaired pixels are estimates; the original CADU data is the source for reprocessing.

Read the [setup and first-reception tutorial](TUTORIAL.md) before receiving.

## SHA-256

- Installer: `BF2EB85B2D82DCE978F613F52AD63B629BD11E95254A5C527C1A2E4AC8943335`
- Portable ZIP: `011475E8466D8A66B63B9D3F2B62496252AF91BD3101C2D7ACCC3EB6E7CEE6C9`
- Source ZIP: `2224C525B50AE250093614627D66D4C3D38A679BF71F1840F6C819DA369D0531`

See [LICENSE](LICENSE), [third-party notices](THIRD_PARTY_NOTICES.md), and the driver `SOURCE.txt` files included with the downloads for licensing and attribution.
