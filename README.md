# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-overdrive-2026.12.22.7/METEOR-X-Overdrive-4.0.22-build-2026.12.22.7-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-overdrive-2026.12.22.7/METEOR-X-Overdrive-4.0.22-build-2026.12.22.7-Portable-win64.zip)
- [Source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-overdrive-2026.12.22.7/METEOR-X-Overdrive-4.0.22-build-2026.12.22.7-Source.zip)

These packages contain version 4.0.22, build 2026.12.22.7. The installer preserves an existing `meteorx.ini`. The portable ZIP includes the app, generic INI, drivers, and documentation. The public packages contain no personal station settings, receiver profiles, recordings, images, logs, or cache. New installations start with example coordinates 0, 0 and callsign `GROUND STATION`.

## What's new

- **Heat-style false colour** is in the Received image View dropdown. Its orange-to-light key is relative, not calibrated temperature, and remains on cropped exports.
- **Snow/Ice Contrast (Experimental)** highlights possible snow or ice on daylight passes with channels 1, 2, and 3; clouds can look similar.
- **Night IR** is selected automatically when visible channels are dark and channel 4 is available. Manual View selection remains available.
- The crop window uses smaller mouse-wheel zoom steps.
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

- Installer: `EDE6D862F153E84CFEC5CACA046A3E8CAEEEA8A7FC54CC6CAA77EAD6B2EAB8EC`
- Portable ZIP: `D87F4996B89944FF4DF2248FABA96FA825DCC6182E35D871D375E9FEAF8D7329`
- Source ZIP: `D6460DF425FC1E1CC562D1E1712D820F8B4C1F1C922F82F0A3D1B1039C0112C3`

