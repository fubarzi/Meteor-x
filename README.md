# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.10.1-clean/METEOR-X-Overdrive-4.0.3-build-2026.12.10.1-Clean-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.3-overdrive-2026.12.10.1-clean/METEOR-X-Overdrive-4.0.3-build-2026.12.10.1-Clean-Portable-win64.zip)

These packages contain build 2026.12.10.1, including the image-gap repair. The portable ZIP contains only the app, example settings, a setup tutorial, licence files, and bundled drivers. It contains no station data, receiver profiles, received images, CADU recordings, logs, or cache. The example station coordinates are 0, 0 and the callsign is `GROUND STATION`.

A **new installation** starts with those example settings. When the installer upgrades an existing installation, it preserves that installation's `meteorrx.ini`.

Read the [setup and first-reception tutorial](TUTORIAL.md) before receiving. Repaired pixels in images are estimates; the original CADU data is the source for reprocessing.

## SHA-256

- Installer: `CA73113BFDB5A2CB2BD00A35F420C29381E8AA8D7D54EFE53C5349D796D68934`
- Portable ZIP: `3F95F9C9667F07E35102DC207212A211668783C5F3FB9E680C4DF677147F5783`

See [LICENSE](LICENSE), [third-party notices](THIRD_PARTY_NOTICES.md), and the driver `SOURCE.txt` files included with the downloads for licensing and attribution.
