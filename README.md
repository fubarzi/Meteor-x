# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-overdrive-2026.12.22.9/METEOR-X-Overdrive-4.0.22-build-2026.12.22.9-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-overdrive-2026.12.22.9/METEOR-X-Overdrive-4.0.22-build-2026.12.22.9-Portable-win64.zip)
- [Source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-overdrive-2026.12.22.9/METEOR-X-Overdrive-4.0.22-build-2026.12.22.9-Source.zip)

These packages contain version 4.0.22, build 2026.12.22.9. The installer preserves an existing `meteorx.ini`. The portable ZIP includes the app, generic INI, drivers, and documentation. The public packages contain no personal station settings, receiver profiles, recordings, images, logs, or cache. New installations start with example coordinates 0, 0 and callsign `GROUND STATION`.

## What's new

- The Received image **View** menu greys out any RGB view, product, or channel unavailable for the current live decode or opened `.cadu` file.
- **RGB 123** stays listed but is only selectable when channel 3 was transmitted.
- When a new pass lacks the selected view's channels, METEOR-X selects an available view automatically.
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

- Installer: `D07F999E24D13C027531FE95A458EFE3698E58CE759961921E1D2BC6565D70C7`
- Portable ZIP: `FBC76CFDC9BFC0BBEBA387F90EA813E5101F4F5195BB360D142B60299DF9B1DF`
- Source ZIP: `1AD936F15B1B972D833A0E7464048307F2C2082E3291E45ABBEF309D8FE44CC2`

