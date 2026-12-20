# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.21-overdrive-2026.12.20.7/METEOR-X-Overdrive-4.0.21-build-2026.12.20.7-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.21-overdrive-2026.12.20.7/METEOR-X-Overdrive-4.0.21-build-2026.12.20.7-Portable-win64.zip)
- [Source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.21-overdrive-2026.12.20.7/METEOR-X-Overdrive-4.0.21-build-2026.12.20.7-Source.zip)

These packages contain version 4.0.21, build 2026.12.20.7. The installer preserves an existing `meteorx.ini`. The portable ZIP includes the app, generic INI, drivers, and documentation. The public packages contain no personal station settings, receiver profiles, recordings, images, logs, or cache. New installations start with example coordinates 0, 0 and callsign `GROUND STATION`.

## What's new

- **Night IR (Channel 4)** shows the infrared picture from a 1/2/4 night pass. Select it from the Received image **View** dropdown; it uses channel 4 alone so the dark visible channels do not obscure the image.
- **Edit > Crop** saves the selected part of a received image with optional pass information watermark and shows the crop in the Received image panel.
- **Enhancements > Composite city size** now runs from 1 (smallest) to 10. City names use a clearer font without black backgrounds.
- Existing `meteorrx.ini` settings migrate to `meteorx.ini` automatically.
- The empty Received Image panel draws a globe centred on the station latitude and longitude in `meteorx.ini`, wherever the station is in the world. It marks the station and retains the “AWAITING IMAGE DOWNLINK” prompt.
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

- Installer: `7B69DB326C8027937EBE551C9A8C045A785A907791765C36F6483CA411DA879B`
- Portable ZIP: `7CEA08915734873FF2B597FEFC577649A2E222E820019754F4B40D02DFB12A36`
- Source ZIP: `37A5B4F84ECF2D13ADBC1314600EFCA64228EE8212364A186F27879FCBD6937B`

