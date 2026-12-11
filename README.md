# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.11.11/METEOR-X-Overdrive-4.0.3-build-2026.12.11.11-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.11.11/METEOR-X-Overdrive-4.0.3-build-2026.12.11.11-Portable-win64.zip)
- [Source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.11.11/METEOR-X-Overdrive-4.0.3-build-2026.12.11.11-Source.zip)

These packages contain build 2026.12.11.11. The portable ZIP contains the app, placeholder settings, a setup tutorial, licence files, and bundled drivers. It contains no personal station settings, receiver profiles, received images, CADU recordings, logs, or cache. The example station coordinates are 0, 0 and the callsign is `GROUND STATION`.

A **new installation** starts with those example settings. When the installer upgrades an existing installation, it preserves that installation's `meteorrx.ini`.

## Build updates

- A readable text report is saved in `Measurements` for each decoded pass. Measurement text files open in Notepad.
- The image viewer includes channel views and composites for decoded CADU recordings.
- Enhancement choices and city text sizes are remembered separately for received images and composites across app restarts.
- Switching composite views temporarily skips infrared enhancement where it does not apply, while keeping the selection for other views.
- The earlier image updates remain included.

## Image updates

- A cyan dot marks the configured station location on geolocated received images and mosaics when it falls inside coverage. The configured callsign appears beside the dot.
- **Image enhancements > Display home location** shows or hides the dot and callsign. **Rotate image 180 degrees** rotates the preview and saved enhanced copy.
- City and callsign labels use clearer text with a dark outline. The callsign follows the city label size, including the mosaic viewer's city size setting.
- Image-gap repair from build 2026.12.10.1 is included. Repaired pixels are estimates; the original CADU data is the source for reprocessing.

Read the [setup and first-reception tutorial](TUTORIAL.md) before receiving.

## SHA-256

- Installer: `8906295FD40ECC6C945CBCE39BF02655939838EF66F834ED83876F68EE08D328`
- Portable ZIP: `740D1728BA46505D5745F8E9A516F5C8EE660B47DEFD0F6061FA117BCDF2019A`
- Source ZIP: `8C7E4D9C38ADC28F735F6D9732E33E5CD1C2B34EF7FAAA1FC5F2AA4288B1334F`

See [LICENSE](LICENSE), [third-party notices](THIRD_PARTY_NOTICES.md), and the driver `SOURCE.txt` files included with the downloads for licensing and attribution.
